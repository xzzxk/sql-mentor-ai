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
