import sys,unittest
from pathlib import Path
from datetime import date
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import grade_analytics as g

class GradeAnalyticsTests(unittest.TestCase):
    def test_empty(self):
        r=g.report([]); self.assertEqual(r['count'],0); self.assertIsNone(r['mean']); self.assertEqual(r['criteria'],[None]*6)
    def test_grouping(self):
        rows=[dict(user_id=1,task_id=2,score=80,updated_at='2026-12-01 01:00:00',criteria_json='[80,80,80,80,80,80]'),dict(user_id=1,task_id=3,score=100,updated_at='2026-12-02 01:00:00',criteria_json=None),dict(user_id=2,task_id=2,score=60,updated_at='2026-12-01 02:00:00',criteria_json='[60,60,60,60,60,60]')]
        r=g.report(rows); self.assertEqual(r['mean'],80); self.assertEqual(r['students'],2); self.assertEqual(r['days'][0]['mean'],70); self.assertEqual(r['tasks'][0]['count'],2); self.assertEqual(r['counts'],[2]*6)
    def test_dates(self):
        sql,args=g.filters(2,3,date(2026,12,1),date(2026,12,2)); self.assertEqual(args,(2,3,'2026-12-01 00:00:00','2026-12-03 00:00:00')); self.assertIn('r.updated_at < %s',sql)
    def test_invalid_dates(self):
        with self.assertRaises(ValueError):g.filters(start=date(2026,12,2),end=date(2026,12,1))
