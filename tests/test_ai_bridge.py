import os, sys, unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import ai_bridge
from bridge_worker import base_url
class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.now=100
        self.p=ai_bridge.Pilot(lambda:self.now)
    def test_offline(self):
        with self.assertRaises(ValueError): self.p.start(1)
        self.assertFalse(self.p.status(1)['online'])
    def test_fixed_job_no_data(self):
        self.p.poll();self.p.start(7);job=self.p.poll()
        self.assertEqual(set(job),{'job_id'})
        self.assertIsNone(self.p.poll()['job_id'])
        self.assertTrue(self.p.finish(job['job_id'],'synthetic reply'))
        self.assertEqual(self.p.status(7)['answer'],'synthetic reply')
        self.assertIsNone(self.p.status(8)['answer'])
    def test_busy_and_expired(self):
        self.p.poll();self.p.start(1);job=self.p.poll()
        with self.assertRaises(ValueError):self.p.start(2)
        self.now+=181
        self.assertFalse(self.p.finish(job['job_id'],'late'))
    def test_wrong_id_and_replay(self):
        self.p.poll();self.p.start(1);job=self.p.poll()
        self.assertFalse(self.p.finish('x'*32,'wrong'))
        self.assertTrue(self.p.finish(job['job_id'],'ok'))
        self.assertFalse(self.p.finish(job['job_id'],'again'))
    def test_auth(self):
        with patch.dict(os.environ,{'AI_BRIDGE_PILOT':'0','AI_BRIDGE_KEY':'x'*32}):self.assertFalse(ai_bridge.authorized('Bearer '+'x'*32))
        with patch.dict(os.environ,{'AI_BRIDGE_PILOT':'1','AI_BRIDGE_KEY':'x'*32}):
            self.assertTrue(ai_bridge.authorized('Bearer '+'x'*32));self.assertFalse(ai_bridge.authorized('Bearer '+'y'*32))
    def test_url(self):
        self.assertEqual(base_url('https://example.onrender.com/'),'https://example.onrender.com')
        for u in ('http://example.onrender.com','https://example.onrender.com.evil.test','https://example.onrender.com@evil.test','https://example.onrender.com/other'):
            with self.assertRaises(ValueError):base_url(u)
