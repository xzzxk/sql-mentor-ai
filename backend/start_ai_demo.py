"""Private loopback demo with fictional records only; never connects to Neon."""
import os, asyncio, getpass, secrets
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
for name in ('DATABASE_URL','FIREBASE_AUTH_ENABLED','FIREBASE_WEB_CONFIG','CLOUD_AI_ENABLED','CF_API_TOKEN','AI_REMOTE_DEMO','AI_REMOTE_KEY','AI_BRIDGE_PILOT'):
    os.environ.pop(name,None)
os.environ.update(WEB_DEMO='1',LOCAL_AI_DEMO='1',LOCAL_LLM_ENABLED='1',DEMO_DB_PATH=str(Path.home()/'.sql_mentor_ai_demo.sqlite3'))
import main

async def prepare():
    async with main.lifespan(main.app):
        with main.db() as c:
            c.execute('SELECT id FROM users WHERE email=%s',('teacher@example.invalid',))
            if c.fetchone(): return
            print('Creating fictional demo accounts. Enter a NEW demo-only password (12+ characters).')
            pw=getpass.getpass('Demo password: ')
            if len(pw)<12 or pw!=getpass.getpass('Repeat: '): raise SystemExit('Password too short or mismatch.')
            for role in ('teacher','student'):
                salt=secrets.token_hex(16)
                c.execute('INSERT INTO users(name,email,salt,password_hash,role) VALUES(%s,%s,%s,%s,%s)',('Demo '+role,role+'@example.invalid',salt,main.password_hash(pw,salt),role))
            c.execute('INSERT INTO learning_groups(name) VALUES(%s)',('AI Demo',))
            c.execute('SELECT id FROM learning_groups WHERE name=%s',('AI Demo',)); gid=c.fetchone()['id']
            for role in ('teacher','student'):
                c.execute('SELECT id FROM users WHERE email=%s',(role+'@example.invalid',)); uid=c.fetchone()['id']
                c.execute('INSERT INTO admin_user_state(user_id,blocked,group_id) VALUES(%s,%s,%s)',(uid,False,gid))
                if role=='student':
                    c.execute('INSERT INTO practice_attempts(user_id,task_id,query_text,verdict) VALUES(%s,%s,%s,%s)',(uid,1,'SELECT id,name,score FROM students','correct'))
                    c.execute('INSERT INTO practice_attempts(user_id,task_id,query_text,verdict) VALUES(%s,%s,%s,%s)',(uid,2,'SELECT name,score FROM students WHERE score >= 80','incorrect'))
if __name__=='__main__':
    asyncio.run(prepare())
    import uvicorn
    uvicorn.run(main.app,host='127.0.0.1',port=8000)
