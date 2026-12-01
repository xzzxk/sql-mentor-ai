"""SQLite storage for the temporary public demonstration, never for real records."""
import os, sqlite3, re
from contextlib import contextmanager

class Cursor:
    def __init__(self, cur): self.cur=cur
    def execute(self, sql, params=()):
        sql=sql.replace('%s','?').replace('BIGINT AUTO_INCREMENT PRIMARY KEY','INTEGER PRIMARY KEY AUTOINCREMENT').replace('INT AUTO_INCREMENT PRIMARY KEY','INTEGER PRIMARY KEY AUTOINCREMENT').replace(' ON UPDATE CURRENT_TIMESTAMP','').replace('INSERT IGNORE','INSERT OR IGNORE').replace(' FOR UPDATE','').replace('CURRENT_DATE - INTERVAL 29 DAY',"date('now','-29 days')")
        if 'ON DUPLICATE KEY UPDATE' in sql:
            table=sql.split('INSERT INTO ')[1].split('(')[0]
            key={'teacher_reviews':'attempt_id','review_criteria':'attempt_id','admin_user_state':'user_id'}[table]
            sql=sql.replace('ON DUPLICATE KEY UPDATE',f'ON CONFLICT({key}) DO UPDATE SET')
            if table=='teacher_reviews': sql+=', updated_at=CURRENT_TIMESTAMP'
        self.cur.execute(sql,params)
    def fetchone(self):
        row=self.cur.fetchone(); return dict(row) if row is not None else None
    def fetchall(self): return [dict(r) for r in self.cur.fetchall()]

@contextmanager
def connect():
    conn=sqlite3.connect(os.getenv('DEMO_DB_PATH','demo.sqlite3'),timeout=10)
    conn.row_factory=sqlite3.Row
    try:
        conn.execute('PRAGMA foreign_keys=ON')
        conn.execute('BEGIN IMMEDIATE')
        yield Cursor(conn.cursor())
        conn.commit()
    except Exception:
        conn.rollback(); raise
    finally: conn.close()
