"""Persistent fixed-window limits. Reserve before expensive password checks."""
import hashlib
import time


def reserve(c, action, identity, per_limit, global_limit, seconds, now=None):
    now = int(time.time() if now is None else now)
    bucket = now // seconds
    keys = [(action + ':global', global_limit),
            (action + ':' + hashlib.sha256(identity.encode()).hexdigest(), per_limit)]
    # Shared singleton lock serializes reservations across PostgreSQL/MySQL workers.
    # SQLite adapter begins an immediate transaction.
    c.execute('SELECT id FROM platform_settings WHERE id=1 FOR UPDATE')
    if not c.fetchone():
        return False
    c.execute('DELETE FROM auth_rate_limits WHERE expires<=%s', (now,))
    counts = []
    for key, limit in keys:
        c.execute('SELECT hits FROM auth_rate_limits WHERE scope=%s AND bucket=%s', (key,bucket))
        row = c.fetchone()
        count = row['hits'] if row else 0
        if count >= limit:
            return False
        counts.append((key,count,row is not None))
    for key,count,exists in counts:
        if exists:
            c.execute('UPDATE auth_rate_limits SET hits=%s WHERE scope=%s AND bucket=%s',(count+1,key,bucket))
        else:
            c.execute('INSERT INTO auth_rate_limits(scope,bucket,hits,expires) VALUES(%s,%s,%s,%s)',(key,bucket,1,(bucket+1)*seconds))
    return True
