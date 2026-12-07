"""Opt-in, single-process connectivity pilot. Only a fixed synthetic SQL task.
No user questions, grades, chat history or student code enter the queue.
"""
import hmac, os, secrets, threading, time

class Pilot:
    def __init__(self, clock=time.monotonic):
        self.clock=clock
        self.lock=threading.Lock()
        self.last_seen=None
        self.job=None

    def _prune(self):
        if self.job and self.clock()>=self.job['expires']:
            self.job=None

    def status(self, owner):
        with self.lock:
            self._prune()
            online=self.last_seen is not None and self.clock()-self.last_seen<35
            job=self.job if self.job and self.job['owner']==owner else None
            return {'online':online,'state':job['state'] if job else 'idle',
                    'answer':job.get('answer') if job else None}

    def start(self, owner):
        with self.lock:
            self._prune()
            if self.last_seen is None or self.clock()-self.last_seen>=35:
                raise ValueError('Worker offline')
            if self.job and self.job['state'] in ('queued','running'):
                raise ValueError('Pilot busy')
            self.job={'id':secrets.token_hex(16),'owner':owner,'state':'queued','expires':self.clock()+180}

    def poll(self):
        with self.lock:
            self._prune();self.last_seen=self.clock()
            if self.job and self.job['state']=='queued':
                self.job['state']='running'
                return {'job_id':self.job['id']}
            return {'job_id':None}

    def finish(self, job_id, answer, failed=False):
        with self.lock:
            self._prune();self.last_seen=self.clock()
            if not self.job or self.job['id']!=job_id or self.job['state']!='running':
                return False
            self.job['state']='failed' if failed else 'done'
            self.job['answer']=None if failed else answer[:1600]
            return True


def enabled():
    key=os.getenv('AI_BRIDGE_KEY','')
    return os.getenv('AI_BRIDGE_PILOT')=='1' and len(key)>=32 and key.isascii() and not any(c.isspace() for c in key)


def authorized(header):
    return enabled() and isinstance(header,str) and header.isascii() and hmac.compare_digest(header,'Bearer '+os.environ['AI_BRIDGE_KEY'])

PILOT=Pilot()
