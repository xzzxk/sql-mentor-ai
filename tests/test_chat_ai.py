import sys, unittest, sqlite3, json, os
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import chat_ai
from demo_db import Cursor

class ChatTests(unittest.TestCase):
    def setUp(self):
        self.conn=sqlite3.connect(':memory:'); self.conn.row_factory=sqlite3.Row
        self.c=Cursor(self.conn.cursor()); self.c.execute('CREATE TABLE users(id INT PRIMARY KEY)');self.c.execute('INSERT INTO users VALUES(1),(2)');self.c.execute(chat_ai.SCHEMA)
        self.cid=chat_ai.create(self.c,1,'SQL')
    def tearDown(self): self.conn.close()
    def test_owner(self):
        self.assertIsNone(chat_ai.get_chat(self.c,2,self.cid));self.assertEqual(chat_ai.list_chats(self.c,2),[])
        chat_ai.rename(self.c,2,self.cid,'Other');chat_ai.delete(self.c,2,self.cid)
        self.assertEqual(chat_ai.get_chat(self.c,1,self.cid)['title'],'SQL')
    def test_history(self):
        self.assertTrue(chat_ai.append(self.c,1,self.cid,[],'JOIN?','Hint',[]));self.assertEqual(len(chat_ai.get_chat(self.c,1,self.cid)['messages']),2)
        self.assertFalse(chat_ai.append(self.c,1,self.cid,[],'Stale','No',[]))
    def test_delete(self):
        chat_ai.delete(self.c,1,self.cid);self.assertIsNone(chat_ai.get_chat(self.c,1,self.cid));self.assertFalse(chat_ai.append(self.c,1,self.cid,[],'A','B',[]))
    def test_rename(self):
        chat_ai.rename(self.c,1,self.cid,'New');self.assertEqual(chat_ai.get_chat(self.c,1,self.cid)['title'],'New')
    def test_limit(self):
        for i in range(19):chat_ai.create(self.c,1,str(i))
        with self.assertRaises(ValueError):chat_ai.create(self.c,1,'Extra')
    def test_context(self):
        history=[{'role':'user','content':str(i)} for i in range(10)]
        p,s=chat_ai.payload(5,'ru',history,'Why?');self.assertEqual(len(p['messages']),6);self.assertEqual(p['messages'][1]['content'],'6');self.assertEqual(s[0]['id'],6)
    def test_task_and_auto_title(self):
        cid=chat_ai.create(self.c,1,'Новый чат')
        self.assertTrue(chat_ai.append(self.c,1,cid,[],'Explain JOIN','Hint',[],5))
        row=chat_ai.get_chat(self.c,1,cid)
        self.assertEqual(row['title'],'Explain JOIN')
        self.assertEqual(row['messages'][0]['task_id'],5)
        self.assertTrue(chat_ai.append(self.c,1,cid,row['messages'],'More','Hint',[],5))
        self.assertEqual(chat_ai.get_chat(self.c,1,cid)['title'],'Explain JOIN')
    def test_public_disabled(self):
        with patch.dict(os.environ,{'WEB_DEMO':'1','LOCAL_AI_DEMO':'1','LOCAL_LLM_ENABLED':'1','DATABASE_URL':'test'},clear=True): self.assertFalse(chat_ai.enabled())
