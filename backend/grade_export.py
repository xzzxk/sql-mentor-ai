"""Teacher report renderers. Inputs must already be authorized and filtered."""
import io
import json
import os
from pathlib import Path
from xml.sax.saxutils import escape
from grade_analytics import report

LABELS = {
 'ru': ['Отчёт об успеваемости','Студент','Задание','Дата обновления','Итог','Понимание','Логика SQL','Правильность','Качество кода','Исправление ошибок','Обоснование','Сводка','Оценено работ','Средний балл','Студентов с оценками','Динамика оценок','Результаты','Нет оценок','Период','Все','Средние баллы по критериям','Рекомендация: повторить критерий','Рекомендация рассчитана по статистике, не является оценкой ИИ.','Последние сохранённые оценки; повторная оценка заменяет предыдущую.','Количество','ID студента'],
 'kk': ['Үлгерім есебі','Студент','Тапсырма','Жаңарту күні','Қорытынды','Түсіну','SQL логикасы','Дұрыстығы','Код сапасы','Қателерді түзету','Негіздеме','Жиынтық','Бағаланған жұмыстар','Орташа балл','Бағасы бар студенттер','Бағалар динамикасы','Нәтижелер','Бағалар жоқ','Кезең','Барлығы','Критерийлер бойынша орташа балдар','Ұсыныс: критерийді қайталау','Ұсыныс статистикаға негізделген, ЖИ бағасы емес.','Соңғы сақталған бағалар; қайта бағалау алдыңғысын ауыстырады.','Саны','Студент ID'],
 'en': ['Performance report','Student','Task','Updated date','Total','Understanding','SQL logic','Correctness','Code quality','Error correction','Explanation','Summary','Reviewed work','Mean grade','Students with grades','Grade trends','Results','No grades','Period','All','Mean scores by criterion','Recommendation: review criterion','Statistical recommendation, not an AI grade.','Latest saved grades; regrading replaces the previous grade.','Count','Student ID']
}

def labels(lang):
    return LABELS.get(lang, LABELS['ru'])

def values(row):
    try: v=json.loads(row.get('criteria_json') or 'null')
    except (TypeError,ValueError): v=None
    return [x if type(x) is int and 0<=x<=100 else None for x in v] if isinstance(v,list) and len(v)==6 else [None]*6

def lines(rows):
    return [[str(r['user_id']),str(r.get('student_name') or ''),r['task_id'],str(r['updated_at'])[:19],r['score'],*values(r)] for r in rows]

def weak_criterion(summary):
    available=[(v,i) for i,v in enumerate(summary['criteria']) if v is not None]
    return min(available)[1] if available and min(available)[0]<100 else None

def metadata(l,student_id,task_id,start,end):
    return f'{l[25]}: {student_id if student_id is not None else l[19]} | {l[2]}: {task_id if task_id is not None else l[19]} | {l[18]}: {start or "—"} / {end or "—"}'

def xlsx(rows,lang='ru',student_id=None,task_id=None,start=None,end=None):
    import xlsxwriter
    l=labels(lang); s=report(rows); out=io.BytesIO()
    with xlsxwriter.Workbook(out, {'in_memory':True,'strings_to_formulas':False,'strings_to_urls':False}) as w:
        header=w.add_format({'bold':True,'font_color':'#FFFFFF','bg_color':'#23365D','text_wrap':True,'valign':'vcenter'})
        number=w.add_format({'num_format':'0.0'}); integer=w.add_format({'num_format':'0'})
        summary=w.add_worksheet(l[11]); detail=w.add_worksheet(l[16]); trend=w.add_worksheet(l[15])
        summary.set_column(0,0,44); summary.set_column(1,1,22); summary.set_column(2,2,16)
        summary.merge_range('A1:C1',l[0],header); summary.merge_range('A2:C2',metadata(l,student_id,task_id,start,end))
        summary.merge_range('A3:C3',l[23]); summary.set_row(0,24)
        for i,(name,value) in enumerate([(l[12],s['count']),(l[13],s['mean']),(l[14],s['students'])],4):
            summary.write_string(i,0,name)
            if value is not None: summary.write_number(i,1,value,number if i==5 else integer)
        summary.write_row(8,0,[l[20],l[13],l[24]],header)
        for i,name in enumerate(l[5:11]):
            summary.write_string(9+i,0,name); summary.write_number(9+i,2,s['counts'][i],integer)
            if s['criteria'][i] is not None: summary.write_number(9+i,1,s['criteria'][i],number)
        weak=weak_criterion(s)
        if weak is not None: summary.merge_range('A17:C17',f'{l[21]}: {l[5+weak]}'); summary.merge_range('A18:C18',l[22])
        detail.write_row(0,0,[l[25],*l[1:11]],header); detail.set_row(0,34); detail.freeze_panes(1,0)
        detail.set_column(0,0,12); detail.set_column(1,1,30); detail.set_column(2,2,12); detail.set_column(3,3,22); detail.set_column(4,10,16)
        for i,row in enumerate(lines(rows),1):
            for j,v in enumerate(row):
                if isinstance(v,str): detail.write_string(i,j,v)
                elif v is not None: detail.write_number(i,j,v,integer)
        if rows: detail.autofilter(0,0,len(rows),10)
        trend.set_column(0,0,20); trend.set_column(1,2,18); trend.write_row(0,0,[l[3],l[13],l[24]],header)
        for i,d in enumerate(s['days'],1):
            trend.write_string(i,0,d['day']); trend.write_number(i,2,d['count'])
            if d['mean'] is not None: trend.write_number(i,1,d['mean'],number)
        if s['days']:
            chart=w.add_chart({'type':'line'}); chart.add_series({'name':l[13],'categories':[l[15],1,0,len(s['days']),0],'values':[l[15],1,1,len(s['days']),1],'marker':{'type':'circle','size':5}})
            chart.set_y_axis({'min':0,'max':100}); chart.set_legend({'none':True}); chart.set_title({'name':l[15]}); trend.insert_chart('E2',chart)
    return out.getvalue()

