"""Remove citation lines from the Markdown reports until authorship is settled. Run after feedback_docs.py."""
import re
for p in ['/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md','/srv/libra/india/LIBRA_India_method_and_coverage.md']:
    t=open(p,encoding='utf-8').read()
    t=re.sub(r'^\| How to cite \|.*\n','',t,flags=re.M)
    t=re.sub(r'^\*\*How to cite\.\*\*.*\n\n?','',t,flags=re.M)
    open(p,'w',encoding='utf-8').write(t); print(p, 'cite' in t.lower())
import openpyxl
X='/srv/libra/india/LIBRA_India_2026.xlsx'
wb=openpyxl.load_workbook(X); ws=wb['About']
for r in range(ws.max_row,0,-1):
    if str(ws.cell(r,1).value).strip()=='How to cite': ws.delete_rows(r)
wb.save(X); print('xlsx About cleaned')
