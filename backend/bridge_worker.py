"""Teacher-operated connectivity pilot, no incoming network listener.
Only sends a fixed synthetic SQL question to localhost; no remote code execution.
"""
import getpass, json, os, time, urllib.request, urllib.parse
from teacher_ai import NoRedirect

PROMPT='Explain INNER JOIN versus LEFT JOIN in two short sentences using fictional tables A and B. Answer in Russian. No personal data.'
OPENER=urllib.request.build_opener(urllib.request.ProxyHandler({}),NoRedirect())

def call(url, body=None, key=None, timeout=15):
    headers={'Content-Type':'application/json'}
    if key: headers['Authorization']='Bearer '+key
    req=urllib.request.Request(url,data=None if body is None else json.dumps(body).encode(),headers=headers)
    with OPENER.open(req,timeout=timeout) as r:
        return json.loads(r.read(1000000))

def base_url(value):
    u=urllib.parse.urlsplit(value)
    if (u.scheme!='https' or not u.hostname or not u.hostname.endswith('.onrender.com') or u.username or u.password or u.port not in (None,443) or u.path not in ('','/') or u.query or u.fragment):
        raise ValueError('Use the HTTPS Render test-service address only.')
    return 'https://'+u.hostname

def main():
    url=base_url(input('HTTPS Render test-service URL: ').strip())
    key=getpass.getpass('Pilot key: ')
    if len(key)<32: raise SystemExit('Key too short')
    local_key=os.getenv('LOCAL_LLM_API_KEY') or getpass.getpass('Local llama API key (Enter if none): ')
    print('Pilot running. Ctrl+C to stop. Only fixed fictional SQL test is supported.')
    while True:
        try:
            # Advertise availability only when the local model is healthy.
            health=call('http://127.0.0.1:8080/health',key=local_key,timeout=5)
            if health.get('status')!='ok': raise ValueError('Local model not ready')
            response=call(url+'/api/bridge/poll',{},key)
            jid=response.get('job_id')
            if isinstance(jid,str) and len(jid)==32 and all(c in '0123456789abcdef' for c in jid):
                try:
                    result=call('http://127.0.0.1:8080/v1/chat/completions',{'messages':[{'role':'user','content':PROMPT}],'temperature':0.1,'max_tokens':120,'stream':False},local_key,timeout=110)
                    answer=result['choices'][0]['message']['content']
                    if not isinstance(answer,str) or not answer.strip(): raise ValueError('Empty answer')
                    payload={'job_id':jid,'answer':answer[:1600],'failed':False}
                except (OSError,ValueError,TypeError,KeyError,IndexError):
                    payload={'job_id':jid,'answer':'','failed':True}
                call(url+'/api/bridge/finish',payload,key)
                print('Synthetic test completed.' if not payload['failed'] else 'Synthetic test failed.')
        except (OSError,ValueError,TypeError,KeyError):
            print('Pilot connection unavailable; retrying in 5 seconds.')
        time.sleep(5)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: print('\nPilot stopped.')
