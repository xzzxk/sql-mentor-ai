import json, os, sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import rag, progress_ai as p, teacher_ai
# Match the web-lab test environment before practice is imported.
with patch.dict(os.environ,{"WEB_DEMO":"1"}):
    from practice import TASKS, META
    import mentor_ai
from grade_analytics import report

ENV={'WEB_DEMO':'1','LOCAL_AI_DEMO':'1','LOCAL_LLM_ENABLED':'1'}
ROW=dict(user_id=1,student_name='private-name',task_id=2,score=85,updated_at='2026-12-01 12:00:00',criteria_json='[25,100,100,100,null,25]')
class RAGTests(unittest.TestCase):
    def test_all_tasks_and_languages(self):
        self.assertEqual(len(TASKS),31)
        self.assertEqual(len(rag.LESSONS),12)
        for task in TASKS:
            for lang in ('ru','kk','en'):
                sources=rag.retrieve([task[0]],lang)
                self.assertEqual(sources[0]['id'],META[task[0]][0])
                self.assertTrue(sources[0]['body'])
                self.assertNotIn('reference',sources[0])
    def test_bounded_deduplicated(self):
        self.assertEqual([x['id'] for x in rag.retrieve([5,18,2,1,19,999,True,6],'ru')],[6,4,2])
    def test_translations(self):
        for lang in ('kk','en'):
            self.assertNotEqual(rag.retrieve([5],lang)[0]['body'],rag.retrieve([5],'ru')[0]['body'])
    def test_schema(self):
        with patch.dict(os.environ,ENV,clear=True):
            self.assertIn('syntax checks only',rag.schema(26))
            self.assertIn('students(id,name,score,group_id)',rag.schema(2))
        with patch.dict(os.environ,{},clear=True): self.assertIn('MySQL learning lab',rag.schema(26))
    def test_grounded_statistics(self):
        r=p.grounded(report([ROW]),[2,3],'ru',rag.retrieve([2],'ru'))
        self.assertIn('Качество SQL-кода: 100',r['strengths'])
        self.assertNotIn('Качество SQL-кода',r['improvements'])
        self.assertNotIn('Исправление ошибок',r['improvements'])
        self.assertIn('Понимание задания: 25',r['improvements'])
        self.assertIn('Недостаточно дат',r['summary'])
    def test_model_cannot_invent_stats_or_tasks(self):
        with patch.dict(os.environ,ENV,clear=True),patch('progress_ai.urllib.request.build_opener') as op:
            response=op.return_value.open.return_value.__enter__.return_value
            response.read.return_value=json.dumps({'choices':[{'message':{'content':json.dumps({'task_ids':[3,5,999,True,2,2],'improvements':'fake quality problem'})}}]}).encode()
            r=p.request_model(report([ROW]),'en')
            self.assertEqual(r['task_ids'],[3,2]); self.assertNotIn('fake',str(r))
            self.assertIn('Code quality: 100',r['strengths']);self.assertNotIn('Code quality',r['improvements'])
            payload=json.loads(op.return_value.open.call_args.args[0].data)
            self.assertNotIn('private-name',str(payload));self.assertIn('course_sources',payload['messages'][1]['content'])
    def test_empty_model_selection_rejected(self):
        with patch.dict(os.environ,ENV,clear=True),patch('progress_ai.urllib.request.build_opener') as op:
            op.return_value.open.return_value.__enter__.return_value.read.return_value=json.dumps({'choices':[{'message':{'content':'{"task_ids":[999]}'}}]}).encode()
            with self.assertRaises(ValueError):p.request_model(report([ROW]),'ru')
    def test_teacher_sources(self):
        with patch.dict(os.environ,ENV,clear=True),patch('teacher_ai.urllib.request.build_opener') as op:
            response=op.return_value.open.return_value.__enter__.return_value
            response.read.return_value=json.dumps({'choices':[{'message':{'content':'{"feedback":"hint"}'}}]}).encode()
            base={'criteria':[None,None,100,None,None,None],'feedback':'checked'}
            r=teacher_ai.request_model(TASKS[4],'SELECT 1',base,teacher_ai.summarize([]),'en')
            self.assertEqual(r['sources'],[{'id':6,'title':'JOIN'}]);self.assertEqual(r['criteria'][2],100)
    def test_mentor_sources(self):
        with patch.dict(os.environ,ENV,clear=True),patch('mentor_ai.assess',return_value=(100,'checked')),patch('mentor_ai.urllib.request.build_opener') as op:
            response=op.return_value.open.return_value.__enter__.return_value
            response.read.side_effect=[b'{"data":[{"id":"local"}]}',b'{"choices":[{"message":{"content":"{\\"feedback\\":\\"hint\\"}"}}]}']
            r=mentor_ai.advise(TASKS[4],'SELECT 1',True,'en')
            self.assertEqual(r['sources'],[{'id':6,'title':'JOIN'}])
            payload=json.loads(op.return_value.open.call_args.args[0].data)
            self.assertIn('course_sources',payload['messages'][0]['content'])
    def test_chat_explicit_topic(self):
        import chat_ai
        _, sources=chat_ai.payload(1,'ru',[],'Объясни INNER JOIN и LEFT JOIN')
        self.assertEqual(sources[0]['id'],6)
    def test_chat_followup_topic(self):
        import chat_ai
        _, sources=chat_ai.payload(1,'en',[{'role':'user','content':'Explain JOIN'}],'What if no match?')
        self.assertEqual(sources[0]['id'],6)
    def test_chat_new_topic_overrides_history(self):
        import chat_ai
        _, sources=chat_ai.payload(5,'kk',[{'role':'user','content':'JOIN'}],'COMMIT деген не?')
        self.assertEqual(sources[0]['id'],11)
if __name__=='__main__':unittest.main()
