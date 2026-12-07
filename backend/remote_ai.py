"""Opt-in demonstration transport. Never enabled against a real database.
Only bounded chat-completion payloads, no tools, commands, URLs or file access.
Single process / single worker; requests are transient and never logged here.
"""
import os, time, threading, secrets, hmac, json


def enabled():
    key=os.getenv('AI_REMOTE_KEY','')
    return (os.getenv('AI_REMOTE_DEMO')=='1' and os.getenv('WEB_DEMO')=='1'
            and os.getenv('DEMO_DB_PATH')=='/tmp/sql_mentor_remote_demo.sqlite3'
            and not os.getenv('DATABASE_URL') and os.getenv('FIREBASE_AUTH_ENABLED')!='1'
            and os.getenv('CLOUD_AI_ENABLED')!='1' and os.getenv('LOCAL_LLM_ENABLED')!='1' and os.getenv('AI_BRIDGE_PILOT')!='1'
            and len(key)>=32 and key.isascii() and not any(c.isspace() for c in key))


def authorized(header):
    return enabled() and isinstance(header,str) and header.isascii() and hmac.compare_digest(header,'Bearer '+os.environ['AI_REMOTE_KEY'])


def validate(payload):
    if not isinstance(payload,dict) or set(payload)-{'messages','temperature','max_tokens','stream','response_format'}: raise ValueError('Invalid model payload')
    msgs=payload.get('messages'); n=payload.get('max_tokens'); temp=payload.get('temperature',0.1)
    if not isinstance(msgs,list) or not 1<=len(msgs)<=6 or type(n) is not int or not 1<=n<=700 or type(temp) not in (int,float) or not 0<=temp<=1 or payload.get('stream',False) is not False: raise ValueError('Invalid model payload')
    if any(not isinstance(m,dict) or set(m)!={'role','content'} or m['role'] not in ('system','user','assistant') or not isinstance(m['content'],str) or not m['content'].strip() for m in msgs): raise ValueError('Invalid messages')
    if len(json.dumps(msgs,ensure_ascii=False).encode('utf-8'))>24000: raise ValueError('Context too long')
    if 'response_format' in payload and payload['response_format']!={'type':'json_object'}: raise ValueError('Invalid response format')
    return json.loads(json.dumps(payload,ensure_ascii=False))


class Queue:
    def __init__(self,clock=time.monotonic):
        self.clock=clock; self.cv=threading.Condition(); self.job=None; self.seen=None
    def _prune(self):
        if self.job and self.clock()>=self.job['expires']:
            self.job=None; self.cv.notify_all()
    def online(self):
        with self.cv:
            self._prune()
            return self.seen is not None and self.clock()-self.seen<25
    def busy(self):
        with self.cv:
            self._prune()
            return bool(self.job)
    def enqueue(self,payload,timeout=150):
        payload=validate(payload)
        with self.cv:
            self._prune()
            if self.job: raise ValueError('Qwen busy')
            if self.seen is None or self.clock()-self.seen>=25: raise ValueError('Qwen offline')
            jid=secrets.token_hex(16)
            self.job={'id':jid,'payload':payload,'state':'queued','expires':self.clock()+timeout}
            return jid
    def poll(self):
        with self.cv:
            self._prune(); self.seen=self.clock()
            if self.job and self.job['state']=='queued':
                self.job['state']='running'
                return {'job_id':self.job['id'],'payload':self.job['payload']}
            return {'job_id':None}
    def finish(self,jid,answer,failed):
        with self.cv:
            self._prune(); self.seen=self.clock()
            if not self.job or self.job['id']!=jid or self.job['state']!='running': return False
            if not failed and (not isinstance(answer,str) or not answer.strip() or len(answer)>12000): return False
            self.job['state']='failed' if failed else 'done'; self.job['answer']=None if failed else answer
            self.cv.notify_all(); return True
    def take(self,jid):
        with self.cv:
            self._prune()
            if not self.job or self.job['id']!=jid: raise ValueError('Qwen request expired')
            if self.job['state'] not in ('done','failed'): return None
            answer=self.job['answer']; self.job=None; self.cv.notify_all()
            if answer is None: raise ValueError('Qwen request failed')
            return answer
    def complete(self,payload):
        jid=self.enqueue(payload)
        with self.cv:
            while True:
                answer=self.take(jid)
                if answer is not None: return {'choices':[{'message':{'content':answer}}]}
                self.cv.wait(timeout=min(2,max(0,self.job['expires']-self.clock())))

QUEUE=Queue()

def complete(payload):
    if not enabled(): raise ValueError('Remote demo disabled')
    return QUEUE.complete(payload)
