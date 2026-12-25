"""Replace the old descriptor in reports, README builder and workbook (wording only; no data changed). Run after cite_off.py."""
import openpyxl
OLD='Indian Government Library Service Ranking'
NEW='Service Quality Ranking of Government Libraries in India'
reps=[('# LIBRA India: '+OLD,'# LIBRA India: '+NEW),
 ('LIBRA India is the '+OLD+': a service-quality measurement, based on public evidence of library services,','LIBRA India is an independent service-quality measurement and ranking, based on public evidence of library services,'),
 ('*'+OLD+': a service-quality measurement','*'+NEW+': an independent service-quality measurement'),
 (OLD,NEW)]
for p in ['LIBRA_India_Findings_and_Data_Report.md','LIBRA_India_method_and_coverage.md','build_downloads.py']:
    t=open(p,encoding='utf-8').read()
    for a,b in reps: t=t.replace(a,b)
    open(p,'w',encoding='utf-8').write(t); print(p, OLD in t)
X='LIBRA_India_2026.xlsx'; wb=openpyxl.load_workbook(X)
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value,str) and OLD in c.value: c.value=c.value.replace(OLD,NEW); print('xlsx',ws.title,c.coordinate)
wb.save(X)
