import os, sys, sqlite3, unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import cloud_ai
class Cursor:
    def __init__(self):
        self.c=sqlite3.connect(':memory:'); self.c.row_factory=sqlite3.Row
        self.c.executescript('CREATE TABLE cloud_ai_usage(user_id INT,usage_day TEXT); CREATE TABLE platform_settings(id INT,llm_allowed INT); INSERT INTO platform_settings VALUES(1,1);')
    def execute(self,s,p=()): self.r=self.c.execute(s.replace('%s','?').replace(' FOR UPDATE',''),p)
    def fetchone(self): return self.r.fetchone()
class CloudTests(unittest.TestCase):
    def test_disabled_by_default(self):
        with patch.dict(os.environ,{'CLOUD_AI_ENABLED':'1','CF_ACCOUNT_ID':'a'*32,'CF_API_TOKEN':'dummy'},clear=True): self.assertFalse(cloud_ai.configured())
    def test_quota(self):
        with patch.dict(os.environ,{'CLOUD_AI_USER_DAILY_LIMIT':'2','CLOUD_AI_GLOBAL_DAILY_LIMIT':'3'},clear=True):
            c=Cursor(); self.assertTrue(cloud_ai.reserve(c,1)); self.assertTrue(cloud_ai.reserve(c,1)); self.assertFalse(cloud_ai.reserve(c,1)); self.assertTrue(cloud_ai.reserve(c,2)); self.assertFalse(cloud_ai.reserve(c,3)); c.c.close()
    def test_redaction(self):
        self.assertNotIn('private',cloud_ai.sanitized_sql("SELECT 'private' -- private"))
        with self.assertRaises(ValueError): cloud_ai.sanitized_sql('SELECT password FROM users')
    def test_model_response(self):
        with patch.object(cloud_ai,'configured',return_value=True),patch.dict(os.environ,{'CF_ACCOUNT_ID':'a'*32,'CF_API_TOKEN':'fake'}),patch.object(cloud_ai.urllib.request,'urlopen') as op:
            op.return_value.__enter__.return_value.read.return_value=b'{"success":true,"result":{"response":"Hint"}}'
            self.assertEqual(cloud_ai.analyze((1,None,'Task'),'SELECT 1',100,'en'),'Hint')
if __name__=='__main__': unittest.main()
