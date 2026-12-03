import sys, unittest, sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from auth_security import reserve
from demo_db import Cursor
from unittest.mock import patch
class Limits(unittest.TestCase):
    def setUp(self):
        self.conn=sqlite3.connect(':memory:'); self.conn.row_factory=sqlite3.Row
        self.conn.executescript('CREATE TABLE platform_settings(id INT); INSERT INTO platform_settings VALUES(1); CREATE TABLE auth_rate_limits(scope TEXT,bucket INT,hits INT,expires INT,PRIMARY KEY(scope,bucket));')
        self.c=Cursor(self.conn.cursor())
    def tearDown(self): self.conn.close()
    def test_per_identity(self):
        self.assertTrue(reserve(self.c,'login','a',2,4,300,100))
        self.assertTrue(reserve(self.c,'login','a',2,4,300,101))
        self.assertFalse(reserve(self.c,'login','a',2,4,300,102))
        self.assertTrue(reserve(self.c,'login','b',2,4,300,103))
    def test_global(self):
        for i in range(3): self.assertTrue(reserve(self.c,'login',str(i),2,3,300,100))
        self.assertFalse(reserve(self.c,'login','another',2,3,300,100))
    def test_expiry(self):
        self.assertTrue(reserve(self.c,'login','a',1,1,300,299))
        self.assertFalse(reserve(self.c,'login','a',1,1,300,299))
        self.assertTrue(reserve(self.c,'login','a',1,1,300,300))
    def test_separate_actions(self):
        self.assertTrue(reserve(self.c,'login','a',1,1,300,100))
        self.assertTrue(reserve(self.c,'register','a',1,1,3600,100))
        self.assertNotIn('a', [r[0] for r in self.conn.execute('SELECT scope FROM auth_rate_limits')])
    def test_missing_lock_fails_closed(self):
        self.conn.execute('DELETE FROM platform_settings')
        self.assertFalse(reserve(self.c,'login','a',1,1,300,100))
if __name__=='__main__': unittest.main()
