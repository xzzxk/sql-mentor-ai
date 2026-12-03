import os,sys,time,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import firebase_auth
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

class FirebaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
        cls.keys={'test':cls.key.public_key()}
    def token(self,**changes):
        now=int(time.time())
        claims=dict(sub='synthetic-user',aud='example-project',iss='https://securetoken.google.com/example-project',iat=now,exp=now+600,auth_time=now,email='demo@example.invalid',email_verified=True,firebase={'sign_in_provider':'password'})
        claims.update(changes)
        return jwt.encode(claims,self.key,algorithm='RS256',headers={'kid':'test'})
    def test_valid(self):
        self.assertEqual(firebase_auth.verify(self.token(),'example-project',self.keys)['sub'],'synthetic-user')
    def test_unverified(self):
        with self.assertRaises(ValueError): firebase_auth.verify(self.token(email_verified=False),'example-project',self.keys)
    def test_wrong_project(self):
        with self.assertRaises(jwt.InvalidTokenError): firebase_auth.verify(self.token(),'other-project',self.keys)
    def test_expired(self):
        with self.assertRaises(jwt.InvalidTokenError): firebase_auth.verify(self.token(exp=int(time.time())-10),'example-project',self.keys)
    def test_wrong_provider(self):
        with self.assertRaises(ValueError): firebase_auth.verify(self.token(firebase={'sign_in_provider':'phone'}),'example-project',self.keys)
    def test_bad_signature(self):
        other=rsa.generate_private_key(public_exponent=65537,key_size=2048)
        with self.assertRaises(jwt.InvalidTokenError): firebase_auth.verify(self.token(),'example-project',{'test':other.public_key()})
    def test_disabled_default(self):
        with patch.dict(os.environ,{},clear=True): self.assertIsNone(firebase_auth.config())
    def test_missing_database(self):
        with patch.dict(os.environ,{'FIREBASE_AUTH_ENABLED':'1','WEB_DEMO':'1'},clear=True): self.assertIsNone(firebase_auth.config())

if __name__=='__main__':unittest.main()
