import os, getpass, subprocess, sys
from pathlib import Path
import mysql.connector
os.chdir(Path(__file__).resolve().parent)
env=dict(os.environ, DB_HOST='localhost', DB_NAME='sql_mentor_ai', LOCAL_LLM_ENABLED=os.getenv('LOCAL_LLM_ENABLED','0'))
for _ in range(3):
    password=getpass.getpass('MySQL mentor password: ')
    if not password:
        print('Password cannot be empty.'); continue
    try:
        conn=mysql.connector.connect(host='localhost',user='mentor',password=password,database='sql_mentor_ai',connection_timeout=5)
        conn.close()
    except mysql.connector.Error as e:
        print(f'MySQL connection failed ({e.errno}): {e.msg}'); continue
    env['DB_PASSWORD']=password
    break
else: sys.exit('Check MySQL service and mentor password; run again.')
lab=getpass.getpass('MySQL lab password (Enter to skip): ')
if lab: env['LAB_DB_PASSWORD']=lab
else: env.pop('LAB_DB_PASSWORD',None)
sys.exit(subprocess.call([sys.executable,'-m','uvicorn','main:app','--host','127.0.0.1','--port','8000','--no-use-colors'],env=env))
