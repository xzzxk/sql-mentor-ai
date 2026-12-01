import getpass
import mysql.connector

def password(label):
    p=getpass.getpass(label+': ')
    if len(p)<12 or p!=getpass.getpass('Repeat: '): raise SystemExit('Passwords differ or shorter than 12 characters.')
    return p
root=getpass.getpass('MySQL root password: ')
conn=mysql.connector.connect(host='127.0.0.1',user='root',password=root,autocommit=True)
try:
    c=conn.cursor()
    c.execute("SELECT SCHEMA_NAME FROM information_schema.SCHEMATA WHERE SCHEMA_NAME IN ('sql_mentor_ai','sql_mentor_lab')")
    if c.fetchall(): raise SystemExit('Project database already exists. Do not overwrite. Use existing accounts or ask database owner.')
    c.execute("SELECT User FROM mysql.user WHERE Host='localhost' AND User IN ('mentor','sql_mentor_lab')")
    if c.fetchall(): raise SystemExit('Project MySQL account already exists. Ask database owner.')
    app=password('New mentor database password')
    lab=password('New sql_mentor_lab database password')
    c.execute('CREATE DATABASE sql_mentor_ai CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
    c.execute('CREATE DATABASE sql_mentor_lab CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci')
    c.execute("CREATE USER 'mentor'@'localhost' IDENTIFIED BY %s",(app,))
    c.execute("GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, REFERENCES ON sql_mentor_ai.* TO 'mentor'@'localhost'")
    c.execute("CREATE USER 'sql_mentor_lab'@'localhost' IDENTIFIED BY %s",(lab,))
    c.execute("GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, ALTER, INDEX, CREATE VIEW, SHOW VIEW, CREATE ROUTINE, ALTER ROUTINE, EXECUTE, TRIGGER ON sql_mentor_lab.* TO 'sql_mentor_lab'@'localhost'")
    c.close()
finally: conn.close()
print('Databases created. Keep both passwords private.')
