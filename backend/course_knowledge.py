"""Snapshot of frontend/src/lessons.ts and i18n.ts, theory only."""
LESSONS = [{'id': 1,
  'ru': {'title': 'Основы баз данных',
         'body': 'Реляционная база хранит данные в таблицах. Строка представляет объект, столбец — '
                 'свойство. PRIMARY KEY уникально идентифицирует строку; FOREIGN KEY связывает таблицы. '
                 'Связь один-ко-многим позволяет одной группе содержать много студентов.'},
  'en': {'title': 'Database basics',
         'body': 'A relational database stores data in tables. A row represents an object; a column '
                 'represents a property. PRIMARY KEY uniquely identifies a row; FOREIGN KEY connects '
                 'tables. A one-to-many relationship allows one group to contain many students.'},
  'kk': {'title': 'Дерекқор негіздері',
         'body': 'Реляциялық дерекқор деректерді кестелерде сақтайды. Жол нысанды, баған қасиетті '
                 'білдіреді. PRIMARY KEY жолды бірегей анықтайды; FOREIGN KEY кестелерді '
                 'байланыстырады. Бірден көпке байланысы бір топта бірнеше студент болуына мүмкіндік '
                 'береді.'}},
 {'id': 2,
  'ru': {'title': 'DDL',
         'body': 'DDL изменяет структуру базы. CREATE TABLE создаёт таблицу, ALTER TABLE изменяет её, '
                 'DROP TABLE удаляет таблицу вместе с данными. В MySQL многие DDL-команды вызывают '
                 'неявный COMMIT.'},
  'en': {'title': 'DDL',
         'body': 'DDL changes database structure. CREATE TABLE creates a table, ALTER TABLE changes it, '
                 'DROP TABLE removes it with its data. In MySQL many DDL commands cause an implicit '
                 'COMMIT.'},
  'kk': {'title': 'DDL',
         'body': 'DDL дерекқор құрылымын өзгертеді. CREATE TABLE кесте құрады, ALTER TABLE оны '
                 'өзгертеді, DROP TABLE кестені деректерімен бірге жояды. MySQL-де көптеген DDL '
                 'командалары жасырын COMMIT орындайды.'}},
 {'id': 3,
  'ru': {'title': 'DML',
         'body': 'INSERT добавляет строки, UPDATE изменяет, DELETE удаляет. WHERE ограничивает '
                 'изменяемые строки. Без WHERE UPDATE и DELETE затрагивают всю таблицу.'},
  'en': {'title': 'DML',
         'body': 'INSERT adds rows, UPDATE changes them, DELETE removes them. WHERE limits affected '
                 'rows. Without WHERE, UPDATE and DELETE affect the entire table.'},
  'kk': {'title': 'DML',
         'body': 'INSERT жолдарды қосады, UPDATE өзгертеді, DELETE жояды. WHERE өзгертілетін жолдарды '
                 'шектейді. WHERE болмаса, UPDATE және DELETE бүкіл кестеге әсер етеді.'}},
 {'id': 4,
  'ru': {'title': 'SELECT',
         'body': 'SELECT выбирает столбцы, FROM определяет таблицу, WHERE фильтрует строки, DISTINCT '
                 'удаляет дубликаты, ORDER BY сортирует. DESC означает убывание.'},
  'en': {'title': 'SELECT',
         'body': 'SELECT chooses columns, FROM specifies the table, WHERE filters rows, DISTINCT '
                 'removes duplicates, ORDER BY sorts. DESC means descending order.'},
  'kk': {'title': 'SELECT',
         'body': 'SELECT бағандарды таңдайды, FROM кестені көрсетеді, WHERE жолдарды сүзеді, DISTINCT '
                 'қайталанатын мәндерді алып тастайды, ORDER BY сұрыптайды. DESC кему ретін '
                 'білдіреді.'}},
 {'id': 5,
  'ru': {'title': 'Агрегатные функции',
         'body': 'COUNT считает строки, AVG вычисляет среднее, SUM сумму, MIN и MAX крайние значения. '
                 'GROUP BY объединяет строки по признаку. HAVING фильтрует уже сформированные группы. '
                 'COUNT(column) не считает NULL.'},
  'en': {'title': 'Aggregate functions',
         'body': 'COUNT counts rows, AVG calculates the average, SUM the sum, MIN and MAX extreme '
                 'values. GROUP BY groups rows by a characteristic. HAVING filters formed groups. '
                 'COUNT(column) does not count NULL.'},
  'kk': {'title': 'Агрегаттық функциялар',
         'body': 'COUNT жолдарды санайды, AVG орташа мәнді, SUM қосындыны, MIN және MAX шеткі мәндерді '
                 'есептейді. GROUP BY жолдарды белгісі бойынша топтайды. HAVING құрылған топтарды '
                 'сүзеді. COUNT(column) NULL мәндерін санамайды.'}},
 {'id': 6,
  'ru': {'title': 'JOIN',
         'body': 'INNER JOIN оставляет совпадающие строки. LEFT JOIN сохраняет все строки слева, даже '
                 'если совпадения справа нет. RIGHT JOIN сохраняет правую таблицу. Условие ON '
                 'определяет связь.'},
  'en': {'title': 'JOIN',
         'body': 'INNER JOIN keeps matching rows. LEFT JOIN keeps every left row even without a match '
                 'on the right. RIGHT JOIN preserves the right table. ON specifies the relationship.'},
  'kk': {'title': 'JOIN',
         'body': 'INNER JOIN сәйкес жолдарды қалдырады. LEFT JOIN оң жақта сәйкестік болмаса да сол '
                 'жақтағы барлық жолды сақтайды. RIGHT JOIN оң жақ кестені сақтайды. ON байланыс шартын '
                 'анықтайды.'}},
 {'id': 7,
  'ru': {'title': 'Подзапросы',
         'body': 'Подзапрос — SELECT внутри другого запроса. Скалярный подзапрос возвращает одно '
                 'значение; IN проверяет принадлежность множеству. Коррелированный подзапрос использует '
                 'данные внешней строки.'},
  'en': {'title': 'Subqueries',
         'body': 'A subquery is a SELECT inside another query. A scalar subquery returns one value; IN '
                 'checks membership in a set. A correlated subquery uses values from the outer row.'},
  'kk': {'title': 'Ішкі сұраныстар',
         'body': 'Ішкі сұраныс — басқа сұраныстың ішіндегі SELECT. Скалярлық ішкі сұраныс бір мән '
                 'қайтарады; IN жиынға тиістілікті тексереді. Корреляциялық ішкі сұраныс сыртқы жолдың '
                 'деректерін пайдаланады.'}},
 {'id': 8,
  'ru': {'title': 'VIEW',
         'body': 'Представление — именованный запрос, доступный как виртуальная таблица. Оно упрощает '
                 'повторное использование запросов. Обычное VIEW не хранит отдельную копию результата.'},
  'en': {'title': 'VIEW',
         'body': 'A view is a named query available as a virtual table. It simplifies query reuse. An '
                 'ordinary VIEW does not store a separate copy of its result.'},
  'kk': {'title': 'VIEW',
         'body': 'Көрініс — виртуалды кесте ретінде қолжетімді атаулы сұраныс. Ол сұраныстарды қайта '
                 'пайдалануды жеңілдетеді. Қарапайым VIEW нәтиженің бөлек көшірмесін сақтамайды.'}},
 {'id': 9,
  'ru': {'title': 'Процедуры и функции',
         'body': 'Хранимая процедура выполняется через CALL и может иметь параметры. Хранимая функция '
                 'возвращает значение и может использоваться в выражении. Пример относится к MySQL.'},
  'en': {'title': 'Procedures and functions',
         'body': 'A stored procedure is executed using CALL and may take parameters. A stored function '
                 'returns a value and can be used in an expression. This example uses MySQL.'},
  'kk': {'title': 'Процедуралар мен функциялар',
         'body': 'Сақталатын процедура CALL арқылы орындалады және параметрлері болуы мүмкін. '
                 'Сақталатын функция мән қайтарады және өрнекте қолданылады. Мысал MySQL-ге арналған.'}},
 {'id': 10,
  'ru': {'title': 'Триггеры',
         'body': 'Триггер автоматически срабатывает при INSERT, UPDATE или DELETE. BEFORE выполняется '
                 'до операции, AFTER после. NEW содержит новые значения, OLD — прежние (в зависимости '
                 'от события).'},
  'en': {'title': 'Triggers',
         'body': 'A trigger fires automatically on INSERT, UPDATE or DELETE. BEFORE runs before the '
                 'operation, AFTER after it. NEW contains new values, OLD previous values, depending on '
                 'the event.'},
  'kk': {'title': 'Триггерлер',
         'body': 'Триггер INSERT, UPDATE немесе DELETE кезінде автоматты түрде іске қосылады. BEFORE '
                 'операцияға дейін, AFTER кейін орындалады. Оқиғаға байланысты NEW жаңа, OLD бұрынғы '
                 'мәндерді қамтиды.'}},
 {'id': 11,
  'ru': {'title': 'Транзакции',
         'body': 'Транзакция объединяет операции в одну логическую единицу. COMMIT подтверждает '
                 'изменения, ROLLBACK отменяет неподтверждённые изменения транзакционных таблиц. В '
                 'MySQL для этого обычно используется InnoDB.'},
  'en': {'title': 'Transactions',
         'body': 'A transaction combines operations into one logical unit. COMMIT confirms changes; '
                 'ROLLBACK undoes uncommitted changes in transactional tables. MySQL commonly uses '
                 'InnoDB for this.'},
  'kk': {'title': 'Транзакциялар',
         'body': 'Транзакция операцияларды бір логикалық бірлікке біріктіреді. COMMIT өзгерістерді '
                 'бекітеді, ROLLBACK транзакциялық кестелердегі бекітілмеген өзгерістерді кері '
                 'қайтарады. MySQL-де бұл үшін әдетте InnoDB пайдаланылады.'}},
 {'id': 12,
  'ru': {'title': 'Индексы',
         'body': 'Индекс помогает находить строки без полного просмотра таблицы. Он ускоряет некоторые '
                 'запросы, но требует памяти и обслуживания при изменениях. EXPLAIN показывает план '
                 'выполнения.'},
  'en': {'title': 'Indexes',
         'body': 'An index helps find rows without scanning the whole table. It speeds up some queries '
                 'but requires storage and maintenance on changes. EXPLAIN shows the execution plan.'},
  'kk': {'title': 'Индекстер',
         'body': 'Индекс бүкіл кестені қарап шықпай жолдарды табуға көмектеседі. Ол кейбір сұраныстарды '
                 'жылдамдатады, бірақ сақтау орнын және өзгерістер кезінде қызмет көрсетуді қажет '
                 'етеді. EXPLAIN орындалу жоспарын көрсетеді.'}}]
