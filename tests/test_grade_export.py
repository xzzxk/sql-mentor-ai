import sys,unittest,io,zipfile,ast
from pathlib import Path
from xml.etree import ElementTree as ET
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'backend'))
import grade_export as g

ROW=dict(user_id=1,student_name='=1+1 & <demo> Қазақ',task_id=2,score=85,updated_at='2026-12-01 12:00:00',criteria_json='[50,100,100,100,50,50]')
class GradeExportTests(unittest.TestCase):
    def test_invalid_criteria(self):
        self.assertEqual(g.values(dict(criteria_json='[0,100,-1,101,true,null]')),[0,100,None,None,None,None])
        self.assertEqual(g.values({}),[None]*6)
    def test_xlsx_no_formula_injection(self):
        with zipfile.ZipFile(io.BytesIO(g.xlsx([ROW],'kk'))) as z:
            self.assertIsNone(z.testzip()); ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            detail=ET.fromstring(z.read('xl/worksheets/sheet2.xml'))
            self.assertFalse(detail.findall('.//s:f',ns))
            self.assertEqual(detail.find('.//s:c[@r="B2"]',ns).get('t'),'s')
            self.assertEqual(detail.find('.//s:c[@r="E2"]/s:v',ns).text,'85')
            self.assertIn('xl/charts/chart1.xml',z.namelist())
    def test_empty_xlsx(self):
        with zipfile.ZipFile(io.BytesIO(g.xlsx([],'en'))) as z: self.assertIsNone(z.testzip())
    def test_pdf_languages(self):
        for lang in ('ru','kk','en'):
            self.assertTrue(g.pdf([ROW],lang).startswith(b'%PDF-'))
    def test_empty_pdf(self):
        self.assertTrue(g.pdf([]).startswith(b'%PDF-'))
    def test_scope_shared(self):
        tree=ast.parse((Path(__file__).resolve().parents[1]/'backend/main.py').read_text(encoding="utf-8"))
        funcs={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
        for name in ('teacher_grade_export','teacher_grade_analytics'):
            self.assertTrue(any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=='scoped_grade_rows' for n in ast.walk(funcs[name])))
        src=ast.unparse(funcs['scoped_grade_rows']); self.assertIn('require_teacher(authorization)',src); self.assertIn('TEACHER_SCOPE',src)
if __name__=='__main__': unittest.main()
