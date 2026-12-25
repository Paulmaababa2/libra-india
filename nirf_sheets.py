import json, copy
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
X = '/srv/libra/india/LIBRA_India_2026.xlsx'
wb = load_workbook(X)
ref = wb['Libraries']; hf = copy.copy(ref['A1'].font); hfill = copy.copy(ref['A1'].fill)
core = D['core']; mod = D['modules']['Academic']
gain = {i['id']: 0.75 * x['weight'] / len(x['items']) for x in core for i in x['items']}; gain.update({i['id']: 25 / len(mod) for i in mod})
LAB = {i['id']: i['label'] for x in core for i in x['items']}; LAB.update({i['id']: i['label'] for i in mod})
H = D['heads']; N = D['nirf_ind_def']
def sheet(name, rows, widths):
    if name in wb.sheetnames: del wb[name]
    ws = wb.create_sheet(name)
    for r in rows: ws.append(r)
    for c in ws[1]: c.font = hf; c.fill = hfill; c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
    for k, w in enumerate(widths): ws.column_dimensions[chr(65 + k) if k < 26 else 'A' + chr(65 + k - 26)].width = w
rows = [['library_id', 'institution', 'peer_group', 'score', 'rank_in_group'] + [f"{h['id']} {h['name']} (weight {h['weight']}; NIRF counterpart {h['nirf'].split(':')[0]})" for h in H] + ['unmet checks, largest gain first (check, label, marks added)']]
for l in sorted(D['libraries'], key=lambda l: (l['type'], l['rank'])):
    miss = sorted([i for i in gain if not l['marks'].get(i)], key=lambda i: (-gain[i], i))
    rows.append([l['key'], l['name'], l['type'], l['TSC'], l['rank']] + [l['heads'][h['id']] for h in H] + ['; '.join(f'{i} {LAB[i]} +{gain[i]:.2f}' for i in miss)])
sheet('Parameter heads', rows, [11, 44, 22, 8, 8] + [16] * 5 + [120])
rows = [['library_id', 'institution', 'library', 'peer_group', 'state'] + [f"{n['id']} {n['label']} ({n['nirf']})" for n in N] + ['evidence (indicator: page | text)']]
for l in sorted(D['libraries'], key=lambda l: l['key']):
    rows.append([l['key'], l['name'], l.get('library', ''), l['type'], l['state']] + [l['nirf_ind'][n['id']] for n in N] + [' || '.join(f"{k}: {v['url']} | {v['text']}" for k, v in l.get('nirf_ev', {}).items())])
sheet('NIRF-linked indicators', rows, [11, 44, 30, 22, 18] + [18] * 6 + [120])
rows = [['code', 'parameter head', 'weight', 'dimensions (weight)', 'NIRF counterpart']] + [[h['id'], h['name'], h['weight'], ', '.join(f"{d} {next(x['name'] for x in core if x['id']==d)} ({next(x['weight'] for x in core if x['id']==d)})" for d in h['dims']), h['nirf']] for h in H]
rows += [[], ['indicator', 'label', 'NIRF source', 'text rule (case-insensitive)', 'share of scored libraries']] + [[n['id'], n['label'], n['nirf'], n['rx'], n['prevalence']['All']] for n in N]
rows += [[], ['NIRF parameter considered', 'decision and reason']] + [list(x) for x in D['nirf_not_adopted']]
rows += [[], ['Source', D['nirf_source']['url'] + ' (checked ' + D['nirf_source']['checked'] + ')']]
sheet('NIRF mapping', rows, [28, 44, 12, 70, 50])
wb.save(X); print(wb.sheetnames[-4:])