def pdf_font():
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    if 'GradeReport' not in pdfmetrics.getRegisteredFontNames():
        candidates=[Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/'arial.ttf']
        for path in candidates:
            if path.is_file():
                pdfmetrics.registerFont(TTFont('GradeReport',str(path))); break
        else: raise RuntimeError('Report font unavailable')
    return 'GradeReport'

def pdf(rows,lang='ru',student_id=None,task_id=None,start=None,end=None):
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4,landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
    from reportlab.graphics.shapes import Drawing,Line,String,Circle,PolyLine
    l=labels(lang); s=report(rows); out=io.BytesIO(); font=pdf_font()
    doc=SimpleDocTemplate(out,pagesize=landscape(A4),leftMargin=30,rightMargin=30,topMargin=30,bottomMargin=30,title=l[0])
    def p(text,size=10,color='#25344A'):
        return Paragraph(escape(str(text)).replace('\n',' '),ParagraphStyle('report',fontName=font,fontSize=size,leading=size*1.35,textColor=colors.HexColor(color),wordWrap='CJK'))
    def table(data,widths):
        t=Table(data,colWidths=widths,repeatRows=1,hAlign='LEFT'); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#23365D')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F0F4F8')]),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6)])); return t
    def head(vals): return [p(v,8,'#FFFFFF') for v in vals]
    story=[p('SQL Mentor AI',12,'#6051B2'),p(l[0],23),Spacer(1,8),p(metadata(l,student_id,task_id,start,end)),p(l[23],9),Spacer(1,12),table([head([l[12],l[13],l[14]]),[p(s['count'],18),p(s['mean'] if s['mean'] is not None else '—',18),p(s['students'],18)]],[220,220,220]),Spacer(1,12),p(l[20],14),Spacer(1,6),table([head([l[20],l[13],l[24]])]+[[p(n,9),p(s['criteria'][i] if s['criteria'][i] is not None else '—',9),p(s['counts'][i],9)] for i,n in enumerate(l[5:11])],[360,150,150])]
    weak=weak_criterion(s)
    if weak is not None: story.extend([Spacer(1,8),p(f'{l[21]}: {l[5+weak]}',10),p(l[22],8)])
    if s['days']:
        story.extend([PageBreak(),p(l[15],17),Spacer(1,10)])
        # Split long series into consecutive 30-day-point panels, with full dates.
        for j in range(0,len(s['days']),30):
            days=s['days'][j:j+30]; d=Drawing(740,210); points=[]
            for v in [0,25,50,75,100]:
                y=30+v*1.5; d.add(Line(42,y,720,y,strokeColor=colors.HexColor('#D8DFE9'))); d.add(String(10,y-3,str(v),fontName=font,fontSize=8))
            for i,day in enumerate(days):
                x=48+i*660/max(1,len(days)-1); y=30+(day['mean'] or 0)*1.5; points.extend([x,y]); d.add(Circle(x,y,3,fillColor=colors.HexColor('#6051B2'),strokeColor=None))
                if i in (0,len(days)-1) or i%5==0: d.add(String(x,13,day['day'],fontName=font,fontSize=7,textAnchor='middle'))
            if len(points)>2: d.add(PolyLine(points,strokeColor=colors.HexColor('#6051B2'),strokeWidth=1.5))
            story.extend([d,Spacer(1,10)])
    story.extend([PageBreak(),p(l[16],17),Spacer(1,10)])
    if not rows: story.append(p(l[17]))
    else:
        data=[head([l[25],*l[1:11]])]+[[p(v if v is not None else '—',8) for v in row] for row in lines(rows)]
        story.append(table(data,[44,126,52,90,44,65,65,65,65,70,65]))
    def page(c,d):
        c.setFont(font,8); c.setFillColor(colors.HexColor('#53657A')); c.drawString(30,17,'SQL Mentor AI'); c.drawRightString(landscape(A4)[0]-30,17,str(d.page))
    doc.build(story,onFirstPage=page,onLaterPages=page); return out.getvalue()
