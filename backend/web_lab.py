"""Bounded web exercises: fresh in-memory SQLite, never application storage."""
import sqlite3
from mysql_lab import validate

SYNTAX_ONLY = {26, 27, 28}

def run(task_id, sql):
    tokens = validate(task_id, sql)
    if task_id in SYNTAX_ONLY:
        return ['Проверка', 'Результат'], [('Синтаксис MySQL', 'Соответствует учебному шаблону; не выполнялся')], True
    from contextlib import closing
    with closing(sqlite3.connect(':memory:', isolation_level=None)) as c:
        try:
            c.executescript("CREATE TABLE lab_students(id INT PRIMARY KEY,name VARCHAR(100),score INT); CREATE TABLE scratch(id INT PRIMARY KEY); INSERT INTO lab_students VALUES (1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60);")
            # All tokens have already matched a task-specific allowlist.
            for stmt in sql.split(';'):
                if stmt.strip():
                    if ' '.join(stmt.upper().split()) == 'START TRANSACTION': stmt = 'BEGIN'
                    c.execute(stmt)
            if task_id in (19,20):
                q = c.execute('PRAGMA table_info('+('courses' if task_id==19 else 'lab_students')+')')
                rows=q.fetchall()
                ok=(len(rows)==2 and rows[0][1]=='id' and rows[0][5]==1 and rows[1][1]=='title') if task_id==19 else any(r[1]=='email' and r[2].upper()=='VARCHAR(100)' for r in rows)
            elif task_id==21:
                q=c.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='scratch'"); rows=q.fetchall(); ok=not rows
            elif task_id==25:
                q=c.execute('SELECT * FROM high_scores ORDER BY id'); rows=q.fetchall(); ok=rows==[(1,'Ayan',85)]
            elif task_id==30:
                q=c.execute('PRAGMA index_info(idx_score)'); rows=q.fetchall(); ok=len(rows)==1 and rows[0][2]=='score'
            else:
                q=c.execute('SELECT * FROM lab_students ORDER BY id'); rows=q.fetchall()
                expected={22:[(1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60),(4,'Alex',90)],23:[(1,'Ayan',85),(2,'Dana',95),(3,'Aliya',60)],24:[(1,'Ayan',85),(2,'Dana',70)],29:[(1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60)],31:[(1,'Ayan',100),(2,'Dana',70),(3,'Aliya',60)]}; ok=rows==expected[task_id]
            return [d[0] for d in q.description], rows, ok
        finally:
            pass
