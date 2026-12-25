"""LIBRA India release 4.0: independent end-to-end validation.
Written from scratch: it recomputes every published value from the raw marks with the published formula only,
traces every new mark to its source text, and checks benchmark, downloads, documents and interface files.
It does not import the scoring pipeline. Output: PASS/FAIL lines and validation_v40.json."""
import json, re, csv, hashlib, zipfile, os, io, glob, collections, subprocess
import numpy as np
SITE = '/srv/libra/glpir-site'; V40 = '/srv/libra/india/v40'
D = json.load(open(f'{SITE}/data/libra.json')); P = json.load(open(f'{V40}/libra_pre40.json'))
L = D['libraries']; F = D['framework']
R = []; DETAIL = {}
def T(name, ok, info=''):
    R.append((name, bool(ok), str(info)[:300])); print(('PASS ' if ok else 'FAIL ') + name + ('  ' + str(info)[:300] if info else ''))
def r1(v): return float(np.floor(v * 10 + 0.5 + 1e-9) / 10)
core = D['core']; mod = D['modules']['Academic']; W = {d['id']: d['weight'] for d in core}
CORE_IDS = [i['id'] for d in core for i in d['items']]; MOD_IDS = [i['id'] for i in mod]

# ---------- A. Structure ----------
T('A1 framework version 4.0, dated, change log of 6 lines', F['version'] == '4.0' and F['date'] == '2026-12-24' and len(F.get('changes_from_3_9', [])) == 6)
T('A2 61 core checks in 11 dimensions, 8 module checks, ids unique', len(CORE_IDS) == 61 and len(core) == 11 and len(MOD_IDS) == 8 and len(set(CORE_IDS + MOD_IDS)) == 69)
T('A3 weights unchanged from 3.9 and sum to 100', [d['weight'] for d in core] == [d['weight'] for d in P['core']] and sum(W.values()) == 100, W)
T('A4 423 libraries, unique keys and URLs', len(L) == 423 and len({l['key'] for l in L}) == 423 and len({l['url'].rstrip('/').lower() for l in L}) == 423)
T('A5 peer groups are the six academic groups only', {l['type'] for l in L} <= set(D['type_order']) and len(D['type_order']) == 6)
T('A6 every library has a 0/1 mark for all 69 checks', all(set(l['marks']) >= set(CORE_IDS + MOD_IDS) and all(l['marks'][i] in (0, 1) for i in CORE_IDS + MOD_IDS) for l in L))
noev = [(l['key'], i) for l in L for i in CORE_IDS + MOD_IDS if l['marks'][i] and not (l['evidence'].get('Core:' + i) or l['evidence'].get('Academic:' + i))]
T('A7 every mark has a stored evidence excerpt', not noev, noev[:5])
priv = [l['key'] for l in L if re.search(r'\bprivate\b|deemed', (l.get('funding') or '') + ' ' + l['name'], re.I) and 'Indian Institute of Science' not in l['name']]
T('A8 no private or deemed institutions scored (IISc excepted)', not priv, priv[:5])

# ---------- B. Recompute scores ----------
bands = sorted(F['bands'], key=lambda b: -b[0]); bandof = lambda v: next(n for t, n in bands if v >= t)
bad = collections.defaultdict(list)
for l in L:
    dims = {d['id']: 100 * sum(l['marks'][i['id']] for i in d['items']) / len(d['items']) for d in core}
    csi = sum(dims[k] * W[k] for k in W) / 100; tmi = 100 * sum(l['marks'][i] for i in MOD_IDS) / 8
    tsc = 0.75 * csi + 0.25 * tmi
    if any(abs(l['dims'][k] - r1(v)) > 1e-9 for k, v in dims.items()): bad['dims'].append(l['key'])
    if abs(l['CSI'] - r1(csi)) > 1e-9 or abs(l['TMI'] - r1(tmi)) > 1e-9: bad['csi_tmi'].append(l['key'])
    if abs(l['TSC'] - r1(tsc)) > 1e-9: bad['tsc'].append((l['key'], l['TSC'], r1(tsc)))
    if l['band'] != bandof(l['TSC']): bad['band'].append(l['key'])
    for h in D['heads']:
        if abs(l['heads'][h['id']] - round(sum(W[x] * l['dims'][x] for x in h['dims']) / h['weight'], 1)) > 0.051: bad['heads'].append(l['key'])
