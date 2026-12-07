import unittest, os, sys, json, threading, time
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import remote_ai as r, chat_ai, teacher_ai, progress_ai, mentor_ai
from grade_analytics import report
from practice import TASKS
ENV={'WEB_DEMO':'1','AI_REMOTE_DEMO':'1','AI_REMOTE_KEY':'a'*64,'DEMO_DB_PATH':'/tmp/sql_mentor_remote_demo.sqlite3'}
PAY={'messages':[{'role':'user','content':'Explain JOIN'}],'max_tokens':100,'stream':False}
def reply(x): return {'choices':[{'message':{'content':x}}]}
class RemoteTests(unittest.TestCase):
 def test_gate(self):
  with patch.dict(os.environ,ENV,clear=True):
   self.assertTrue(r.enabled());self.assertTrue(r.authorized('Bearer '+'a'*64));self.assertFalse(r.authorized('Bearer '+'b'*64))
   for k,v in [('DEMO_DB_PATH','old.sqlite3'),('DATABASE_URL','real'),('FIREBASE_AUTH_ENABLED','1'),('CLOUD_AI_ENABLED','1'),('LOCAL_LLM_ENABLED','1'),('AI_BRIDGE_PILOT','1')]:
    with patch.dict(os.environ,{k:v}):self.assertFalse(r.enabled())
 def test_payload(self):
  self.assertEqual(r.validate(PAY),PAY)
  for p in [dict(PAY,tools=[]),dict(PAY,max_tokens=701),dict(PAY,stream=True),dict(PAY,messages=[{'role':'tool','content':'x'}]),dict(PAY,messages=[{'role':'user','content':'x'*25000}])]:
   with self.assertRaises(ValueError):r.validate(p)
 def test_queue(self):
  q=r.Queue();self.assertFalse(q.online())
  with self.assertRaises(ValueError):q.enqueue(PAY)
  q.poll();jid=q.enqueue(PAY);self.assertTrue(q.busy());self.assertEqual(q.poll()['payload'],PAY);self.assertIsNone(q.poll()['job_id'])
  with self.assertRaises(ValueError):q.enqueue(PAY)
  self.assertFalse(q.finish('x'*32,'bad',False));self.assertTrue(q.finish(jid,'ok',False));self.assertFalse(q.finish(jid,'replay',False));self.assertEqual(q.take(jid),'ok');self.assertFalse(q.busy())
 def test_expiry_failure(self):
  t=[0];q=r.Queue(lambda:t[0]);q.poll();jid=q.enqueue(PAY);q.poll();t[0]=151;self.assertFalse(q.finish(jid,'late',False))
  with self.assertRaises(ValueError):q.take(jid)
  q.poll();jid=q.enqueue(PAY);q.poll();q.finish(jid,'',True)
  with self.assertRaises(ValueError):q.take(jid)
 def test_roundtrip(self):
  q=r.Queue();q.poll();result=[]
  worker=threading.Thread(target=lambda:result.append(q.complete(PAY)),daemon=True);worker.start()
  deadline=time.monotonic()+2
  while not q.busy() and time.monotonic()<deadline:time.sleep(.005)
  j=q.poll();self.assertTrue(q.finish(j['job_id'],'answer',False));worker.join(2);self.assertEqual(result,[reply('answer')])
 def test_chat_transport(self):
  with patch.dict(os.environ,ENV,clear=True),patch.object(r,'complete',return_value=reply('Hint')) as send:
   answer,src=chat_ai.request(5,'ru',[],'JOIN?');self.assertEqual(answer,'Hint');self.assertEqual(src[0]['id'],6);r.validate(send.call_args.args[0])
 def test_teacher_transport(self):
  with patch.dict(os.environ,ENV,clear=True),patch.object(r,'complete',return_value=reply('{"logic":{"score":80,"reason":"test"}}')) as send:
   base={'criteria':[None,None,100,None,None,None],'feedback':'checked'};out=teacher_ai.request_model(TASKS[0],'SELECT 1',base,teacher_ai.summarize([]),'ru');self.assertEqual(out['criteria'][1],80);r.validate(send.call_args.args[0])
 def test_progress_transport(self):
  row=dict(user_id=1,student_name='fictional',task_id=2,score=85,updated_at='2026-12-01 12:00:00',criteria_json='[50,100,100,100,50,50]')
  with patch.dict(os.environ,ENV,clear=True),patch.object(r,'complete',return_value=reply('{"task_ids":[2]}')) as send:
   out=progress_ai.request_model(report([row]),'ru');self.assertEqual(out['task_ids'],[2]);r.validate(send.call_args.args[0]);self.assertNotIn('fictional',json.dumps(send.call_args.args[0]))
 def test_mentor_transport(self):
  with patch.dict(os.environ,ENV,clear=True),patch.object(r,'complete',return_value=reply('{"logic":80,"quality":90,"feedback":"Hint"}')) as send:
   out=mentor_ai.advise(TASKS[0],'SELECT id,name,score FROM students',True);self.assertEqual(out['criteria'][1],80);r.validate(send.call_args.args[0])
if __name__=='__main__': unittest.main()
