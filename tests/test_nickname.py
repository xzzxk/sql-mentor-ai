import os, sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import nickname, demo_db
class NicknameTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.old=os.environ.get('DEMO_DB_PATH'); os.environ['DEMO_DB_PATH']=str(Path(self.tmp.name)/'test.db')
        with demo_db.connect() as c:
            c.execute('CREATE TABLE users (id INT PRIMARY KEY, name TEXT NOT NULL)'); c.execute(nickname.SCHEMA)
            c.execute('INSERT INTO users VALUES(%s,%s)',(1,'Student')); c.execute('INSERT INTO users VALUES(%s,%s)',(2,'Other'))
    def tearDown(self):
        if self.old is None: os.environ.pop('DEMO_DB_PATH',None)
        else: os.environ['DEMO_DB_PATH']=self.old
        self.tmp.cleanup()
    def change(self,uid,name,now):
        with demo_db.connect() as c:return nickname.change(c,uid,name,now)
    def test_cooldown(self):
        self.assertEqual(self.change(1,'SQL_Master',100),('ok',100+nickname.COOLDOWN))
        self.assertEqual(self.change(1,'NewName',100+nickname.COOLDOWN-1),('limited',100+nickname.COOLDOWN))
        self.assertEqual(self.change(1,'NewName',100+nickname.COOLDOWN)[0],'ok')
    def test_other_user(self):
        self.change(1,'SQL_Master',100); self.assertEqual(self.change(2,'Білімгер',101)[0],'ok')
    def test_invalid_and_unchanged(self):
        for n in ('ab','a'*31,'<script>','   ','___'):
            self.assertEqual(self.change(1,n,100)[0],'invalid')
        self.assertEqual(self.change(1,'Student',100),('unchanged',None))
        self.assertEqual(self.change(1,'SQL_Master',101)[0],'ok')
    def test_saved_name(self):
        self.change(1,'SQL_Master',100)
        with demo_db.connect() as c:
            c.execute('SELECT name FROM users WHERE id=%s',(1,));self.assertEqual(c.fetchone()['name'],'SQL_Master')
            self.assertEqual(nickname.next_change(c,1),100+nickname.COOLDOWN)
if __name__=='__main__':unittest.main()
