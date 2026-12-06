import json, os, sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import teacher_ai as ai

class TeacherAITest(unittest.TestCase):
    def setUp(self):
        self.base={'source':'local','criteria':[None,None,100,None,None,None],'feedback':'checked'}
        self.history=ai.summarize([{'score':80,'criteria_json':'[70,80,100,60,90,50]'}])
    def test_aggregate(self):
        self.assertEqual(self.history['mean'],80)
        self.assertEqual(self.history['criteria'],[70,80,100,60,90,50])
        self.assertEqual(ai.summarize([])['criteria'],[None]*6)
    def test_only_observed_criteria(self):
        r=ai.parse(json.dumps({'logic':{'score':80,'reason':'join'},'quality':{'score':90,'reason':'clear'},'correctness':0,'understanding':100}),self.base,self.history)
        self.assertEqual(r['criteria'],[None,80,100,90,None,None])
        self.assertEqual(self.base['criteria'],[None,None,100,None,None,None])
    def test_invalid_score(self):
        r=ai.parse('{"logic":{"score":101,"reason":"x"},"quality":{"score":true,"reason":"x"}}',self.base,self.history)
        self.assertEqual(r['criteria'],self.base['criteria'])
    def test_missing_evidence(self):
        r=ai.parse('{"logic":{"score":80,"reason":""}}',self.base,self.history)
        self.assertIsNone(r['criteria'][1])
    def test_public_disabled(self):
        with patch.dict(os.environ,{'WEB_DEMO':'1','LOCAL_LLM_ENABLED':'1','DATABASE_URL':'fake','LOCAL_AI_DEMO':'1'},clear=True): self.assertFalse(ai.local_configured())
        with patch.dict(os.environ,{'WEB_DEMO':'1','LOCAL_LLM_ENABLED':'1','LOCAL_AI_DEMO':'1'},clear=True): self.assertTrue(ai.local_configured())
    def test_mock_response(self):
        with patch.object(ai,'local_configured',return_value=True),patch.object(ai.urllib.request,'build_opener') as op:
            msg=json.dumps({'logic':{'score':60,'reason':'check filter'},'history_note':'practice filters'})
            op.return_value.open.return_value.__enter__.return_value.read.return_value=json.dumps({'choices':[{'message':{'content':msg}}]}).encode()
            r=ai.request_model((2,'title','task'),'SELECT 1',self.base,self.history,'en')
            self.assertEqual(r['criteria'][1],60)
            self.assertEqual(r['history_note'],'practice filters')
            calls=op.return_value.open.call_args_list
            self.assertEqual(len(calls),2)
            first=json.loads(calls[0].args[0].data)
            second=json.loads(calls[1].args[0].data)
            self.assertNotIn('prior_aggregate',json.loads(first['messages'][1]['content']))
            self.assertEqual(json.loads(second['messages'][1]['content']),self.history)
    def test_syntax_only(self):
        base=dict(self.base,criteria=[None]*6)
        r=ai.parse('{"correctness":100}',base,self.history)
        self.assertIsNone(r['criteria'][2])
if __name__=='__main__': unittest.main()
