import os, sys, unittest
from pathlib import Path
os.environ['WEB_DEMO']='1'
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
from practice import TASKS, check
from web_lab import run, SYNTAX_ONLY

class WebLabTests(unittest.TestCase):
    def test_all_reference_solutions(self):
        self.assertEqual(len(TASKS),31)
        for task in TASKS:
            with self.subTest(task=task[0]): self.assertTrue(check(task,task[3]))
    def test_no_external_commands(self):
        for sql in ('DROP TABLE users','ATTACH DATABASE \'demo.db\' AS x','CREATE TABLE courses (id INT PRIMARY KEY, title VARCHAR(100)); DROP TABLE users'):
            with self.subTest(sql=sql), self.assertRaises(ValueError): run(19,sql)
    def test_transaction_whitespace(self):
        self.assertTrue(run(29,'START\n TRANSACTION; UPDATE lab_students SET score=100 WHERE id=1; ROLLBACK')[2])
    def test_fresh_database(self):
        for _ in range(2): self.assertTrue(run(22,"INSERT INTO lab_students VALUES (4,'Alex',90)")[2])
    def test_syntax_marked(self):
        for task in TASKS:
            if task[0] in SYNTAX_ONLY: self.assertIn('не выполнялся',run(task[0],task[3])[1][0][1])
if __name__=='__main__': unittest.main()
