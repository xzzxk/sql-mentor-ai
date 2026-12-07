"""Opt-in, supervised demo worker. Outbound HTTPS only, no incoming listener."""
import os, getpass, time, re
from bridge_worker import call, base_url
from remote_ai import validate


def main():
    print('Fictional-data demo only. Use a dedicated Render service; never the main site. Do not process real student records.')
    url=base_url(input('Dedicated HTTPS Render demo URL: ').strip())
    if url=='https://sql-mentor-ai-zuwr.onrender.com': raise SystemExit('Use separate demo service.')
    key=getpass.getpass('Remote demo key: ')
    if len(key)<32 or not key.isascii() or any(c.isspace() for c in key): raise SystemExit('Invalid key')
    local_key=os.getenv('LOCAL_LLM_API_KEY') or getpass.getpass('Local llama API key (Enter if none): ')
    print('Worker ready. Ctrl+C stops it. No user content is printed.')
    while True:
        try:
            if call('http://127.0.0.1:8080/health',key=local_key,timeout=5).get('status')!='ok': raise ValueError('Model unavailable')
            job=call(url+'/api/remote-ai/poll',{},key)
            jid=job.get('job_id')
            if isinstance(jid,str) and re.fullmatch('[a-f0-9]{32}',jid):
                try:
                    body=validate(job.get('payload'))
                    raw=call('http://127.0.0.1:8080/v1/chat/completions',body,local_key,timeout=120)
                    answer=raw['choices'][0]['message']['content']
                    if not isinstance(answer,str) or not answer.strip(): raise ValueError('Empty reply')
                    result={'job_id':jid,'answer':answer[:12000],'failed':False}
                except (OSError,ValueError,TypeError,KeyError,IndexError):
                    result={'job_id':jid,'answer':'','failed':True}
                call(url+'/api/remote-ai/finish',result,key)
                print('Demo request completed.' if not result['failed'] else 'Demo request failed.')
        except (OSError,ValueError,TypeError,KeyError): print('Demo unavailable; retrying.')
        time.sleep(2)

if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: print('\nWorker stopped.')
