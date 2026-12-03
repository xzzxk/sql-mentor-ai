"""Profile nickname changes; timestamps are UTC epoch seconds."""
import unicodedata

COOLDOWN = 30 * 24 * 60 * 60
SCHEMA = 'CREATE TABLE IF NOT EXISTS nickname_changes (user_id INT PRIMARY KEY, changed_at BIGINT NOT NULL, FOREIGN KEY(user_id) REFERENCES users(id))'

def next_change(c, uid):
    c.execute('SELECT changed_at FROM nickname_changes WHERE user_id=%s', (uid,))
    row = c.fetchone()
    return int(row['changed_at']) + COOLDOWN if row else None

def change(c, uid, raw_name, now):
    name = unicodedata.normalize('NFC', raw_name.strip())
    if not 3 <= len(name) <= 30 or not all(ch.isalnum() or ch in ' _-.' for ch in name) or not any(ch.isalnum() for ch in name):
        return 'invalid', None
    # Lock the stable user row before reading the cooldown; SQLite uses BEGIN IMMEDIATE.
    c.execute('SELECT name FROM users WHERE id=%s FOR UPDATE', (uid,))
    user = c.fetchone()
    if not user: return 'missing', None
    allowed = next_change(c, uid)
    if user['name'] == name: return 'unchanged', allowed
    if allowed is not None and now < allowed: return 'limited', allowed
    c.execute('UPDATE users SET name=%s WHERE id=%s', (name, uid))
    c.execute('DELETE FROM nickname_changes WHERE user_id=%s', (uid,))
    c.execute('INSERT INTO nickname_changes(user_id,changed_at) VALUES(%s,%s)', (uid, now))
    return 'ok', now + COOLDOWN