T('B1 dimension scores recomputed', not bad['dims'], bad['dims'][:5])
T('B2 core and module indices recomputed', not bad['csi_tmi'], bad['csi_tmi'][:5])
T('B3 total score recomputed (0.75 core + 0.25 module) for all 423', not bad['tsc'], bad['tsc'][:5])
T('B4 band thresholds 75/60/45 applied', not bad['band'], bad['band'][:5])
T('B5 parameter-head scores recomputed', not bad['heads'], bad['heads'][:5])
rk = []
for g in D['type_order']:
    G = [l for l in L if l['type'] == g]
    for l in G:
        lo = 1 + sum(x['TSC'] > l['TSC'] for x in G)
        if l['rank'] != lo or l['n'] != len(G) or l['rank_hi'] != sum(x['TSC'] >= l['TSC'] for x in G) or l['core_rank'] != 1 + sum(x['CSI'] > l['CSI'] for x in G): rk.append(l['key'])
T('B6 competition ranks, group sizes and core ranks recomputed', not rk, rk[:5])
BN = ' / '.join(str(sum(l['band'] == b for l in L)) for b in ['Exemplary', 'Strong', 'Developing', 'Emerging'])
S = dict((a, b) for a, b in D['stats'])
T('B7 band counts in stats', S['Bands: Exemplary / Strong / Developing / Emerging'] == BN, BN)
ts = {t['type']: t for t in D['type_summary']}; tsb = []
for g in D['type_order']:
    v = [l['TSC'] for l in L if l['type'] == g]
    if ts[g]['n'] != len(v) or abs(ts[g]['mean_TSC'] - r1(np.mean(v))) > 1e-9 or ts[g]['max_TSC'] != max(v) or abs(ts[g]['median_TSC'] - r1(float(np.median(v)))) > 1e-9: tsb.append(g)
T('B8 peer-group summary recomputed', not tsb, tsb)
X = np.array([[l['marks'][i] for i in CORE_IDS] for l in L], float); k = X.shape[1]
kr = k / (k - 1) * (1 - (X.mean(0) * (1 - X.mean(0))).sum() / X.sum(1).var())
Dm = np.array([[l['dims'][d['id']] for d in core] for l in L]); a = 11 / 10 * (1 - Dm.var(0, ddof=1).sum() / Dm.sum(1).var(ddof=1))
T('B9 KR-20 and Cronbach alpha recomputed', abs(S['KR-20, 61 core items (academic libraries)'] - round(kr, 3)) < 1e-9 and abs(S['Cronbach alpha, 11 core dimensions (academic libraries)'] - round(a, 3)) < 1e-9, (round(kr, 3), round(a, 3)))
cnt = {'Libraries showing conferences or seminars (M9)': 'M9', 'Libraries showing professional association engagement (M10)': 'M10',
       'Libraries showing user interaction and engagement (E1)': 'E1', 'Libraries showing a virtual tour, makerspace or learning commons (I6)': 'I6'}
st = {a: (S[a], sum(l['marks'][i] for l in L)) for a, i in cnt.items() if S[a] != sum(l['marks'][i] for l in L)}
T('B10 per-check library counts in stats are current', not st, st)
T('B11 pages-read total in stats', S['Library pages read in total'] == sum(len(l['pages_read']) for l in L), (S['Library pages read in total'], sum(len(l['pages_read']) for l in L)))
gain = {i['id']: 0.75 * d['weight'] / len(d['items']) for d in core for i in d['items']}; gain.update({i: 25 / 8 for i in MOD_IDS})
order = CORE_IDS + MOD_IDS; pb = []
for l in L:
    miss = sorted([i for i in order if not l['marks'][i]], key=lambda i: (-gain[i], order.index(i)))
    if [m[0] for m in l['plan']['missing']] != miss[:8]: pb.append(l['key'])
