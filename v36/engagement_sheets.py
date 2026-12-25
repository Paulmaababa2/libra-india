import openpyxl, csv, copy
from openpyxl.utils import get_column_letter
P='/srv/libra/india/LIBRA_India_2026.xlsx'; DL='/srv/libra/glpir-site/data/downloads/'
wb=openpyxl.load_workbook(P)
ref=wb[[n for n in wb.sheetnames if 'eedback' in n][0]]
hdr=ref.cell(1,1) if ref.cell(1,1).fill.fgColor.rgb not in (None,'00000000') else ref.cell(2,1)
hrow=hdr.row
for name,f,note in [('Social engagement','social_engagement.csv','Every social media link on the pages read (24 Dec 2026). Facebook, Instagram and LinkedIn need login: linked only. YouTube uploads from the public feed (15 = 15 or more).'),
                    ('Engagement index','engagement_index.csv','Engagement and Outreach Index (0-100): E1 20, E2 20, E3 10, E4 5, E5 5, outreach record (D6, D8) 20, F1 10, F2 10. Shown beside the LIBRA score; not weighted in it.'),
                    ('NIRF context','nirf_context.csv','Mean LIBRA score of libraries in NIRF 2025-ranked and unranked institutions; permutation p (2,000 relabellings) where both sides have 5 or more libraries; rho = Spearman of score against best NIRF rank. Context only, not weighted.')]:
    if name in wb.sheetnames: del wb[name]
    ws=wb.create_sheet(name)
    rows=list(csv.reader(open(DL+f,encoding='utf-8')))
    if hrow==2: ws.cell(1,1,note).font=copy.copy(ref.cell(1,1).font)
    for i,r in enumerate(rows):
        for j,v in enumerate(r):
            try: v=float(v) if ('.' in v or v.isdigit()) and v.replace('.','',1).isdigit() else v
            except: pass
            c=ws.cell(hrow+i,1+j,v)
            if i==0: c.font=copy.copy(hdr.font); c.fill=copy.copy(hdr.fill); c.alignment=copy.copy(hdr.alignment); c.border=copy.copy(hdr.border)
    if hrow==1: ws.cell(len(rows)+2,1,note)
    for j in range(len(rows[0])): ws.column_dimensions[get_column_letter(j+1)].width=min(60,max(10,max(len(str(r[j])) for r in rows[:200] if j<len(r))+2))
    ws.freeze_panes=ws.cell(hrow+1,1); ws.auto_filter.ref=f"A{hrow}:{get_column_letter(len(rows[0]))}{hrow+len(rows)-1}"
wb.save(P); print(len(wb.sheetnames), wb.sheetnames[-4:], 'hdr row', hrow)
