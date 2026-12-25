"""Release 4.0.1 record-level checks. Writes /srv/libra/verify/v41/validate_v41.json"""
import json, re, collections
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
APP = open('/srv/libra/glpir-site/assets/app.js', encoding='utf-8').read()
REG = D['register']; L = D['libraries']; RI = {r['id']: r for r in REG}
OUT = []
def check(name, ok, detail=''):
    OUT.append({'check': name, 'pass': bool(ok), 'detail': detail if isinstance(detail, (str, int, float)) else json.dumps(detail, ensure_ascii=True)[:300]})

URL = re.compile(r'^https?://[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+(:\d+)?(/[^\s,;"\'<>]*)?$', re.I)
bad = [(r['id'], f, r.get(f)) for r in REG for f in ('website', 'library_url') if r.get(f) and not URL.match(r[f])]
check('V1 every website and library address is a well-formed http(s) URL', not bad, bad or 'none malformed')
check('V2 no placeholder values (Null, NA, TBD, lorem) in names or addresses',
      not [r['id'] for r in REG if re.search(r'\b(null|n/?a|tbd|lorem|placeholder)\b', (r['name'] + ' ' + (r.get('website') or '')), re.I)])
nm = collections.defaultdict(list)
for r in REG: nm[(r.get('name_display') or r['name']).strip().lower()].append(r['id'])
dup = {k: v for k, v in nm.items() if len(v) > 1}
check('V3 no two records share a display name', not dup, dup or 'all unique')
dom = collections.defaultdict(list)
for r in REG:
    d = re.sub(r'^www\.', '', (r.get('website') or '').lower().split('//')[-1].split('/')[0])
    if d: dom[d].append(r['id'])
FLAG = ('Duplicate listing', 'Listed by UGC, now')
shared = {d: v for d, v in dom.items() if len(v) > 1 and not any(RI[i]['status'].startswith(FLAG) for i in v)}
check('V4 shared website domains are only the flagged duplicate or merged listings', not shared, shared or 'only flagged pairs share a domain')
check('V5 every record has a verification level from the defined set',
      all(r.get('verification') in D['verification_def'] for r in REG), dict(collections.Counter(r.get('verification') for r in REG)))
check('V6 every record carries a source and a check date', all(r.get('source') and r.get('checked') for r in REG))
check('V7 establishment year present only with a stated source; otherwise Not available',
      all((r.get('established') and 'Wikipedia' in r.get('established_src', '')) or (not r.get('established') and r.get('established_src', '').startswith('Not available')) for r in REG),
      f"{sum(1 for r in REG if r.get('established'))} with year")
check('V8 no year is attached to a UGC university (UGC list holds none)',
      not [r['id'] for r in REG if r['type'] in ('Central universities', 'State universities') and r.get('established')])
check('V9 UGC status only on UGC universities and only 2(f) or 2(f) & 12B',
      all(r['type'] in ('Central universities', 'State universities') and r['ugc_status'] in ('2(f)', '2(f) & 12B') for r in REG if r.get('ugc_status')),
      dict(collections.Counter(r.get('ugc_status') for r in REG if r.get('ugc_status'))))
cids = {c[0] for c in D['data_corrections']}
added = ['in0758', 'in0759', 'in0760', 'in0761']
check('V10 the four added Institutes exist, are pending and are logged', all(i in RI and RI[i]['verification'] == 'Verification pending' and i in cids for i in added))
check('V11 records with a corrected address keep the listed address and are logged',
      all(r['id'] in cids for r in REG if r.get('listed_website')), sum(1 for r in REG if r.get('listed_website')))
check('V12 IIAC removed and recorded', 'in0735' not in RI and any(x[0] == 'in0735' for x in D.get('removed_v41', [])))
check('V13 unscored records are never in the ranked list', not ({r['id'] for r in REG if r['status'] != 'Scored'} & {l['key'] for l in L}))
check('V14 coverage equals register status counts and sums to the register',
      D['coverage'] == dict(collections.Counter(r['status'] for r in REG)) and sum(D['coverage'].values()) == len(REG))
lc = collections.Counter(r['type'] for r in REG)
check('V15 peer-group listed counts equal register counts', all(t['listed'] == lc[t['type']] for t in D['type_summary']), dict(lc))
st = dict((s[0], s[1]) for s in D['stats'])
check('V16 stats row Government institutions listed = register size', st.get('Government institutions listed') == len(REG), st.get('Government institutions listed'))
miss_hi = [s for s in D['coverage'] if s != 'Scored' and ("'" + s + "'") not in APP and ('"' + s + '"') not in APP]
check('V17 every status has a Hindi label in the interface', not miss_hi, miss_hi or 'all statuses mapped')
# geography: every point inside India's bounding box; state-level points flagged
box = [r['id'] for r in REG if not (6.5 <= r['geo']['lat'] <= 37.2 and 68.0 <= r['geo']['lon'] <= 97.5)]
check('V18 every map position lies within the India bounding box', not box, box or 'all inside')
try:
    G = json.load(open('/srv/libra/verify/v41/geo_check_after.json'))
    check('V19 point-in-polygon: positions outside their state are only known base-map artefacts', not G['unexplained'], G['unexplained'] or G['summary'])
except FileNotFoundError:
    check('V19 point-in-polygon result available', False, 'run geo_check_after.py')
check('V20 revision record present and matches the logged corrections', D.get('revision', {}).get('id') in ('4.0.1', '4.0.2') and D['revision']['corrections_added'] == len(D['data_corrections']) - 56,
      D.get('revision', {}).get('corrections_added'))
json.dump(OUT, open('/srv/libra/verify/v41/validate_v41.json', 'w'), indent=1, ensure_ascii=True)
for o in OUT: print('PASS' if o['pass'] else 'FAIL', o['check'], '' if o['pass'] else o['detail'])
print(sum(o['pass'] for o in OUT), '/', len(OUT))
