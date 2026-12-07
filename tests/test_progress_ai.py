import ast,json,os,sys,unittest
from pathlib import Path
from unittest.mock import patch,MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import progress_ai as p
from grade_analytics import report
ROW=dict(user_id=1,student_name='private-name',task_id=2,score=85,updated_at='2026-12-01 12:00:00',criteria_json='[50,100,100,100,50,50]')
VALID={k:'test' for k in ('summary','strengths','improvements','plan','teacher_note')}
VALID['task_ids']=[2,2,3,999,True]
ENV=dict(WEB_DEMO='1',LOCAL_AI_DEMO='1',LOCAL_LLM_ENABLED='1')
class ProgressTests(unittest.TestCase):
 def test_private_only(self):
  with patch.dict(os.environ,ENV,clear=True): self.assertTrue(p.enabled())
  with patch.dict(os.environ,dict(ENV,DATABASE_URL='dummy'),clear=True): self.assertFalse(p.enabled())
  with patch.dict(os.environ,dict(ENV,LOCAL_AI_DEMO='0'),clear=True): self.assertFalse(p.enabled())
 def test_context(self):
  data=p.context(report([ROW])); s=json.dumps(data)
  self.assertNotIn('private-name',s);self.assertNotIn('user_id',s);self.assertEqual(data['mean'],85);self.assertEqual(data['days_shown'],1)
  self.assertEqual(len(data['catalog']),31)
 def test_parse(self): self.assertEqual(p.parse(json.dumps(VALID))['task_ids'],[2,3])
 def test_bad_response(self):
  with self.assertRaises(ValueError):p.parse('{}')
  with self.assertRaises(ValueError):p.parse(json.dumps(dict(VALID,plan=12)))
 def test_no_data(self):
  with patch.dict(os.environ,ENV,clear=True),patch('progress_ai.urllib.request.build_opener') as op:
   with self.assertRaises(ValueError):p.request_model(report([]),'ru')
   op.assert_not_called()
 def test_mock_request(self):
  with patch.dict(os.environ,ENV,clear=True),patch('progress_ai.urllib.request.build_opener') as op:
   response=op.return_value.open.return_value.__enter__.return_value
   response.read.return_value=json.dumps({'choices':[{'message':{'content':json.dumps(VALID)}}]}).encode()
   self.assertEqual(p.request_model(report([ROW]),'kk')['task_ids'],[2,3])
   req=op.return_value.open.call_args.args[0];self.assertEqual(req.full_url,'http://127.0.0.1:8080/v1/chat/completions');self.assertIn('Kazakh',json.loads(req.data)['messages'][0]['content'])
 def test_scope(self):
  tree=ast.parse((Path(__file__).resolve().parents[1]/'backend/main.py').read_text(encoding='utf-8'))
  fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='teacher_progress_ai')
  s=ast.unparse(fn);self.assertIn('scoped_grade_rows(',s);self.assertIn('require_teacher(authorization)',s);self.assertIn('llm_allowed()',s)
if __name__=='__main__': unittest.main()