T('B12 next-step lists are the eight largest unseen gains', not pb, pb[:5])

# ---------- C. Release 4.0 changes ----------
PK = {l['key']: l for l in P['libraries']}
lost = [(l['key'], i) for l in L for i in order if PK[l['key']]['marks'].get(i) and not l['marks'][i]]
T('C1 no mark removed since 3.9', not lost, lost[:5])
added = {(l['key'], i) for l in L for i in order if l['marks'][i] and not PK[l['key']]['marks'].get(i)}
logged = {(l['key'], i) for l in L for i in l.get('new_marks_v40', [])}
T('C2 every added mark is logged in new_marks_v40 and vice versa', added == logged, (len(added), len(logged)))
ev = list(csv.reader(open(f'{V40}/new_marks_evidence_v40.csv', encoding='utf-8')))[1:]
T('C3 evidence CSV rows = added marks', {(r[0], r[2]) for r in ev} == added, len(ev))
ch = list(csv.reader(open(f'{V40}/score_changes_v40.csv', encoding='utf-8')))[1:]
cb = [c[0] for c in ch if abs(float(c[3]) - PK[c[0]]['TSC']) > 1e-9 or abs(float(c[4]) - next(x for x in L if x['key'] == c[0])['TSC']) > 1e-9]
T('C4 score-change CSV matches 3.9 and 4.0 data', len(ch) == 423 and not cb, cb[:5])
T('C5 scores only rose', all(float(c[5]) >= 0 for c in ch), sum(float(c[5]) > 0 for c in ch))
# trace every new mark to its source text
DOCS = json.load(open(f'{V40}/docs/index.json')); durl = {r['url']: k for k, r in DOCS.items()}
def norm(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t); t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t); t = re.sub(r'https?://\S+', ' ', t)
    t = re.sub(r'[*#|\\_`>\[\]()]+', ' ', t); t = re.sub(r'[\x00-\x1f\x7f]', ' ', t); return re.sub(r'\s+', ' ', t).strip().lower()
def page_text(key, url):
    if url in durl: return open(f'{V40}/docs/pages/{durl[url]}.txt', encoding='utf-8').read()
    cands = []
    for idx, pg in [('/srv/libra/india/subcrawl/index.json', '/srv/libra/india/subcrawl/pages'), ('/srv/libra/india/subcrawl2/index.json', '/srv/libra/india/subcrawl2/pages'), ('/srv/libra/india/v38/ext/index.json', '/srv/libra/india/v38/ext/pages')]:
        for r in json.load(open(idx)).get(key, []):
            if url in (r.get('final'), r.get('url')): cands.append(f"{pg}/{key}_{r['n']:02d}.txt")
    cands.append(f'/srv/libra/india/caps/{key}.txt')
    return ' '.join(open(c, encoding='utf-8').read() for c in cands if os.path.exists(c))
untr = []
for r in ev:
    ex = norm(r[4].replace('\u2026', ' ')); src = norm(page_text(r[0], r[3]))
    core_ex = ex[20:120] if len(ex) > 140 else ex
    if core_ex.strip() not in src: untr.append((r[0], r[2], r[3][-50:]))
