import os, hashlib, secrets, time, json
from contextlib import contextmanager, asynccontextmanager
from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel, Field
import mysql.connector
import sqlite3
import psycopg
from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, Response
WEB_DEMO = os.getenv("WEB_DEMO") == "1"
if WEB_DEMO:
    if os.getenv("DATABASE_URL"):
        from postgres_db import connect as demo_connect
    else:
        from demo_db import connect as demo_connect
from practice import TASKS, META, run_query, check
from mentor_ai import advise
import cloud_ai
import auth_security
import firebase_auth
import nickname
import teacher_ai
import grade_analytics
import grade_export
import progress_ai
import chat_ai
import ai_bridge
import remote_ai
from datetime import date
from fastapi import Request
from mysql_lab import run as run_lab
if WEB_DEMO:
    from web_lab import run as run_lab, SYNTAX_ONLY
else:
    SYNTAX_ONLY = set()

@contextmanager
def db():
    if WEB_DEMO:
        with demo_connect() as c:
            yield c
        return
    conn = mysql.connector.connect(host=os.getenv('DB_HOST','localhost'), user='mentor', password=os.environ['DB_PASSWORD'], database=os.getenv('DB_NAME','sql_mentor_ai'))
    cur = conn.cursor(dictionary=True)
    try:
        yield cur
        conn.commit()
    finally:
        cur.close(); conn.close()

def password_hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=bytes.fromhex(salt), n=16384, r=8, p=1).hex()

