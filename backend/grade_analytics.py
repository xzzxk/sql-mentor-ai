"""Read-only, scoped analytics of official reviews."""
from datetime import date, timedelta
from collections import defaultdict
from teacher_ai import summarize

def filters(student_id=None, task_id=None, start=None, end=None):
    clauses=[]; args=[]
    for value,column in ((student_id,'u.id'),(task_id,'a.task_id')):
        if value is not None:
            clauses.append(column+'=%s'); args.append(value)
    if start and end and start>end: raise ValueError('Invalid date range')
    if start:
        clauses.append('r.updated_at >= %s'); args.append(start.isoformat()+' 00:00:00')
    if end:
        clauses.append('r.updated_at < %s'); args.append((end+timedelta(days=1)).isoformat()+' 00:00:00')
    return ''.join(' AND '+c for c in clauses),tuple(args)

def report(rows):
    by_day=defaultdict(list); by_task=defaultdict(list)
    for r in rows:
        by_day[str(r['updated_at'])[:10]].append(r)
        by_task[r['task_id']].append(r)
    def group(key, groups):
        return [{key:k, **summarize(v)} for k,v in sorted(groups.items())]
    return {**summarize(rows),'days':group('day',by_day),'tasks':group('task_id',by_task),
            'students':len({r['user_id'] for r in rows})}