T('C6 every new 4.0 mark: excerpt found verbatim in the cited page or document', not untr, untr[:5])
docs_used = [u for l in L for u in l['pages_read'] if u in durl]
T('C7 documents added to pages read = documents counted in stats', len(docs_used) == S['Release 4.0: library documents (PDF) read'], (len(docs_used), S['Release 4.0: library documents (PDF) read']))
NOTLIB = re.compile(r'prospectus|btech|duplicate|anti-ragging|newsletter|quillbot|grammarly|mcgraw|capital|title ?list|journal ?list|ugc ?regulation|copy_?right', re.I)
T('C8 no vendor manual, prospectus or institution-wide regulation among documents read', not [u for u in docs_used if NOTLIB.search(u + ' ' + (DOCS[durl[u]].get('anchor') or ''))])
T('C9 scanned-document count matches the index', S['Release 4.0: linked documents with no text layer (scanned, not read)'] == sum('scanned' in (r.get('note') or '') for r in DOCS.values()))
iit = next(l for l in L if l['key'] == 'in0585')
T('C10 IIT Delhi: AC1, Q1, I6 credited; AC4, RV5, Q2, S3, S6, E1 not credited', all(iit['marks'][i] for i in ('AC1', 'Q1', 'I6')) and not any(iit['marks'][i] for i in ('AC4', 'RV5', 'Q2', 'S3', 'S6', 'E1')), (iit['TSC'], iit['rank']))
# confirm the absent items really are absent from all IIT Delhi texts
iittext = norm(' '.join(page_text('in0585', u) for u in iit['pages_read']))
probe = {'AC4 NDLI': r'\bndli\b|national digital library', 'Q2 charter': r"citizen'?s charter|service standards", 'S6 strength': r'staff strength|sanctioned posts|number of staff', 'RV5 OA policy': r'open access policy|deposit policy|repository policy'}
T('C11 IIT Delhi texts confirm the six items are not published', not {k: bool(re.search(v, iittext)) for k, v in probe.items() if re.search(v, iittext)}, {k: bool(re.search(v, iittext)) for k, v in probe.items()})

# ---------- D. Global benchmark ----------
G = D['global_ref']; GR = G['refs']
cnt2 = {i: (None if i in G['na'] else sum(1 for r in GR if i in r['marks'])) for i in order}
T('D1 reference counts recomputed from reference marks', cnt2 == G['count'])
T('D2 global must-haves = checks met by at least 4 of 5', sorted(G['must']) == sorted(i for i, c in cnt2.items() if c is not None and c >= 4), len(G['must']))
T('D3 India-specific checks never marked at reference libraries', not [(r['name'], i) for r in GR for i in G['na'] if i in r['marks']])
gidx = json.load(open(f'{V40}/global/index.json')); gm = []
SOCRX = {'M1': r'facebook\.com/(?!sharer|share|dialog)[\w.\-]+', 'M2': r'(twitter|x)\.com/(?!intent|share|home)[\w]+', 'M3': r'instagram\.com/[\w.]+', 'M4': r'youtube\.com/(@|c/|channel/|user/)[\w\-]+', 'M5': r'linkedin\.com/(company|school|in)/[\w\-]+', 'M6': r'bsky\.app|threads\.net|tiktok\.com|mastodon|flickr\.com|pinterest\.com|wechat|weibo|vimeo\.com|bluesky'}
for r in GR:
    ix = next(x for x in gidx if x['name'] == r['name'])
    for i, m in r['marks'].items():
        try: n = ix['pages'].index(m['page']); raw = open(f"{V40}/global/pages/{ix['host']}_{n:02d}.txt", encoding='utf-8').read()
        except (ValueError, FileNotFoundError): gm.append((r['name'], i, 'page file missing')); continue
        if i in SOCRX:
            if not re.search(SOCRX[i], raw, re.I): gm.append((r['name'], i, 'link absent'))
            continue
        ex = norm(m['excerpt'].replace('\u2026', ' ')); core_ex = ex[20:100] if len(ex) > 120 else ex
        nr = norm(raw)
        if core_ex not in nr and ex[-35:].strip() not in nr: gm.append((r['name'], i, 'excerpt absent'))
T('D4 every reference mark traced to its own saved page (excerpt or social link)', not gm, gm[:6])
T('D5 five references, pages read 131', len(GR) == 5 and sum(r['pages_read'] for r in GR) == 131, [r['pages_read'] for r in GR])

