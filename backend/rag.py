"""Deterministic task/topic retrieval from approved course theory, no vector service."""
from course_knowledge import LESSONS


def retrieve(task_ids, language='ru', limit=3):
    from practice import META
    lang=language if language in ('ru','kk','en') else 'ru'
    topics=list(dict.fromkeys(META[i][0] for i in task_ids if type(i) is int and i in META))[:limit]
    return [dict(id=i, **LESSONS[i-1][lang]) for i in topics]


def schema(task_id):
    if task_id < 19:
        return 'students(id,name,score,group_id); groups(id,title). students.group_id references groups.id. SQLite; read-only exercises.'
    import os
    mode = ('SQLite web simulation; tasks 26–28 are MySQL syntax checks only, not execution.'
            if os.getenv('WEB_DEMO') == '1' else 'Isolated MySQL learning lab.')
    return 'lab_students(id,name,score); scratch(id). Fresh isolated lab. '+mode


def task_context(task_id, language='ru'):
    return {'schema':schema(task_id),'course_sources':retrieve([task_id],language)}


def citations(sources):
    return [{'id':x['id'],'title':x['title']} for x in sources]


def chat_context(task_id, language, question, history):
    """Prefer explicit SQL concepts in the question; use recent user context for follow-ups."""
    import re
    patterns = [(6,r'\bJOIN\b|соединени[еяй]|біріктіру'),(7,r'подзапрос|subquer|ішкі сұраныс'),(8,r'\bVIEW\b|представлени'),(9,r'\bPROCEDURE\b|\bFUNCTION\b|процедур'),(10,r'\bTRIGGER\b|триггер'),(11,r'\b(?:COMMIT|ROLLBACK|TRANSACTION)\b|транзакци'),(12,r'\bINDEX\b|индекс'),(5,r'\b(?:COUNT|SUM|AVG|MIN|MAX)\s*\(|\bGROUP BY\b|агрегат'),(2,r'\b(?:CREATE TABLE|ALTER TABLE|DROP TABLE|DDL)\b'),(3,r'\b(?:INSERT|UPDATE|DELETE|DML)\b'),(4,r'\b(?:SELECT|WHERE|ORDER BY|DISTINCT)\b')]
    def match(text):
        return next((i for i,pattern in patterns if re.search(pattern,text,re.I)),None)
    topic=match(question)
    if topic is None:
        for m in reversed(history[-4:]):
            if m.get('role')=='user':
                topic=match(m.get('content',''))
                if topic is not None: break
    context=task_context(task_id,language)
    if topic is not None:
        lang=language if language in ('ru','kk','en') else 'ru'
        context['course_sources']=[dict(id=topic,**LESSONS[topic-1][lang])]
    return context
