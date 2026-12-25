# Data revision 4.0.2: bring the workbook in line with libra.json without rebuilding it
# (a full rebuild would drop sheets added by later releases).
import json
from openpyxl import load_workbook
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
R = D['register']; N = len(R); COV = D['coverage']
NEW = [r for r in R if r['id'] in D['coverage_scope']['added']]
P = '/srv/libra/india/LIBRA_India_2026.xlsx'
wb = load_workbook(P)

ws = wb['Register']
have = {ws.cell(i, 1).value for i in range(2, ws.max_row + 1)}
for r in NEW:
    if r['id'] in have: continue
    g = r['geo']
    ws.append([r['id'], r['name'], r['state'], r['type'], r['funding'], r['status'], None, None, r['website'], None,
               r['checked'], g['lat'], g['lon'], g['geo_src'], bool(g.get('approx')), bool(g.get('state_only')),
               r['source'], r['verification'], None, None, None, None, 'Not available'])

ws = wb['Corrections']
have = {(ws.cell(i, 1).value, ws.cell(i, 3).value) for i in range(2, ws.max_row + 1)}
for c in D['data_corrections']:
    if c[0] in D['coverage_scope']['added'] and (c[0], c[2]) not in have: ws.append(c)

ws = wb['Validation']
last_status = None
for i in range(2, ws.max_row + 1):
    k = ws.cell(i, 1).value
    if k == 'Government institutions listed': ws.cell(i, 2).value = N
    elif k == 'Medical institutes scored (of 25 listed)':
        ws.cell(i, 1).value = 'Medical institutes scored (of %d listed)' % sum(r['type'] == 'Medical institutes' for r in R)
    elif k in COV:
        ws.cell(i, 2).value = COV[k]; last_status = i
missing = [k for k in COV if k not in {ws.cell(i, 1).value for i in range(2, ws.max_row + 1)}]
for k in missing:
    ws.insert_rows(last_status + 1); ws.cell(last_status + 1, 1).value = k; ws.cell(last_status + 1, 2).value = COV[k]; last_status += 1

ws = wb['Findings']
for i in range(2, ws.max_row + 1):
    if ws.cell(i, 5).value == 745:
        ws.cell(i, 5).value = N
        if ws.cell(i, 3).value == 'Share scored': ws.cell(i, 4).value = round(COV['Scored'] / N, 3)

ws = wb['Peer groups']
for i in range(2, ws.max_row + 1):
    if ws.cell(i, 1).value == 'Medical institutes': ws.cell(i, 2).value = sum(r['type'] == 'Medical institutes' for r in R)

ws = wb['States']
for i in range(2, ws.max_row + 1):
    s = ws.cell(i, 1).value
    if s in ('Haryana', 'Jammu and Kashmir'):
        ls = sum(r['state'] == s for r in R); sc = ws.cell(i, 3).value
        ws.cell(i, 2).value = ls; ws.cell(i, 4).value = round(sc / ls, 2)
wb.save(P)
print('saved', N, 'missing statuses added', missing)
