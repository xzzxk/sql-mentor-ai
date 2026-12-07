import sys, unittest, json
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import firebase_auth as f
import teacher_ai

class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.claims={'sub':'demo','email':'demo@example.invalid','auth_time':100,'exp':900}
        self.account={'localId':'demo','email':'demo@example.invalid','emailVerified':True,'validSince':'100'}
    def test_valid_boundary(self):
        f.validate_account(self.account,self.claims)
    def test_revoked(self):
        with self.assertRaises(ValueError): f.validate_account(dict(self.account,validSince='101'),self.claims)
    def test_disabled(self):
        with self.assertRaises(ValueError): f.validate_account(dict(self.account,disabled=True),self.claims)
    def test_missing_boundary(self):
        del self.account['validSince']
        with self.assertRaises(ValueError): f.validate_account(self.account,self.claims)
    def test_email_change(self):
        with self.assertRaises(ValueError): f.validate_account(dict(self.account,email='other@example.invalid'),self.claims)
    def test_wrong_uid(self):
        with self.assertRaises(ValueError): f.validate_account(dict(self.account,localId='other'),self.claims)
    def test_session_expiry(self):
        self.assertEqual(f.session_expiry(self.claims,100),400)
        self.assertEqual(f.session_expiry(self.claims,800),900)
    def test_lookup(self):
        with patch.object(f,'build_opener') as op:
            op.return_value.open.return_value.__enter__.return_value.read.return_value=json.dumps({'users':[self.account]}).encode()
            f.check_account('fake-token',self.claims,'fake-key')
            req=op.return_value.open.call_args.args[0]
            self.assertEqual(json.loads(req.data),{'idToken':'fake-token'})
            self.assertTrue(req.full_url.startswith('https://identitytoolkit.googleapis.com/'))
    def test_no_redirect(self):
        self.assertIsNone(teacher_ai.NoRedirect().redirect_request(None,None,302,'',{},'https://example.invalid'))