@asynccontextmanager
async def lifespan(app):
    if os.getenv("AI_REMOTE_DEMO")=="1" and not remote_ai.enabled():
        raise RuntimeError("Remote demo requires isolated SQLite, separate key, no Firebase or other AI mode")
    for attempt in range(30):
        try:
            with db() as c:
                c.execute('CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) NOT NULL, email VARCHAR(254) UNIQUE NOT NULL, salt CHAR(32) NOT NULL, password_hash CHAR(128) NOT NULL, role VARCHAR(20) NOT NULL DEFAULT "student")')
                c.execute('CREATE TABLE IF NOT EXISTS sessions (token_hash CHAR(64) PRIMARY KEY, user_id INT NOT NULL, expires BIGINT NOT NULL, FOREIGN KEY(user_id) REFERENCES users(id))')
                c.execute('CREATE TABLE IF NOT EXISTS practice_attempts (id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, task_id INT NOT NULL, query_text TEXT NOT NULL, verdict VARCHAR(20) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(user_id) REFERENCES users(id))')
                c.execute("CREATE TABLE IF NOT EXISTS teacher_reviews (attempt_id BIGINT PRIMARY KEY, teacher_id INT NOT NULL, score INT NOT NULL, feedback TEXT NOT NULL, updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP, FOREIGN KEY(attempt_id) REFERENCES practice_attempts(id), FOREIGN KEY(teacher_id) REFERENCES users(id))")
                c.execute("CREATE TABLE IF NOT EXISTS review_criteria (attempt_id BIGINT PRIMARY KEY, criteria_json TEXT NOT NULL, FOREIGN KEY(attempt_id) REFERENCES teacher_reviews(attempt_id))")
                c.execute("CREATE TABLE IF NOT EXISTS mentor_ai_log (id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, task_id INT NOT NULL, attempt_id BIGINT NULL, result_json TEXT NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(user_id) REFERENCES users(id))")
                c.execute("CREATE TABLE IF NOT EXISTS learning_groups (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100) UNIQUE NOT NULL)")
                c.execute("CREATE TABLE IF NOT EXISTS admin_user_state (user_id INT PRIMARY KEY, blocked BOOLEAN NOT NULL DEFAULT FALSE, group_id INT NULL, FOREIGN KEY(user_id) REFERENCES users(id), FOREIGN KEY(group_id) REFERENCES learning_groups(id))")
                c.execute("CREATE TABLE IF NOT EXISTS admin_audit (id BIGINT AUTO_INCREMENT PRIMARY KEY, actor_id INT NOT NULL, action VARCHAR(40) NOT NULL, detail VARCHAR(500) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
                c.execute("CREATE TABLE IF NOT EXISTS platform_settings (id INT PRIMARY KEY, llm_allowed BOOLEAN NOT NULL DEFAULT TRUE)")
                c.execute("CREATE TABLE IF NOT EXISTS practice_events (id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, task_id INT NOT NULL, event_type VARCHAR(20) NOT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(user_id) REFERENCES users(id))")
                c.execute("CREATE TABLE IF NOT EXISTS cloud_ai_usage (id BIGINT AUTO_INCREMENT PRIMARY KEY, user_id INT NOT NULL, usage_day VARCHAR(10) NOT NULL, FOREIGN KEY(user_id) REFERENCES users(id))")
                c.execute("CREATE TABLE IF NOT EXISTS auth_rate_limits (scope VARCHAR(100) NOT NULL, bucket BIGINT NOT NULL, hits INT NOT NULL, expires BIGINT NOT NULL, PRIMARY KEY(scope,bucket))")
                c.execute("CREATE TABLE IF NOT EXISTS firebase_identities (identity_hash CHAR(64) PRIMARY KEY, user_id INT UNIQUE NOT NULL, FOREIGN KEY(user_id) REFERENCES users(id))")
                c.execute(nickname.SCHEMA)
                if chat_ai.enabled(): c.execute(chat_ai.SCHEMA)
                c.execute("INSERT IGNORE INTO platform_settings(id,llm_allowed) VALUES(1,TRUE)")
            if remote_ai.enabled():
                seed_remote_demo()
            break
        except (mysql.connector.Error, sqlite3.Error, psycopg.Error):
            if attempt == 29: raise
            time.sleep(2)
    yield

def seed_remote_demo():
    # Separate, disposable SQLite database only. Never reuse existing accounts.
    passwords={role:os.getenv('AI_REMOTE_'+role.upper()+'_PASSWORD','') for role in ('teacher','student')}
    if any(not 16<=len(p)<=128 for p in passwords.values()) or passwords['teacher']==passwords['student']:
        raise RuntimeError('Set two different demo passwords (16–128 characters)')
    with db() as c:
        c.execute('SELECT email FROM users ORDER BY email'); emails=[r['email'] for r in c.fetchall()]
        expected=['student@example.invalid','teacher@example.invalid']
        if emails and emails!=expected: raise RuntimeError('Use a fresh isolated demo database')
        if emails: return
        c.execute('INSERT INTO learning_groups(name) VALUES(%s)',('Fictional remote demo',))
        c.execute('SELECT id FROM learning_groups WHERE name=%s',('Fictional remote demo',)); gid=c.fetchone()['id']
        for role in ('teacher','student'):
            salt=secrets.token_hex(16); email=role+'@example.invalid'
            c.execute('INSERT INTO users(name,email,salt,password_hash,role) VALUES(%s,%s,%s,%s,%s)',('Demo '+role,email,salt,password_hash(passwords[role],salt),role))
            c.execute('SELECT id FROM users WHERE email=%s',(email,)); uid=c.fetchone()['id']
            c.execute('INSERT INTO admin_user_state(user_id,blocked,group_id) VALUES(%s,%s,%s)',(uid,False,gid))
            if role=='student':
                c.execute('INSERT INTO practice_attempts(user_id,task_id,query_text,verdict) VALUES(%s,%s,%s,%s)',(uid,1,'SELECT id,name,score FROM students','correct'))


app = FastAPI(title='SQL Mentor AI', lifespan=lifespan)

@app.middleware('http')
async def security_headers(request:Request, call_next):
    response = await call_next(request)
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Referrer-Policy'] = 'no-referrer'
    response.headers['Permissions-Policy'] = 'camera=(), microphone=(), geolocation=()'
    if request.url.path.startswith('/api/'):
        response.headers['Cache-Control'] = 'no-store'
    if WEB_DEMO:
        response.headers['Strict-Transport-Security'] = 'max-age=31536000'
    return response


def limit_auth(action, identity, per_limit, global_limit, seconds):
    with db() as c:
        allowed = auth_security.reserve(c,action,identity,per_limit,global_limit,seconds)
    if not allowed:
        raise HTTPException(429,'Слишком много попыток. Повторите позже.',headers={'Retry-After':str(seconds)})

def limit_local_ai(uid):
    # Shared quota across chat, hints and teacher analysis; reserve before inference.
    limit_auth('local_ai', str(uid), 10, 30, 60)

class Register(BaseModel):
    name: str = Field(min_length=1,max_length=100)
    email: str = Field(min_length=3,max_length=254,pattern=r'^[^\s@]+@[^\s@]+\.[^\s@]+$')
    password: str = Field(min_length=8,max_length=128)
class Login(BaseModel):
    email: str = Field(max_length=254)
    password: str = Field(max_length=128)

def digest(token): return hashlib.sha256(token.encode()).hexdigest()

@app.get('/api/health')
def health():
    with db() as c: c.execute('SELECT 1'); c.fetchone()
    return {'status':'ok'}

@app.get('/api/firebase/config')
def firebase_config():
    return {'config':firebase_auth.config()}

class FirebaseLogin(BaseModel):
    id_token: str = Field(min_length=10,max_length=8192)
    consent: bool = False

@app.post('/api/firebase/login')
def firebase_login(data:FirebaseLogin):
    config=firebase_auth.config()
    if not config: raise HTTPException(503,'Вход через Firebase отключён')
    if not data.consent: raise HTTPException(422,'Подтвердите ознакомление с правилами данных')
    limit_auth('firebase', 'exchange', 120, 120, 300)
    try:
        claims=firebase_auth.verify(data.id_token,config['projectId'])
        firebase_auth.check_account(data.id_token,claims,config['apiKey'])
    except Exception:
        raise HTTPException(401,'Не удалось подтвердить вход Firebase')
    identity=digest(config['projectId']+':'+claims['sub'])
    # Never link existing accounts by email; do not copy real email into Neon.
    alias='firebase-'+identity[:48]+'@accounts.invalid'
    try:
        with db() as c:
            # Serialize creation of linked users, including concurrent first logins.
            c.execute('SELECT id FROM platform_settings WHERE id=1 FOR UPDATE'); c.fetchone()
            c.execute('SELECT user_id FROM firebase_identities WHERE identity_hash=%s',(identity,)); link=c.fetchone()
            if link: uid=link['user_id']
            else:
                salt=secrets.token_hex(16)
                name='Student '+identity[:8]
                c.execute('INSERT INTO users(name,email,salt,password_hash,role) VALUES(%s,%s,%s,%s,%s)',(name,alias,salt,password_hash(secrets.token_urlsafe(48),salt),'student'))
                c.execute('SELECT id FROM users WHERE email=%s',(alias,)); uid=c.fetchone()['id']
                c.execute('INSERT INTO firebase_identities(identity_hash,user_id) VALUES(%s,%s)',(identity,uid))
            c.execute('SELECT blocked FROM admin_user_state WHERE user_id=%s',(uid,)); state=c.fetchone()
            if state and state['blocked']: raise HTTPException(403,'Аккаунт заблокирован')
            token=secrets.token_urlsafe(32)
            expires=firebase_auth.session_expiry(claims)
            c.execute('DELETE FROM sessions WHERE expires<=%s',(int(time.time()),))
            c.execute('INSERT INTO sessions VALUES(%s,%s,%s)',(digest(token),uid,expires))
    except psycopg.Error:
        raise HTTPException(503,'Не удалось завершить вход')
    return {'token':token}

@app.post('/api/register',status_code=201)
def register(data:Register):
    if remote_ai.enabled(): raise HTTPException(403,'Registration disabled in isolated AI demo')
    if WEB_DEMO and not data.email.lower().endswith('@example.invalid'):
        raise HTTPException(422,'Для демо используйте вымышленный адрес вида student@example.invalid')
    if not data.name.strip(): raise HTTPException(422,'Введите имя')
    limit_auth('register',data.email.lower().strip(),3,30,3600)
    salt=secrets.token_hex(16)
    try:
        with db() as c:
            c.execute('INSERT INTO users(name,email,salt,password_hash,role) VALUES(%s,%s,%s,%s,%s)',(data.name.strip(),data.email.lower().strip(),salt,password_hash(data.password,salt),'student'))
    except (mysql.connector.IntegrityError, sqlite3.IntegrityError, psycopg.errors.UniqueViolation):
        raise HTTPException(409,'Email уже зарегистрирован')
    return {'message':'Аккаунт создан'}

@app.post('/api/login')
def login(data:Login):
    limit_auth('login',data.email.lower().strip(),8,120,300)
    with db() as c:
        c.execute('SELECT * FROM users WHERE email=%s FOR UPDATE',(data.email.lower().strip(),)); u=c.fetchone()
        calculated=password_hash(data.password,u['salt'] if u else '00'*16)
        if u:
            c.execute('SELECT user_id FROM firebase_identities WHERE user_id=%s',(u['id'],))
            if c.fetchone(): raise HTTPException(401,'Неверный email или пароль')
        if not u or not secrets.compare_digest(u['password_hash'],calculated): raise HTTPException(401,'Неверный email или пароль')
        c.execute('SELECT blocked FROM admin_user_state WHERE user_id=%s',(u['id'],))
        state=c.fetchone()
        if state and state['blocked']: raise HTTPException(403,'Аккаунт заблокирован')
        token=secrets.token_urlsafe(32)
        c.execute('DELETE FROM sessions WHERE expires<=%s',(int(time.time()),))
        c.execute('INSERT INTO sessions VALUES(%s,%s,%s)',(digest(token),u['id'],int(time.time())+3600))
    return {'token':token}

def bearer(authorization):
    if not authorization or not authorization.startswith('Bearer '): raise HTTPException(401,'Войдите в аккаунт')
    token=authorization[7:]
    if len(token)!=43 or not all(ch.isascii() and (ch.isalnum() or ch in '-_') for ch in token): raise HTTPException(401,'Войдите в аккаунт')
    return digest(token)

@app.get('/api/me')
def me(authorization:str|None=Header(default=None)):
    with db() as c:
        c.execute('SELECT u.id,u.name,u.email,u.role FROM users u JOIN sessions s ON s.user_id=u.id LEFT JOIN admin_user_state st ON st.user_id=u.id WHERE s.token_hash=%s AND s.expires>%s AND COALESCE(st.blocked,0)=0',(bearer(authorization),int(time.time()))); u=c.fetchone()
    if not u: raise HTTPException(401,'Сессия истекла')
    with db() as c:
        c.execute('SELECT user_id FROM firebase_identities WHERE user_id=%s',(u['id'],)); u['firebase']=bool(c.fetchone())
        u['nickname_next_change']=nickname.next_change(c,u['id'])
    if u['firebase'] and not firebase_auth.config(): raise HTTPException(401,'Сессия истекла')
    return u

class NicknameChange(BaseModel):
    name: str = Field(min_length=1,max_length=100)

@app.post('/api/profile/nickname')
def change_nickname(data:NicknameChange,authorization:str|None=Header(default=None)):
    u=me(authorization)
    with db() as c:
        status, next_at=nickname.change(c,u['id'],data.name,int(time.time()))
        if status=='invalid': raise HTTPException(422,'Никнейм: 3–30 символов, буквы, цифры, пробел, точка, дефис или подчёркивание')
        if status=='missing': raise HTTPException(401,'Сессия истекла')
        if status=='limited': raise HTTPException(429,'Никнейм можно менять один раз в 30 дней')
    return me(authorization)

@app.post('/api/logout')
def logout(authorization:str|None=Header(default=None)):
    with db() as c: c.execute('DELETE FROM sessions WHERE token_hash=%s',(bearer(authorization),))
    return {'ok':True}


class PracticeRequest(BaseModel):
    task_id: int
    sql: str = Field(min_length=1, max_length=4000)
    submit: bool = False

@app.get('/api/practice')
def practice_tasks(authorization: str|None=Header(default=None)):
    u=me(authorization)
    with db() as c:
        c.execute('SELECT DISTINCT task_id FROM practice_attempts WHERE user_id=%s AND verdict=%s',(u['id'],'correct'))
        solved=[r['task_id'] for r in c.fetchall()]
    return {'tasks':[{'id':t[0],'title':t[1],'description':t[2],'topic':META[t[0]][0],'level':META[t[0]][1],'hint':META[t[0]][2], 'mode': ('syntax' if t[0] in SYNTAX_ONLY else 'sqlite' if WEB_DEMO or t[0]<19 else 'mysql')} for t in TASKS], 'solved':solved}

@app.post('/api/practice/run')
def practice_run(data:PracticeRequest, authorization: str|None=Header(default=None)):
    u=me(authorization)
    task=next((t for t in TASKS if t[0]==data.task_id),None)
    if not task: raise HTTPException(404,'Задание не найдено')
    result={'columns':[], 'rows':[], 'message':'', 'verdict':'error'}
    try:
        if task[0]>=19:
            cols,rows,lab_ok=run_lab(task[0],data.sql)
        else:
            cols,rows=run_query(data.sql)
        result.update(columns=cols,rows=rows,verdict='executed',message='Синтаксис проверен (без выполнения MySQL)' if task[0] in SYNTAX_ONLY else 'Запрос выполнен')
        if data.submit:
            ok=lab_ok if task[0]>=19 else check(task,data.sql)
            result.update(verdict='correct' if ok else 'incorrect',message=('Синтаксис верный! Выполнение MySQL не проверялось.' if task[0] in SYNTAX_ONLY else 'Решение верное!') if ok else 'Результат отличается от ожидаемого')
    except (sqlite3.Error, ValueError, OverflowError) as e:
        result['message']=str(e)
    with db() as c:
        c.execute('INSERT INTO practice_attempts(user_id,task_id,query_text,verdict) VALUES(%s,%s,%s,%s)',(u['id'],data.task_id,data.sql,result['verdict']))
    return result

class PracticeEvent(BaseModel):
    task_id: int
    event_type: str = Field(pattern=r'^paste$')

@app.post('/api/practice/event')
def practice_event(data:PracticeEvent, authorization:str|None=Header(default=None)):
    u=me(authorization)
    if u['role']!='student': raise HTTPException(403,'Требуется роль студента')
    if not any(t[0]==data.task_id for t in TASKS): raise HTTPException(404,'Задание не найдено')
    with db() as c:
        c.execute('SELECT id FROM users WHERE id=%s FOR UPDATE',(u['id'],)); c.fetchone()
        c.execute('SELECT COUNT(*) AS n FROM practice_events WHERE user_id=%s AND created_at >= %s',(u['id'],time.strftime('%Y-%m-%d %H:%M:%S',time.gmtime(time.time()-60))))
        if c.fetchone()['n']>=30: raise HTTPException(429,'Слишком много событий')
        c.execute('INSERT INTO practice_events(user_id,task_id,event_type) VALUES(%s,%s,%s)',(u['id'],data.task_id,data.event_type))
    return {'ok':True}

@app.get('/api/practice/history')
def practice_history(authorization: str|None=Header(default=None)):
    u=me(authorization)
    with db() as c:
        c.execute('SELECT id, task_id, query_text, verdict, created_at FROM practice_attempts WHERE user_id=%s ORDER BY id DESC LIMIT 30',(u['id'],))
        return c.fetchall()

# A teacher must be assigned to the same non-null group as the student.
TEACHER_SCOPE = "EXISTS (SELECT 1 FROM admin_user_state ts JOIN admin_user_state ss ON ss.group_id=ts.group_id WHERE ts.user_id=%s AND ss.user_id=u.id AND ts.blocked=0 AND ss.blocked=0)"

def require_teacher(authorization):
    u=me(authorization)
    if u['role']!='teacher':
        raise HTTPException(403,'Требуется роль преподавателя')
    return u

# A fixed synthetic connection test; actual educational inference remains private.
@app.get('/api/teacher/bridge/status')
def bridge_status(authorization:str|None=Header(default=None)):
    u=require_teacher(authorization)
    if not ai_bridge.enabled(): return {'enabled':False,'online':False,'state':'idle','answer':None}
    return {'enabled':True,**ai_bridge.PILOT.status(u['id'])}

@app.post('/api/teacher/bridge/test')
def bridge_test(authorization:str|None=Header(default=None)):
    u=require_teacher(authorization)
    if not ai_bridge.enabled() or not llm_allowed(): raise HTTPException(403,'Pilot disabled')
    limit_auth('bridge_test',str(u['id']),2,4,60)
    try: ai_bridge.PILOT.start(u['id'])
    except ValueError as e: raise HTTPException(409,str(e))
    return {'ok':True}

@app.post('/api/bridge/poll')
def bridge_poll(authorization:str|None=Header(default=None)):
    if not ai_bridge.authorized(authorization): raise HTTPException(403,'Pilot unavailable')
    return ai_bridge.PILOT.poll()

class BridgeResult(BaseModel):
    job_id:str=Field(pattern=r'^[a-f0-9]{32}$')
    answer:str=Field(max_length=1600)
    failed:bool=False

@app.post('/api/bridge/finish')
def bridge_finish(data:BridgeResult,authorization:str|None=Header(default=None)):
    if not ai_bridge.authorized(authorization): raise HTTPException(403,'Pilot unavailable')
    if not data.failed and not data.answer.strip(): raise HTTPException(422,'Empty answer')
    if not ai_bridge.PILOT.finish(data.job_id,data.answer,data.failed): raise HTTPException(409,'Test expired')
    return {'ok':True}

@app.get('/api/remote-ai/status')
def remote_ai_status(authorization:str|None=Header(default=None)):
    me(authorization)
    return {'enabled':remote_ai.enabled() and llm_allowed(),'online':remote_ai.enabled() and llm_allowed() and remote_ai.QUEUE.online(),'busy':remote_ai.enabled() and remote_ai.QUEUE.busy()}

@app.post('/api/remote-ai/poll')
def remote_ai_poll(authorization:str|None=Header(default=None)):
    if not remote_ai.authorized(authorization) or not llm_allowed(): raise HTTPException(403,'Remote demo unavailable')
    return remote_ai.QUEUE.poll()

class RemoteResult(BaseModel):
    job_id:str=Field(pattern=r'^[a-f0-9]{32}$')
    answer:str=Field(max_length=12000)
    failed:bool=False

@app.post('/api/remote-ai/finish')
def remote_ai_finish(data:RemoteResult,authorization:str|None=Header(default=None)):
    if not remote_ai.authorized(authorization) or not llm_allowed(): raise HTTPException(403,'Remote demo unavailable')
    if not remote_ai.QUEUE.finish(data.job_id,data.answer,data.failed): raise HTTPException(409,'Request expired')
    return {'ok':True}

@app.get('/api/teacher/students')
def teacher_students(authorization:str|None=Header(default=None)):
    teacher=require_teacher(authorization)
    with db() as c:
        c.execute("SELECT u.id,u.name,u.email,COUNT(a.id) AS attempts,COUNT(DISTINCT CASE WHEN a.verdict='correct' THEN a.task_id END) AS solved FROM users u LEFT JOIN practice_attempts a ON a.user_id=u.id WHERE u.role='student' AND "+TEACHER_SCOPE+" GROUP BY u.id,u.name,u.email ORDER BY u.name,u.id",(teacher['id'],))
        return c.fetchall()

def scoped_grade_rows(student_id,task_id,start,end,authorization):
    teacher=require_teacher(authorization)
    try:
        extra,args=grade_analytics.filters(student_id,task_id,start,end)
    except (ValueError,OverflowError):
        raise HTTPException(422,'Некорректный период')
    with db() as c:
        c.execute("SELECT a.user_id,u.name AS student_name,a.task_id,r.score,r.updated_at,rc.criteria_json FROM teacher_reviews r JOIN practice_attempts a ON a.id=r.attempt_id JOIN users u ON u.id=a.user_id LEFT JOIN review_criteria rc ON rc.attempt_id=a.id WHERE u.role='student' AND "+TEACHER_SCOPE+extra+" ORDER BY r.updated_at DESC LIMIT 10001",(teacher['id'],)+args)
        rows=c.fetchall()
    if len(rows)>10000: raise HTTPException(422,'Сократите период отчёта')
    return rows

@app.get('/api/teacher/grade-analytics')
def teacher_grade_analytics(student_id:int|None=None,task_id:int|None=None,start:date|None=None,end:date|None=None,authorization:str|None=Header(default=None)):
    return grade_analytics.report(scoped_grade_rows(student_id,task_id,start,end,authorization))

@app.get('/api/teacher/progress-ai/status')
def teacher_progress_status(authorization:str|None=Header(default=None)):
    require_teacher(authorization)
    return {'enabled':progress_ai.enabled() and llm_allowed()}

@app.post('/api/teacher/progress-ai')
def teacher_progress_ai(student_id:int|None=None,task_id:int|None=None,start:date|None=None,end:date|None=None,lang:str='ru',authorization:str|None=Header(default=None)):
    u=require_teacher(authorization)
    if not progress_ai.enabled() or not llm_allowed():
        raise HTTPException(403,'Локальный анализ успеваемости недоступен')
    report=grade_analytics.report(scoped_grade_rows(student_id,task_id,start,end,authorization))
    if not report['count']: raise HTTPException(422,'Нет оценок для анализа')
    limit_local_ai(u['id'])
    try:
        result=progress_ai.request_model(report,lang)
    except (OSError,ValueError,TypeError,KeyError,IndexError,AttributeError):
        raise HTTPException(503,'Не удалось получить рекомендации Qwen')
    return Response(json.dumps({'result':result,'count':report['count'],'students':report['students']},ensure_ascii=False),media_type='application/json',headers={'Cache-Control':'no-store'})

@app.get('/api/teacher/grade-export/{fmt}')
def teacher_grade_export(fmt:str,student_id:int|None=None,task_id:int|None=None,start:date|None=None,end:date|None=None,lang:str='ru',authorization:str|None=Header(default=None)):
    rows=scoped_grade_rows(student_id,task_id,start,end,authorization)
    if fmt not in ('pdf','xlsx'): raise HTTPException(400,'Unsupported export format')
    if fmt=='pdf' and len(rows)>2000: raise HTTPException(422,'Сократите период отчёта')
    try:
        data=getattr(grade_export,fmt)(rows,lang,student_id,task_id,start,end)
    except RuntimeError:
        raise HTTPException(503,'Report generation unavailable')
    media='application/pdf' if fmt=='pdf' else 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    return Response(data,media_type=media,headers={'Content-Disposition':f'attachment; filename="sql-mentor-report.{fmt}"','Cache-Control':'no-store'})

@app.get('/api/teacher/students/{student_id}/attempts')
def teacher_attempts(student_id:int,authorization:str|None=Header(default=None)):
    teacher=require_teacher(authorization)
    with db() as c:
        c.execute("SELECT a.id,a.task_id,a.query_text,a.verdict,a.created_at,r.score,r.feedback,rc.criteria_json FROM practice_attempts a JOIN users u ON u.id=a.user_id LEFT JOIN teacher_reviews r ON r.attempt_id=a.id LEFT JOIN review_criteria rc ON rc.attempt_id=a.id WHERE u.role='student' AND u.id=%s AND "+TEACHER_SCOPE+" ORDER BY a.id DESC LIMIT 100",(student_id,teacher['id']))
        return c.fetchall()

@app.get('/api/teacher/students/{student_id}/activity')
def teacher_activity(student_id:int,authorization:str|None=Header(default=None)):
    teacher=require_teacher(authorization)
    with db() as c:
        c.execute("SELECT u.id FROM users u WHERE u.role='student' AND u.id=%s AND "+TEACHER_SCOPE,(student_id,teacher['id']))
        if not c.fetchone(): raise HTTPException(404,'Студент не найден')
        c.execute("SELECT task_id,event_type,created_at FROM practice_events WHERE user_id=%s ORDER BY id DESC LIMIT 100",(student_id,))
        rows=c.fetchall()
        c.execute("SELECT task_id,created_at FROM mentor_ai_log WHERE user_id=%s AND attempt_id IS NULL ORDER BY id DESC LIMIT 100",(student_id,))
        for r in c.fetchall(): rows.append({**r,'event_type':'helper'})
    return sorted(rows,key=lambda r:str(r['created_at']),reverse=True)[:100]

WEIGHTS = [10,20,40,10,10,10]

class Review(BaseModel):
    criteria:list[int]=Field(min_length=6,max_length=6)
    feedback:str=Field(min_length=1,max_length=2000)

@app.post('/api/teacher/attempts/{attempt_id}/review')
def teacher_review(attempt_id:int,data:Review,authorization:str|None=Header(default=None)):
    teacher=require_teacher(authorization)
    if any(not 0 <= v <= 100 for v in data.criteria): raise HTTPException(422,"Баллы должны быть от 0 до 100")
    score=(sum(v*w for v,w in zip(data.criteria,WEIGHTS))+50)//100
    if not data.feedback.strip(): raise HTTPException(422,'Введите комментарий')
    with db() as c:
        c.execute("SELECT a.id FROM practice_attempts a JOIN users u ON u.id=a.user_id WHERE a.id=%s AND u.role='student' AND "+TEACHER_SCOPE,(attempt_id,teacher['id']))
        if not c.fetchone(): raise HTTPException(404,'Попытка не найдена')
        c.execute('INSERT INTO teacher_reviews(attempt_id,teacher_id,score,feedback) VALUES(%s,%s,%s,%s) ON DUPLICATE KEY UPDATE teacher_id=%s,score=%s,feedback=%s',(attempt_id,teacher['id'],score,data.feedback.strip(),teacher['id'],score,data.feedback.strip()))
        c.execute('INSERT INTO review_criteria(attempt_id,criteria_json) VALUES(%s,%s) ON DUPLICATE KEY UPDATE criteria_json=%s',(attempt_id,json.dumps(data.criteria),json.dumps(data.criteria)))
    return {'ok':True,'score':score}

@app.get('/api/reviews')
def own_reviews(authorization:str|None=Header(default=None)):
    u=me(authorization)
    with db() as c:
        c.execute('SELECT a.id,a.task_id,a.query_text,r.score,r.feedback,r.updated_at,rc.criteria_json FROM teacher_reviews r LEFT JOIN review_criteria rc ON rc.attempt_id=r.attempt_id JOIN practice_attempts a ON a.id=r.attempt_id WHERE a.user_id=%s ORDER BY r.updated_at DESC LIMIT 100',(u['id'],))
        return c.fetchall()


class AdviceRequest(BaseModel):
    task_id:int
    sql:str=Field(min_length=1,max_length=4000)
    external:bool=False
    language:str=Field(default="ru",pattern="^(ru|kk|en)$")

class DraftRequest(BaseModel):
    external:bool=False
    language:str=Field(default="ru",pattern="^(ru|kk|en)$")

class ChatTitle(BaseModel):
    title:str=Field(min_length=1,max_length=80)

class ChatQuestion(BaseModel):
    task_id:int
    language:str=Field(default='ru',pattern='^(ru|kk|en)$')
    question:str=Field(min_length=1,max_length=800)


def chat_user(authorization):
    u=me(authorization)
    if not chat_ai.enabled() or not llm_allowed(): raise HTTPException(403,'Local chat unavailable')
    return u['id']

@app.get('/api/chat/status')
def chat_status(authorization:str|None=Header(default=None)):
    me(authorization)
    return {'enabled':chat_ai.enabled() and llm_allowed()}

@app.get('/api/chat/list')
def chat_list(authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    with db() as c: return chat_ai.list_chats(c,uid)

@app.post('/api/chat/create')
def chat_create(data:ChatTitle,authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    if not data.title.strip(): raise HTTPException(422,'Empty title')
    with db() as c:
        try: return {'id':chat_ai.create(c,uid,data.title.strip())}
        except ValueError: raise HTTPException(409,'Chat limit reached (20)')

@app.get('/api/chat/{cid}')
def chat_get(cid:str,authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    with db() as c: row=chat_ai.get_chat(c,uid,cid)
    if not row: raise HTTPException(404,'Chat not found')
    return row

@app.post('/api/chat/{cid}/rename')
def chat_rename(cid:str,data:ChatTitle,authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    if not data.title.strip(): raise HTTPException(422,'Empty title')
    with db() as c:
        if not chat_ai.get_chat(c,uid,cid): raise HTTPException(404,'Chat not found')
        chat_ai.rename(c,uid,cid,data.title.strip())
    return {'ok':True}

@app.post('/api/chat/{cid}/delete')
def chat_delete(cid:str,authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    with db() as c: chat_ai.delete(c,uid,cid)
    return {'ok':True}

@app.post('/api/chat/{cid}/send')
def chat_send(cid:str,data:ChatQuestion,authorization:str|None=Header(default=None)):
    uid=chat_user(authorization)
    if data.task_id not in META or not data.question.strip(): raise HTTPException(422,'Invalid question or task')
    with db() as c: row=chat_ai.get_chat(c,uid,cid)
    if not row: raise HTTPException(404,'Chat not found')
    if len(row['messages'])>=chat_ai.MAX_MESSAGES: raise HTTPException(409,'Chat full; create a new chat')
    limit_local_ai(uid)
    try: answer,sources=chat_ai.request(data.task_id,data.language,row['messages'],data.question.strip())
    except (OSError,ValueError,KeyError,IndexError,TypeError): raise HTTPException(503,'Local model unavailable or busy')
    if chat_user(authorization)!=uid: raise HTTPException(403,'Session changed')
    with db() as c:
        if not chat_ai.append(c,uid,cid,row['messages'],data.question.strip(),answer,sources,data.task_id): raise HTTPException(409,'Chat changed; reload')
        return chat_ai.get_chat(c,uid,cid)

@app.get('/api/ai/status')
def ai_status(authorization:str|None=Header(default=None)):
    u=me(authorization)
    with db() as c: left=cloud_ai.remaining(c,u['id'])
    return {'llama':llm_allowed(), 'teacher_local':teacher_ai.local_configured() and llm_allowed(), 'cloud':WEB_DEMO and cloud_ai.configured() and llm_allowed(), 'remaining':left}

def generate_advice(user,task_id,sql,external,attempt_id=None,language="ru"):
    task=next((t for t in TASKS if t[0]==task_id),None)
    if not task: raise HTTPException(404,'Задание не найдено')
    if WEB_DEMO and not teacher_ai.local_configured():
        result=advise(task,sql,False)
        if external:
            result['cloud_status']='unavailable'
            if cloud_ai.configured() and llm_allowed():
                try:
                    cloud_ai.sanitized_sql(sql)
                    with db() as c: reserved=cloud_ai.reserve(c,user['id'])
                    if reserved:
                        result['feedback']=cloud_ai.analyze(task,sql,result['criteria'][2],language)
                        result.update(source='cloud',cloud_status='ok')
                    else: result['cloud_status']='limit'
                except (OSError,ValueError,TypeError,KeyError,AttributeError): pass
        with db() as c: result['remaining']=cloud_ai.remaining(c,user['id'])
    else:
        if external and not llm_allowed(): raise HTTPException(403,'Локальная LLM отключена администратором')
        if external: limit_local_ai(user['id'])
        try: result=advise(task,sql,external,language=language)
        except ValueError as e:
            if not remote_ai.enabled(): raise HTTPException(503,str(e))
            result=advise(task,sql,False,language=language)
            result['local_status']='unavailable'
    with db() as c:
        c.execute('INSERT INTO mentor_ai_log(user_id,task_id,attempt_id,result_json) VALUES(%s,%s,%s,%s)',(user['id'],task_id,attempt_id,json.dumps(result,ensure_ascii=False)))
    return result

@app.post('/api/ai/help')
def ai_help(data:AdviceRequest,authorization:str|None=Header(default=None)):
    return generate_advice(me(authorization),data.task_id,data.sql,data.external,language=data.language)

@app.get('/api/ai/history')
def ai_history(authorization:str|None=Header(default=None)):
    u=me(authorization)
    with db() as c:
        c.execute('SELECT id,task_id,result_json,created_at FROM mentor_ai_log WHERE user_id=%s AND attempt_id IS NULL ORDER BY id DESC LIMIT 20',(u['id'],))
        return c.fetchall()

@app.post('/api/teacher/attempts/{attempt_id}/draft')
def ai_draft(attempt_id:int,data:DraftRequest,authorization:str|None=Header(default=None)):
    u=require_teacher(authorization)
    with db() as c:
        c.execute("SELECT a.task_id,a.query_text,a.user_id FROM practice_attempts a JOIN users u ON u.id=a.user_id WHERE a.id=%s AND u.role='student' AND "+TEACHER_SCOPE,(attempt_id,u['id'])); a=c.fetchone()
    if not a: raise HTTPException(404,'Попытка не найдена')
    with db() as c:
        c.execute("SELECT r.score,rc.criteria_json FROM teacher_reviews r JOIN practice_attempts a ON a.id=r.attempt_id JOIN users u ON u.id=a.user_id LEFT JOIN review_criteria rc ON rc.attempt_id=a.id WHERE a.user_id=%s AND a.id<%s AND u.role='student' AND "+TEACHER_SCOPE+" ORDER BY a.id DESC LIMIT 100",(a['user_id'],attempt_id,u['id']))
        history=teacher_ai.summarize(c.fetchall())
    task=next((t for t in TASKS if t[0]==a['task_id']),None)
    if not task: raise HTTPException(404,'Задание не найдено')
    result=advise(task,a['query_text'],False)
    if a['task_id'] in SYNTAX_ONLY: result['criteria'][2]=None
    result['history']=history
    if data.external and teacher_ai.local_configured():
        if not llm_allowed(): raise HTTPException(403,'Локальная LLM отключена администратором')
        limit_local_ai(u['id'])
        try: result=teacher_ai.request_model(task,a['query_text'],result,history,data.language)
        except (OSError,ValueError,TypeError,KeyError,IndexError):
            result['local_status']='unavailable'
    elif data.external:
        # Preserve existing cloud hints; cloud model does not assign grades.
        result=generate_advice(u,a['task_id'],a['query_text'],True,attempt_id,language=data.language)
        if a['task_id'] in SYNTAX_ONLY: result['criteria'][2]=None
        result['history']=history
        return result
    with db() as c:
        c.execute('INSERT INTO mentor_ai_log(user_id,task_id,attempt_id,result_json) VALUES(%s,%s,%s,%s)',(u['id'],a['task_id'],attempt_id,json.dumps(result,ensure_ascii=False)))
    return result

# v0.7: analytics, read-only; students only see their own data.
@app.get('/api/analytics')
def analytics(authorization:str|None=Header(default=None)):
    u=me(authorization)
    teacher=u['role']=='teacher'
    scope="u.role='student' AND "+TEACHER_SCOPE if teacher else 'u.id=%s'
    args=(u['id'],)
    with db() as c:
        c.execute(f"SELECT a.task_id,a.verdict,COUNT(*) AS n,COUNT(DISTINCT a.user_id) AS people FROM practice_attempts a JOIN users u ON u.id=a.user_id WHERE {scope} GROUP BY a.task_id,a.verdict",args)
        attempts=c.fetchall()
        c.execute(f"SELECT DATE(a.created_at) AS day,a.verdict,COUNT(*) AS n FROM practice_attempts a JOIN users u ON u.id=a.user_id WHERE {scope} AND a.created_at>=CURRENT_DATE - INTERVAL 29 DAY GROUP BY DATE(a.created_at),a.verdict ORDER BY day",args)
        days=c.fetchall()
        c.execute(f"SELECT r.score,rc.criteria_json FROM teacher_reviews r JOIN practice_attempts a ON a.id=r.attempt_id JOIN users u ON u.id=a.user_id LEFT JOIN review_criteria rc ON rc.attempt_id=a.id WHERE {scope}",args)
        reviews=c.fetchall()
    topics={}
    totals={k:0 for k in ('correct','incorrect','executed','error')}
    for t in TASKS:
        topic=META[t[0]][0]
        row=topics.setdefault(topic,{'topic':topic,'tasks':0,'solved':0,'correct':0,'incorrect':0,'error':0,'executed':0})
        row['tasks']+=1
        for a in attempts:
            if a['task_id']!=t[0] or a['verdict'] not in totals: continue
            k=a['verdict']; n=int(a['n']); row[k]+=n; totals[k]+=n
            if k=='correct': row['solved']+=int(a['people'])
    daily={}
    for a in days:
        row=daily.setdefault(str(a['day']),{'day':str(a['day']),'attempts':0,'correct':0})
        row['attempts']+=int(a['n'])
        if a['verdict']=='correct': row['correct']+=int(a['n'])
    values=[[] for _ in WEIGHTS]
    for r in reviews:
        try: v=json.loads(r['criteria_json'] or 'null')
        except (ValueError,TypeError): continue
        if isinstance(v,list) and len(v)==6:
            for i,x in enumerate(v):
                if type(x) is int and 0<=x<=100: values[i].append(x)
    return {'scope':'group' if teacher else 'personal','totals':totals,'topics':list(topics.values()),'days':list(daily.values()),'review_count':len(reviews),'mean_score':round(sum(r['score'] for r in reviews)/len(reviews),1) if reviews else None,'criteria':[round(sum(v)/len(v),1) if v else None for v in values]}


def llm_allowed():
    with db() as c:
        c.execute('SELECT llm_allowed FROM platform_settings WHERE id=1')
        row=c.fetchone()
    return bool(row and row['llm_allowed']) and (teacher_ai.local_configured() or (WEB_DEMO and cloud_ai.configured()))

def require_admin(auth):
    u=me(auth)
    if u['role']!='admin': raise HTTPException(403,'Требуется роль администратора')
    return u

def audit(c,actor,action,detail):
    c.execute('INSERT INTO admin_audit(actor_id,action,detail) VALUES(%s,%s,%s)',(actor,action,detail))

@app.get('/api/admin')
def admin_overview(authorization:str|None=Header(default=None)):
    require_admin(authorization)
    with db() as c:
        c.execute('SELECT u.id,u.name,u.email,u.role,COALESCE(s.blocked,0) AS blocked,s.group_id FROM users u LEFT JOIN admin_user_state s ON s.user_id=u.id ORDER BY u.id')
        users=c.fetchall()
        c.execute('SELECT id,name FROM learning_groups ORDER BY name'); groups=c.fetchall()
        c.execute('SELECT COUNT(*) AS n FROM practice_attempts'); attempts=c.fetchone()['n']
        c.execute('SELECT COUNT(*) AS n FROM teacher_reviews'); reviews=c.fetchone()['n']
        c.execute('SELECT llm_allowed FROM platform_settings WHERE id=1'); allowed=bool(c.fetchone()['llm_allowed'])
        c.execute('SELECT id,actor_id,action,detail,created_at FROM admin_audit ORDER BY id DESC LIMIT 50'); logs=c.fetchall()
    import urllib.request
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open('http://127.0.0.1:8080/health',timeout=2) as r: ready=r.status==200
    except OSError: ready=False
    return dict(users=users,groups=groups,attempts=attempts,reviews=reviews,logs=logs,llm_allowed=allowed,llm_configured=teacher_ai.local_configured() or (WEB_DEMO and cloud_ai.configured()),llm_ready=ready if teacher_ai.local_configured() else False,cloud_configured=WEB_DEMO and cloud_ai.configured())

class GroupInput(BaseModel):
    name:str=Field(min_length=1,max_length=100)

@app.post('/api/admin/groups')
def admin_group(data:GroupInput,authorization:str|None=Header(default=None)):
    actor=require_admin(authorization)
    name=data.name.strip()
    if not name: raise HTTPException(422,'Введите название группы')
    try:
        with db() as c:
            c.execute('INSERT INTO learning_groups(name) VALUES(%s)',(name,))
            audit(c,actor['id'],'group_create',name)
    except (mysql.connector.IntegrityError, sqlite3.IntegrityError, psycopg.errors.UniqueViolation): raise HTTPException(409,'Группа уже существует')
    return {'ok':True}

class UserUpdate(BaseModel):
    role:str
    blocked:bool
    group_id:int|None=None

@app.post('/api/admin/users/{uid}')
def admin_update(uid:int,data:UserUpdate,authorization:str|None=Header(default=None)):
    actor=require_admin(authorization)
    if data.role not in ('student','teacher','admin'): raise HTTPException(422,'Недопустимая роль')
    if uid==actor['id']: raise HTTPException(400,'Нельзя изменять собственный аккаунт')
    with db() as c:
        c.execute('SELECT id,role FROM users WHERE id=%s FOR UPDATE',(uid,)); target=c.fetchone()
        if not target: raise HTTPException(404,'Пользователь не найден')
        if target['role']=='admin' or data.role=='admin': raise HTTPException(403,'Назначение администраторов выполняется владельцем базы данных')
        if data.group_id is not None:
            c.execute('SELECT id FROM learning_groups WHERE id=%s',(data.group_id,))
            if not c.fetchone(): raise HTTPException(404,'Группа не найдена')
        gid=data.group_id if data.role in ('student','teacher') else None
        c.execute('UPDATE users SET role=%s WHERE id=%s',(data.role,uid))
        c.execute('INSERT INTO admin_user_state(user_id,blocked,group_id) VALUES(%s,%s,%s) ON DUPLICATE KEY UPDATE blocked=%s,group_id=%s',(uid,data.blocked,gid,data.blocked,gid))
        if data.blocked or target['role']!=data.role: c.execute('DELETE FROM sessions WHERE user_id=%s',(uid,))
        audit(c,actor['id'],'user_update',f'id={uid}; role={data.role}; blocked={data.blocked}; group={gid}')
    return {'ok':True}

class AISetting(BaseModel):
    enabled:bool

@app.post('/api/admin/settings')
def admin_settings(data:AISetting,authorization:str|None=Header(default=None)):
    actor=require_admin(authorization)
    with db() as c:
        c.execute('UPDATE platform_settings SET llm_allowed=%s WHERE id=1',(data.enabled,))
        audit(c,actor['id'],'llm_setting',str(data.enabled))
    return {'ok':True}

class PasswordChange(BaseModel):
    current_password: str = Field(min_length=1,max_length=128)
    new_password: str = Field(min_length=8,max_length=128)

def verify_current(c, uid, password):
    c.execute('SELECT role,salt,password_hash FROM users WHERE id=%s FOR UPDATE',(uid,))
    row=c.fetchone()
    if not row or not secrets.compare_digest(row['password_hash'],password_hash(password,row['salt'])):
        raise HTTPException(403,'Неверный текущий пароль')
    return row

def replace_password(c, uid, password):
    c.execute('SELECT user_id FROM firebase_identities WHERE user_id=%s',(uid,))
    if c.fetchone(): raise HTTPException(403,'Для этого аккаунта используйте восстановление через Firebase')
    salt=secrets.token_hex(16)
    c.execute('UPDATE users SET salt=%s,password_hash=%s WHERE id=%s',(salt,password_hash(password,salt),uid))
    c.execute('DELETE FROM sessions WHERE user_id=%s',(uid,))

@app.post('/api/password/change')
def change_password(data:PasswordChange,authorization:str|None=Header(default=None)):
    u=me(authorization)
    limit_auth('password',str(u['id']),5,60,300)
    with db() as c:
        verify_current(c,u['id'],data.current_password)
        replace_password(c,u['id'],data.new_password)
    return {'ok':True}

@app.post('/api/admin/users/{uid}/password')
def reset_password(uid:int,data:PasswordChange,authorization:str|None=Header(default=None)):
    actor=require_admin(authorization)
    if uid==actor['id']: raise HTTPException(400,'Используйте смену собственного пароля')
    limit_auth('password',str(actor['id']),5,60,300)
    with db() as c:
        if verify_current(c,actor['id'],data.current_password)['role']!='admin':
            raise HTTPException(403,'Требуется роль администратора')
        c.execute('SELECT role FROM users WHERE id=%s FOR UPDATE',(uid,))
        target=c.fetchone()
        if not target: raise HTTPException(404,'Пользователь не найден')
        if target['role']=='admin': raise HTTPException(403,'Сброс администратора выполняет владелец БД')
        replace_password(c,uid,data.new_password)
        audit(c,actor['id'],'password_reset',f'user_id={uid}')
    return {'ok':True}


if WEB_DEMO:
    static = Path(__file__).resolve().parent / "static"
    if static.is_dir():
        app.mount("/", StaticFiles(directory=static, html=True), name="frontend")
