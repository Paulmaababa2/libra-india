"""Adds the 'User feedback' sheet to the workbook (run after build_xlsx4.py and xlsx_extra.py, before build_downloads.py)."""
import json,re
from openpyxl import load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
W='/srv/libra/india/LIBRA_India_2026.xlsx'
D=json.load(open('/srv/libra/glpir-site/data/libra.json'));fm=D['feedback_meta']
def clean(s):
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s or '');s=re.sub(r'\]\([^)]*\)',' ',s);s=re.sub(r'\(?javascript:void\(0\)\)?',' ',s)
    s=re.sub(r'https?://\S+',' ',s);s=re.sub(r'[\[\]*#|]+',' ',s);return re.sub(r'\s+',' ',s).strip()[:300]
wb=load_workbook(W)
if 'User feedback' in wb.sheetnames: del wb['User feedback']
ws=wb.create_sheet('User feedback',index=wb.sheetnames.index('Evidence')+1)
ws.append(['Key','Library','Institution','Peer group','State','Feedback channel or user survey (U6, scored in D10)','U6 excerpt','Library user testimonials (library-selected)','Testimonial excerpt','Book or purchase suggestion service','Suggestion excerpt','Published library survey results','External public rating','Layer status'])
for L in D['libraries']:
    f=L['feedback']
    ws.append([L['key'],L['library'],L['name'],L['type'],L['state'],1 if f['channel'] else 0,clean(f['channel_excerpt']),1 if f['testimonials'] else 0,clean(f['testimonials']),1 if f['suggestion'] else 0,clean(f['suggestion']),'None found','Not collected (see Notes)' if not f.get('external') else f"{f['external'].get('rating')} / 5 ({f['external'].get('count')} reviews)",'Context; not weighted'])
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=PatternFill('solid',fgColor='142D40');c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions
for col,w in zip('ABCDEFGHIJKLMN',[9,30,40,22,16,14,50,14,50,14,50,16,20,18]): ws.column_dimensions[col].width=w
n=ws.max_row+2
notes=[f"Notes (reviewed {fm['reviewed']}). {fm['status']}",f"Counts across {fm['n']} scored libraries: channel {fm['counts']['channel']}, testimonials {fm['counts']['testimonials']}, suggestion service {fm['counts']['suggestion']}, published survey results {fm['counts']['survey_results']}, external ratings {fm['counts']['external']}; at least one signal {fm['counts']['any_signal']}.",
 'Rejected testimonials (not library-specific): '+'; '.join(f'{k} {v}' for k,v in fm['rejected']['testimonials'].items()),
 'Rejected survey results (institution-wide): '+'; '.join(f'{k} {v}' for k,v in fm['rejected']['survey_results'].items()),'External ratings: '+fm['external_status']]
for i,t in enumerate(notes): ws.cell(row=n+i,column=1,value=t).font=Font(italic=True,color='53616C')
wb.save(W);print('sheet rows',ws.max_row)