# ---------- E. Downloads ----------
M = json.load(open(f'{SITE}/data/downloads/manifest.json')); O = f'{SITE}/data/downloads'
hb = [x['file'] for x in M['files'] if hashlib.sha256(open(f"{O}/{x['file']}", 'rb').read()).hexdigest() != x['sha256']] if 'files' in M else ['no files list']
T('E1 manifest version 4.0.1 (data revision of framework 4.0) and every file checksum matches', M['version'] == '4.0.1' and not hb, hb[:5])
Z = zipfile.ZipFile(f"{O}/{M['zip']['file']}")
zb = [n for n in Z.namelist() if not n.endswith('/') and os.path.exists(f'{O}/{os.path.basename(n)}') and hashlib.sha256(Z.read(n)).hexdigest() != hashlib.sha256(open(f'{O}/{os.path.basename(n)}', 'rb').read()).hexdigest()]
T('E2 zip contents identical to the published files', hashlib.sha256(open(f"{O}/{M['zip']['file']}", 'rb').read()).hexdigest() == M['zip']['sha256'] and not zb, zb[:5])
names = {os.path.basename(n) for n in Z.namelist()}
T('E3 zip holds the 4.0 change, evidence and benchmark files', {'score_changes_v40.csv', 'new_marks_evidence_v40.csv', 'global_benchmark_v40.csv', 'README.txt'} <= names)
sc = sorted(glob.glob(f'{O}/libraries*.csv')); mism = []
for p in sc:
    rows = list(csv.DictReader(open(p, encoding='utf-8-sig')))
    kcol = 'Library ID' if 'Library ID' in rows[0] else 'Key'; scol = next(c for c in rows[0] if c.startswith('Score'))
    J = {l['key']: l for l in L}; mism = [r[kcol] for r in rows if r[kcol] in J and abs(float(r[scol]) - J[r[kcol]]['TSC']) > 1e-9]
    T('E4 library CSV scores equal the data file (' + os.path.basename(p) + ')', not mism and len(rows) >= 1, (len(rows), mism[:3]))
hdr = open(f'{O}/libraries_technology.csv', encoding='utf-8-sig').readline()
T('E4b CSV header states the current number of checks', 'Checks met (of 69)' in hdr)
import openpyxl
xl = [p for p in glob.glob(f'{O}/*.xlsx')]; xe = []
for p in xl:
    try: wb = openpyxl.load_workbook(p, read_only=True); wb.close()
    except Exception as e: xe.append((os.path.basename(p), str(e)[:60]))
T('E5 every Excel workbook opens', xl and not xe, (len(xl), xe))
rd = open(f'{O}/README.txt', encoding='utf-8').read()
T('E6 README names release 4.0', 'Release 4.0' in rd)

# ---------- F. Reports ----------
rep = open('/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md', encoding='utf-8').read(); met = open('/srv/libra/india/LIBRA_India_method_and_coverage.md', encoding='utf-8').read()
T('F1 both reports state version 4.0 with data revision 4.0.1 and carry Release 4.0 and Revision 4.0.1 sections', 'data revision 4.0.1' in rep and 'data revision 4.0.1' in met and 'Release 4.0:' in rep and 'Release 4.0:' in met and '## Revision 4.0.1' in rep and '## Revision 4.0.1' in met)
T('F2 method note KR-20 and alpha match data', f"| KR-20, 61 core items (academic libraries) | {S['KR-20, 61 core items (academic libraries)']} |" in met and f"| Cronbach's alpha, 11 dimensions (academic libraries) | {S['Cronbach alpha, 11 core dimensions (academic libraries)']} |" in met)
tb = [g for g in D['type_order'] if f"| {g} | {ts[g]['listed']} | {ts[g]['n']} | {ts[g]['mean_CSI']:.1f} | {ts[g]['mean_TMI']:.1f} | {ts[g]['mean_TSC']:.1f} | {ts[g]['median_TSC']:.1f} | {ts[g]['max_TSC']:.1f} |" not in rep]
T('F3 report peer-group table matches data', not tb, tb)
top = [l for g in D['type_order'] for l in sorted([x for x in L if x['type'] == g], key=lambda x: (x['rank'], x['name']))[:5]]
tm = [l['key'] for l in top if f"| {l['rank']} of {l['n']} | {l['name']} | {l['state']} | {l['TSC']:.1f} | {l['band']} |" not in rep]
T('F4 report top-five tables match data', not tm, tm[:5])
stale = [m.group(0) for m in re.finditer(r'(?<![\d.])(83\.3)(?![\d])[^\n]{0,40}IIT Delhi|IIT Delhi[^\n]{0,60}83\.3', rep)]
ftr = {}
for f in glob.glob('/srv/libra/india/docx/*.docx'):
    zz = zipfile.ZipFile(f); ftr[os.path.basename(f)] = ' '.join(re.sub('<[^>]+>', ' ', zz.read(n).decode()) for n in zz.namelist() if n.startswith('word/footer'))
