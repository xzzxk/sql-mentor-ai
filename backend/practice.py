import sqlite3, time
from collections import Counter

TASKS = [
    (1, 'Все студенты', 'Выведите id, name, score всех студентов.', 'SELECT id, name, score FROM students'),
    (2, 'Фильтрация', 'Выведите name и score студентов с баллом строго больше 80.', 'SELECT name, score FROM students WHERE score > 80'),
    (3, 'Сортировка', 'Выведите name и score всех студентов по убыванию балла.', 'SELECT name, score FROM students ORDER BY score DESC'),
    (4, 'Агрегатные функции', 'Выведите количество студентов одним числом.', 'SELECT COUNT(*) FROM students'),
    (5, 'JOIN', 'Выведите имя каждого студента и название его группы (name, title).', 'SELECT s.name, g.title FROM students s JOIN groups g ON s.group_id = g.id'),
    (6, 'Подзапрос', 'Выведите name и score студентов с баллом выше среднего.', 'SELECT name, score FROM students WHERE score > (SELECT AVG(score) FROM students)'),
]
TASKS += [(7, 'Уникальные группы', 'Выведите уникальные group_id студентов.', 'SELECT DISTINCT group_id FROM students'), (8, 'Диапазон баллов', 'Выведите name, score для баллов от 70 до 90 включительно.', 'SELECT name, score FROM students WHERE score BETWEEN 70 AND 90'), (9, 'Средний балл', 'Выведите средний балл всех студентов.', 'SELECT AVG(score) FROM students'), (10, 'Число студентов по группам', 'Выведите group_id и число студентов каждой группы.', 'SELECT group_id, COUNT(*) FROM students GROUP BY group_id'), (11, 'Группы и средний балл', 'Выведите title и средний балл каждой группы.', 'SELECT g.title, AVG(s.score) FROM groups g JOIN students s ON g.id=s.group_id GROUP BY g.id,g.title'), (12, 'Максимум группы', 'Выведите name, score студентов, имеющих максимальный балл в своей группе (включая равные максимумы).', 'SELECT s.name,s.score FROM students s WHERE s.score=(SELECT MAX(t.score) FROM students t WHERE t.group_id=s.group_id)'), (13, 'Ключи студентов', 'Выведите id и group_id всех студентов.', 'SELECT id,group_id FROM students'), (14, 'Группы с высоким средним', 'Выведите group_id и средний балл групп со средним баллом выше 75.', 'SELECT group_id, AVG(score) FROM students GROUP BY group_id HAVING AVG(score)>75'), (15, 'Студенты выше среднего своей группы', 'Выведите name, score студентов с баллом строго выше среднего своей группы.', 'SELECT s.name,s.score FROM students s WHERE s.score>(SELECT AVG(t.score) FROM students t WHERE t.group_id=s.group_id)'), (16, 'Названия групп', 'Выведите id и title всех групп.', 'SELECT id,title FROM groups'), (17, 'Сумма баллов', 'Выведите сумму всех баллов.', 'SELECT SUM(score) FROM students'), (18, 'Группы без потери строк', 'Выведите title и число студентов каждой группы, включая пустые группы.', 'SELECT g.title,COUNT(s.id) FROM groups g LEFT JOIN students s ON s.group_id=g.id GROUP BY g.id,g.title')]
META = {1: (4, 1, 'Укажите три столбца после SELECT.'), 2: (4, 1, 'WHERE score > 80.'), 3: (4, 2, 'ORDER BY score DESC.'), 4: (5, 1, 'COUNT(*).'), 5: (6, 2, 'Свяжите group_id с id группы.'), 6: (7, 3, 'Вычислите AVG во вложенном SELECT.'), 7: (4, 1, 'Используйте DISTINCT.'), 8: (4, 1, 'Используйте BETWEEN.'), 9: (5, 1, 'Используйте AVG.'), 10: (5, 2, 'GROUP BY и COUNT.'), 11: (6, 3, 'Соедините таблицы, затем сгруппируйте.'), 12: (7, 4, 'Используйте коррелированный подзапрос.'), 13: (1, 1, 'Выберите два поля.'), 14: (5, 3, 'HAVING фильтрует группы.'), 15: (7, 4, 'Сравните с AVG по той же группе.'), 16: (1, 1, 'Таблица groups.'), 17: (5, 1, 'SUM(score).'), 18: (6, 3, 'LEFT JOIN и COUNT по id студента.')}
ROWS = [(1,'Аян',95,1),(2,'Дана',85,2),(3,'Нурбол',80,1),(4,'Алия',65,2)]
HIDDEN = [(11,'Марат',70,2),(12,'Сара',99,1),(13,'Ерлан',80,1),(14,'Айша',81,2),(15,'Данияр',50,2)]

def run_query(sql, rows=ROWS):
    conn = sqlite3.connect(':memory:')
    try:
        conn.executescript('CREATE TABLE groups(id INTEGER PRIMARY KEY, title TEXT); CREATE TABLE students(id INTEGER PRIMARY KEY, name TEXT, score INTEGER, group_id INTEGER); INSERT INTO groups VALUES (1,\'АЖ-201\'),(2,\'АЖ-202\');')
        if rows is HIDDEN: conn.execute("INSERT INTO groups VALUES (3,'АЖ-203')")
        conn.executemany('INSERT INTO students VALUES (?,?,?,?)', rows)
        conn.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 100000)
        conn.setlimit(sqlite3.SQLITE_LIMIT_SQL_LENGTH, 4000)
        allowed = {'count','avg','sum','min','max','round','abs','lower','upper','length','coalesce','ifnull','substr','like','trim','distinct','total','nullif'}
        def authorize(action, a, b, db, source):
            if action == sqlite3.SQLITE_SELECT: return sqlite3.SQLITE_OK
            if action == sqlite3.SQLITE_READ and a in ('students','groups') and (db == 'main' or (db is None and b == '')): return sqlite3.SQLITE_OK
            if action == sqlite3.SQLITE_FUNCTION and (b or '').lower() in allowed: return sqlite3.SQLITE_OK
            return sqlite3.SQLITE_DENY
        conn.set_authorizer(authorize)
        deadline = time.monotonic() + 0.5
        conn.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
        cur = conn.execute(sql)
        if not cur.description: raise ValueError('Только запросы SELECT')
        result = cur.fetchmany(101)
        if len(result)>100: raise ValueError('Не более 100 строк')
        return [x[0] for x in cur.description], result
    finally: conn.close()

def check(task, sql):
    for data in (ROWS, HIDDEN):
        cols, actual = run_query(sql,data)
        expected_cols, expected = run_query(task[3],data)
        if len(cols)!=len(expected_cols): return False
        if task[0]==3:
            if actual!=expected: return False
        elif Counter(actual)!=Counter(expected): return False
    return True

from mysql_lab import LAB, run as run_lab
import os
if os.getenv("WEB_DEMO") == "1":
    from web_lab import run as run_lab
TASKS.extend(t[:4] for t in LAB)
META.update({t[0]:t[4:] for t in LAB})
_check_select = check
def check(task, sql):
    if task[0]>=19:
        return run_lab(task[0],sql)[2]
    return _check_select(task,sql)
