"""Advisory progress analysis for the isolated fictional-data demo only."""
import json
import os
import urllib.request
from teacher_ai import LOCK, LANG, local_configured


def enabled():
    return (local_configured() and os.getenv('WEB_DEMO') == '1'
            and os.getenv('LOCAL_AI_DEMO') == '1' and not os.getenv('DATABASE_URL'))


def context(report):
    from practice import TASKS
    # No individual records, names, student IDs, code, comments or emails.
    def summary(row):
        return {k: row[k] for k in ('count', 'mean', 'criteria', 'counts')}
    names = {t[0]: t[1] for t in TASKS}
    tasks = [dict(summary(t), task_id=t['task_id'], topic=names[t['task_id']])
             for t in report['tasks'] if t['task_id'] in names]
    return dict(summary(report), students=report['students'],
                days=[dict(summary(d), day=d['day']) for d in report['days'][-14:]],
                days_shown=min(14,len(report['days'])), days_total=len(report['days']),
                tasks=tasks, catalog=[{'task_id':i,'topic':n} for i,n in names.items()],
                criterion_order=['understanding','logic','correctness','code quality','revision','justification'])


def parse(text):
    from practice import TASKS
    obj=json.loads(text)
    if not isinstance(obj,dict): raise ValueError('Invalid object')
    result={}
    for key in ('summary','strengths','improvements','plan','teacher_note'):
        v=obj.get(key)
        if not isinstance(v,str) or not v.strip(): raise ValueError('Invalid field')
        result[key]=v.strip()[:650]
    ids=obj.get('task_ids')
    if not isinstance(ids,list): raise ValueError('Invalid tasks')
    valid={t[0] for t in TASKS}
    result['task_ids']=list(dict.fromkeys(i for i in ids if type(i) is int and i in valid))[:5]
    return result


def request_model(report, language):
    if not enabled() or not report['count']: raise ValueError('Unavailable')
    prompt=('You are a SQL learning advisor. Answer in '+LANG.get(language,'Russian')+'. '
            'Use only the supplied aggregate statistics, not inferred personal traits. '
            'Do not assign grades, rank students, infer cheating, or claim mastery. '
            'Missing criterion means no evidence, not zero. A single day cannot establish a trend. '
            'Small samples require explicit uncertainty. Distinguish observed low scores from missing evidence. '
            'Dates are review update dates, not a full history. The days list is limited to the latest 14 dates. '
            'Recommend SQL practice from the supplied catalog only. No names or personal details. '
            'Return concise JSON with string fields summary, strengths, improvements, plan, teacher_note '
            'and task_ids (array of up to 5 integer catalog IDs). Each text field at most 2 short sentences.')
    payload={'messages':[{'role':'system','content':prompt},{'role':'user','content':json.dumps(context(report),ensure_ascii=False)}],
             'temperature':0.1,'max_tokens':850,'stream':False,'response_format':{'type':'json_object'}}
    headers={'Content-Type':'application/json'}
    if os.getenv('LOCAL_LLM_API_KEY'): headers['Authorization']='Bearer '+os.environ['LOCAL_LLM_API_KEY']
    req=urllib.request.Request('http://127.0.0.1:8080/v1/chat/completions',data=json.dumps(payload).encode(),headers=headers,method='POST')
    if not LOCK.acquire(blocking=False): raise ValueError('Local AI busy')
    try:
        opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req,timeout=240) as response:
            raw=json.loads(response.read(1000000))
        return parse(raw['choices'][0]['message']['content'])
    finally:
        LOCK.release()