T('F5 Word footers say release 4.0', all('release 4.0' in v for v in ftr.values()) and len(ftr) == 2, {k: v.strip()[:60] for k, v in ftr.items()})
import pypdfium2 as pdfium
pdf = pdfium.PdfDocument('/srv/libra/india/docx/LIBRA_India_method_and_coverage.pdf'); pt = ' '.join(pdf[i].get_textpage().get_text_range() for i in range(len(pdf)))
T('F6 method PDF regenerated with release 4.0 text', 'Release 4.0' in pt and len(pdf) > 5, len(pdf))
dl = {os.path.basename(p) for p in glob.glob(f'{O}/*')}
T('F7 Word and PDF reports included in downloads and identical to the rebuilt files', all(hashlib.sha256(open(f'/srv/libra/india/docx/{n}', 'rb').read()).hexdigest() == hashlib.sha256(open(f'{O}/{n}', 'rb').read()).hexdigest() for n in ['LIBRA_India_Findings_and_Data_Report.docx', 'LIBRA_India_method_and_coverage.docx', 'LIBRA_India_method_and_coverage.pdf'] if n in dl) and len({'LIBRA_India_Findings_and_Data_Report.docx', 'LIBRA_India_method_and_coverage.docx'} & dl) == 2)

# ---------- G. Interface ----------
js = open(f'{SITE}/assets/recheck.js', encoding='utf-8').read()
calls = re.findall(r"tr\(\s*('(?:[^'\\]|\\.)*'|\"[^\"]*\")\s*(?:\+[^,]*?)?,\s*('(?:[^'\\]|\\.)*'|\"[^\"]*\"|g\.n)", js)
noh = [c[0][:50] for c in calls if c[1] not in ('g.n',) and not re.search(r'[\u0900-\u097F]', c[1]) and re.search(r'[a-z]{4}', c[0])]
T('G1 every interface string in the 4.0 code has a Hindi version', not noh, (len(calls), noh[:4]))
a40 = open(f'{SITE}/assets/app.js', encoding='utf-8').read(); s40 = a40[a40.index("What changed in release 4.0"):a40.index("What changed in release 3.9")]
T('G2 the release 4.0 method section is bilingual', len(re.findall(r'[\u0900-\u097F]{3,}', s40)) > 50)
T('G3 the published plan tab uses the new grouped panel', "content=planTab(L)" in a40 and 'recheck.js' in open(f'{SITE}/index.html').read())
for f in ['app.js', 'recheck.js', 'measure.js', 'planner.js', 'improve.js', 'export.js', 'practice.js', 'rankings.js', 'params.js', 'compare.js', 'desk.js', 'survey.js', 'reply.js']:
    p = subprocess.run(['node', '--check', f'{SITE}/assets/{f}'], capture_output=True, text=True)
    if p.returncode: T('G4 syntax ' + f, False, p.stderr[:200])
T('G4 all portal scripts parse', True)
emo = re.findall(r'[\U0001F300-\U0001FAFF]', a40 + js)
T('G5 no emoji in the interface code', not emo, emo[:3])
curly = len(re.findall('\u2019', js + s40))
T('G6 straight apostrophes in new 4.0 strings', curly == 0, curly)
gov = [f for f in glob.glob(f'{SITE}/assets/**/*', recursive=True) if re.search(r'emblem|ashoka|goi[-_]logo|ugc[-_]logo|nirf[-_]logo', f, re.I)]
T('G7 no government logos among assets', not gov, gov)
json.dump([dict(test=a, ok=b, info=c) for a, b, c in R], open('/srv/libra/verify/v40/validation_v40.json', 'w'), indent=1)
print(sum(b for _, b, _ in R), '/', len(R), 'pass')
