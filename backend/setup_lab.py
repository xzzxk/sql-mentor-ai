"""Run locally as the database owner, once. No changes to the application schema."""
import getpass
import mysql.connector
root=getpass.getpass('MySQL root password: ')
pw=getpass.getpass('New dedicated lab password (at least 12 characters): ')
if len(pw)<12 or pw!=getpass.getpass('Repeat lab password: '): raise SystemExit('Passwords do not match or too short.')
conn=mysql.connector.connect(host='127.0.0.1',user='root',password=root,autocommit=True)
try:
    c=conn.cursor()
    c.execute('CREATE DATABASE IF NOT EXISTS sql_mentor_lab CHARACTER SET utf8mb4')
    c.execute("CREATE USER IF NOT EXISTS 'sql_mentor_lab'@'localhost' IDENTIFIED BY %s",(pw,))
    c.execute("ALTER USER 'sql_mentor_lab'@'localhost' IDENTIFIED BY %s",(pw,))
    c.execute("GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, ALTER, INDEX, CREATE VIEW, SHOW VIEW, CREATE ROUTINE, ALTER ROUTINE, EXECUTE, TRIGGER ON sql_mentor_lab.* TO 'sql_mentor_lab'@'localhost'")
    c.close()
finally: conn.close()
print('Lab account configured. Keep the password private.')
