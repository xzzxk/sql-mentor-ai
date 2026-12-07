"""Verify Firebase ID tokens using the official Google signing certificates."""
import json, os, re, time, threading
from urllib.request import urlopen, Request, build_opener, ProxyHandler, HTTPRedirectHandler
from urllib.parse import urlencode
from cryptography import x509
import jwt

CERT_URL = 'https://www.googleapis.com/robot/v1/metadata/x509/securetoken@system.gserviceaccount.com'
_lock = threading.Lock()
_certs = {}
_until = 0


def config():
    # Real authentication is an explicit school-admin opt-in, never the default.
    if os.getenv('FIREBASE_AUTH_ENABLED') != '1' or not os.getenv('DATABASE_URL') or os.getenv('WEB_DEMO') != '1':
        return None
    try:
        obj = json.loads(os.environ['FIREBASE_WEB_CONFIG'])
        pid = obj['projectId']
        if not re.fullmatch(r'[a-z][a-z0-9-]{3,62}', pid): return None
        if obj['authDomain'] != pid + '.firebaseapp.com': return None
        if not all(isinstance(obj[k], str) and obj[k] for k in ('apiKey','appId')): return None
        return {k:obj[k] for k in ('apiKey','authDomain','projectId','appId')}
    except (KeyError, ValueError, TypeError):
        return None


def certificates():
    global _certs, _until
    with _lock:
        if time.time() < _until and _certs: return _certs
        with urlopen(CERT_URL, timeout=5) as resp:
            raw=json.loads(resp.read(100000))
            maxage=re.search(r'max-age=(\d+)',resp.headers.get('Cache-Control',''))
            ttl=min(3600,int(maxage.group(1))) if maxage else 60
        _certs={k:x509.load_pem_x509_certificate(v.encode()).public_key() for k,v in raw.items()}
        _until=time.time()+ttl
        return _certs


def verify(token, project_id, keys=None):
    header=jwt.get_unverified_header(token)
    if header.get('alg')!='RS256' or not isinstance(header.get('kid'),str): raise ValueError('invalid header')
    key=(certificates() if keys is None else keys).get(header['kid'])
    if key is None: raise ValueError('unknown key')
    claims=jwt.decode(token,key,algorithms=['RS256'],audience=project_id,issuer='https://securetoken.google.com/'+project_id,options={'require':['exp','iat','aud','iss','sub','auth_time'],'strict_aud':True})
    uid=claims['sub']; auth_time=claims['auth_time']
    if not isinstance(uid,str) or not 1<=len(uid)<=128 or not isinstance(auth_time,int) or auth_time>time.time()+5: raise ValueError('invalid identity')
    if claims.get('email_verified') is not True or not isinstance(claims.get('email'),str): raise ValueError('unverified email')
    if claims.get('firebase',{}).get('sign_in_provider') not in ('password','google.com'): raise ValueError('provider not allowed')
    return claims


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def validate_account(account, claims):
    # Account lookup returns the revocation boundary in epoch seconds.
    if not isinstance(account, dict) or account.get('localId') != claims['sub']:
        raise ValueError('identity mismatch')
    if account.get('disabled', False) is not False or account.get('emailVerified') is not True:
        raise ValueError('account unavailable')
    if account.get('email') != claims['email']:
        raise ValueError('email changed')
    valid_since = account.get('validSince')
    if not isinstance(valid_since, (str, int)) or isinstance(valid_since, bool) or not str(valid_since).isdigit():
        raise ValueError('missing revocation boundary')
    if claims['auth_time'] < int(valid_since):
        raise ValueError('token revoked')


def check_account(token, claims, api_key):
    # Token stays in memory and is sent only to Google's HTTPS endpoint.
    url = 'https://identitytoolkit.googleapis.com/v1/accounts:lookup?' + urlencode({'key': api_key})
    req = Request(url, data=json.dumps({'idToken': token}).encode(),
                  headers={'Content-Type': 'application/json'}, method='POST')
    with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=8) as resp:
        data = json.loads(resp.read(1000000))
    users = data.get('users')
    if not isinstance(users, list) or len(users) != 1:
        raise ValueError('account unavailable')
    validate_account(users[0], claims)


def session_expiry(claims, now=None):
    return min(int(time.time() if now is None else now) + 300, int(claims['exp']))
