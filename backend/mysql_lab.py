"""Bounded MySQL exercises. Only task-specific SQL grammar is accepted.
No student SQL is executed using the application or root account.
"""
import os, re, threading

LOCK = threading.Lock()
# id, title, description, reference, topic, level, hint
LAB = [
(19,'Создание таблицы','Создайте courses(id INT PRIMARY KEY, title VARCHAR(100)).','CREATE TABLE courses (id INT PRIMARY KEY, title VARCHAR(100))',2,1,'CREATE TABLE и PRIMARY KEY.'),
(20,'Добавление столбца','Добавьте столбец email VARCHAR(100) в lab_students.','ALTER TABLE lab_students ADD COLUMN email VARCHAR(100)',2,2,'ALTER TABLE ... ADD COLUMN.'),
(21,'Удаление таблицы','Удалите учебную таблицу scratch.','DROP TABLE scratch',2,1,'DROP TABLE.'),
(22,'Добавление записи','Добавьте студента id=4, name=Alex, score=90 в lab_students.','INSERT INTO lab_students (id,name,score) VALUES (4,\'Alex\',90)',3,1,'INSERT INTO ... VALUES.'),
(23,'Обновление записи','Измените балл студента id=2 на 95.','UPDATE lab_students SET score=95 WHERE id=2',3,2,'UPDATE, SET и WHERE.'),
(24,'Удаление записи','Удалите студента с id=3.','DELETE FROM lab_students WHERE id=3',3,2,'DELETE FROM и WHERE.'),
(25,'Представление','Создайте VIEW high_scores с полями id, name, score и условием score >= 80.','CREATE VIEW high_scores AS SELECT id,name,score FROM lab_students WHERE score>=80',8,2,'CREATE VIEW ... AS SELECT.'),
(26,'Процедура','Создайте процедуру list_students() без параметров, возвращающую id, name, score из lab_students.','CREATE PROCEDURE list_students() SELECT id,name,score FROM lab_students',9,3,'CREATE PROCEDURE, затем один SELECT без BEGIN/END.'),
(27,'Функция','Создайте детерминированную функцию double_score(x INT), возвращающую INT со значением x*2. Укажите NO SQL.','CREATE FUNCTION double_score(x INT) RETURNS INT DETERMINISTIC NO SQL RETURN x*2',9,3,'RETURNS INT, DETERMINISTIC, NO SQL, RETURN.'),
(28,'Триггер','Создайте BEFORE INSERT триггер default_score на lab_students: FOR EACH ROW SET NEW.score=COALESCE(NEW.score,0).','CREATE TRIGGER default_score BEFORE INSERT ON lab_students FOR EACH ROW SET NEW.score=COALESCE(NEW.score,0)',10,4,'CREATE TRIGGER ... BEFORE INSERT ... FOR EACH ROW.'),
(29,'Откат транзакции','Начните транзакцию, измените score на 100 у id=1 и отмените изменение (три команды).','START TRANSACTION; UPDATE lab_students SET score=100 WHERE id=1; ROLLBACK',11,3,'START TRANSACTION, UPDATE, ROLLBACK.'),
(30,'Индекс','Создайте индекс idx_score по столбцу score таблицы lab_students.','CREATE INDEX idx_score ON lab_students(score)',12,2,'CREATE INDEX ... ON ... .'),
(31,'Фиксация транзакции','Начните транзакцию, измените score на 100 у id=1 и зафиксируйте изменение (три команды).','START TRANSACTION; UPDATE lab_students SET score=100 WHERE id=1; COMMIT',11,3,'START TRANSACTION, UPDATE, COMMIT.')]
BY_ID = {t[0]:t for t in LAB}
# Tokens are restricted to identifiers, integer constants, punctuation and the one known string.
TOKEN = re.compile(r"'[A-Za-z]+'|[A-Za-z_][A-Za-z_0-9]*|[0-9]+|>=|[(),;.*=]")
def tokens(sql):
    out=[]; pos=0
    for m in TOKEN.finditer(sql):
        if sql[pos:m.start()].strip(): raise ValueError('Недопустимый символ или конструкция в учебном запросе.')
        s=m.group(); out.append(s if s.startswith("'") else s.lower()); pos=m.end()
    if sql[pos:].strip(): raise ValueError('Недопустимый символ в запросе.')
    if out and out[-1]==';': out.pop()
    return out

def validate(task_id, sql):
    actual=tokens(sql); expected=tokens(BY_ID[task_id][3]); variants=[expected]
    # Accept optional COLUMN and optional explicit insert column list.
    if task_id==20: variants.append([t for t in expected if t!='column'])
    if task_id==22: variants.append(tokens("INSERT INTO lab_students VALUES (4,'Alex',90)"))
    if task_id in (29,31): variants.append(['begin']+expected[2:])
    if actual not in variants: raise ValueError('Запрос не соответствует учебной конструкции. Проверьте условие и подсказку. Допустимы только команды этого задания.')
    return actual

def reset(c):
    for s in ['DROP TRIGGER IF EXISTS default_score','DROP PROCEDURE IF EXISTS list_students','DROP FUNCTION IF EXISTS double_score','DROP VIEW IF EXISTS high_scores','DROP TABLE IF EXISTS courses','DROP TABLE IF EXISTS scratch','DROP TABLE IF EXISTS lab_students','CREATE TABLE lab_students(id INT PRIMARY KEY,name VARCHAR(100),score INT NULL) ENGINE=InnoDB','CREATE TABLE scratch(id INT PRIMARY KEY)','INSERT INTO lab_students VALUES (1,\'Ayan\',85),(2,\'Dana\',70),(3,\'Aliya\',60)']:
        c.execute(s)

def result(c, sql):
    c.execute(sql); return [d[0] for d in c.description], c.fetchall()

def run(task_id, sql):
    import mysql.connector
    validate(task_id,sql)
    pw=os.getenv('LAB_DB_PASSWORD')
    if not pw: raise ValueError('Учебный MySQL не настроен. Запустите setup_lab.py и перезапустите Backend.')
    with LOCK:
        conn=None; c=None
        try:
            conn=mysql.connector.connect(host='127.0.0.1',user='sql_mentor_lab',password=pw,database='sql_mentor_lab',autocommit=True,connection_timeout=5)
            c=conn.cursor(buffered=True)
            c.execute("SELECT GET_LOCK('sql_mentor_ai_lab_v09', 5)")
            if c.fetchone()[0]!=1: raise ValueError('Учебная среда занята. Повторите попытку.')
            c.execute('SET SESSION lock_wait_timeout=5'); c.execute('SET SESSION innodb_lock_wait_timeout=5')
            reset(c)
            # Execute the validated student text, not the reference. Only exact
            # task-specific token sequences are accepted; no arbitrary SQL.
            for stmt in sql.split(';'):
                if stmt.strip(): c.execute(stmt.strip())
            if task_id==19:
                cols,rows=result(c,'SHOW COLUMNS FROM courses'); ok=len(rows)==2 and rows[0][0]=='id' and rows[0][3]=='PRI' and rows[1][0]=='title'
            elif task_id==20:
                cols,rows=result(c,'SHOW COLUMNS FROM lab_students'); ok=any(r[0]=='email' and r[1]=='varchar(100)' for r in rows)
            elif task_id==21:
                cols,rows=result(c,"SHOW TABLES LIKE 'scratch'"); ok=not rows
            elif task_id==25:
                cols,rows=result(c,'SELECT * FROM high_scores ORDER BY id'); ok=rows==[(1,'Ayan',85)]
            elif task_id==26:
                cols,rows=result(c,'CALL list_students()'); ok=set(rows)=={(1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60)}
                while c.nextset():
                    if c.with_rows: c.fetchall()
            elif task_id==27:
                cols,rows=result(c,'SELECT double_score(7), double_score(0), double_score(-3)'); ok=rows==[(14,0,-6)]
            elif task_id==28:
                c.execute("INSERT INTO lab_students VALUES(4,'Alex',NULL)"); cols,rows=result(c,'SELECT * FROM lab_students WHERE id=4'); ok=rows==[(4,'Alex',0)]
            elif task_id==30:
                cols,rows=result(c,"SHOW INDEX FROM lab_students WHERE Key_name='idx_score'"); ok=bool(rows) and rows[0][4]=='score'
            else:
                cols,rows=result(c,'SELECT * FROM lab_students ORDER BY id'); expected={22:[(1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60),(4,'Alex',90)],23:[(1,'Ayan',85),(2,'Dana',95),(3,'Aliya',60)],24:[(1,'Ayan',85),(2,'Dana',70)],29:[(1,'Ayan',85),(2,'Dana',70),(3,'Aliya',60)],31:[(1,'Ayan',100),(2,'Dana',70),(3,'Aliya',60)]}; ok=rows==expected[task_id]
            return cols,rows,ok
        except mysql.connector.Error as e:
            if e.errno in (1418,1419): raise ValueError('MySQL ограничивает создание функций/триггеров при включённом binary log. Нужна настройка отдельного учебного экземпляра преподавателем.') from None
            raise ValueError(f'Ошибка учебного MySQL ({e.errno}). Проверьте настройку учебной базы и права.') from None
        finally:
            if conn:
                try:
                    conn.rollback()
                    if c: c.close()
                finally: conn.close()
