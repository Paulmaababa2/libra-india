"""Independent audit of LIBRA India data.
Recomputes every score, band, place, peer-group summary, coverage count and finding
from the raw evidence marks, without using the portal's scoring code (measure.js / score3.js).
Usage: python3 independent_audit.py <path to libra.json> <downloads dir> > audit_results.json
"""
import json, sys, csv, hashlib, os, statistics, collections, re
import numpy as np

def _rank(a):
    a = np.asarray(a, float); o = a.argsort(kind='mergesort'); r = np.empty(len(a)); r[o] = np.arange(1, len(a) + 1)
    for v in np.unique(a):
        idx = a == v; r[idx] = r[idx].mean()
    return r
class _S:
    def __init__(s, c): s.correlation = c
def spearmanr(x, y):
    return _S(float(np.corrcoef(_rank(x), _rank(y))[0, 1]))

D = json.load(open(sys.argv[1])); DL = sys.argv[2] if len(sys.argv) > 2 else None
R = collections.OrderedDict(); FAIL = []
def check(name, ok, detail=''):
    R[name] = {'pass': bool(ok), 'detail': detail}
    if not ok: FAIL.append(name)

core = D['core']; mods = D['modules']; F = D['framework']; L = D['libraries']; REG = D['register']
# 1 Framework integrity
ids = [i['id'] for x in core for i in x['items']]
check('F1 core weights sum to 100', sum(x['weight'] for x in core) == 100, sum(x['weight'] for x in core))
check('F2 core item ids unique', len(ids) == len(set(ids)), len(ids))
check('F3 core items = 61, dimensions = 11', len(ids) == 61 and len(core) == 11, f'{len(ids)} items, {len(core)} dimensions')
SOC={'M1','M2','M3','M4','M5','M6'}
check('F4 every item has a text pattern (social accounts M1 to M6: account-link rule) and a standard basis', all((i.get('rx') or i['id'] in SOC) and (i.get('std') or x.get('std')) for x in core for i in x['items']))
check('F5 G4 removed (no double count with S4)', 'G4' not in ids)
check('F6 every pattern compiles', all(re.compile(i['rx'], re.I) or True for x in core for i in x['items'] if i.get('rx')))

# 2 Score recomputation
bands = sorted(F['bands'], key=lambda b: -b[0])
def band(v): return next(n for t, n in bands if v >= t)
bad = []; maxdiff = 0
for l in L:
    m = l['marks']; mod = l['module']; dims = {}
    for x in core:
        if x.get('applies') and mod not in x['applies']: dims[x['id']] = None; continue
        its = [i['id'] for i in x['items']]
        dims[x['id']] = 100 * sum(m[i] for i in its) / len(its)
    w = {k: next(x['weight'] for x in core if x['id'] == k) for k, v in dims.items() if v is not None}
    csi = sum(dims[k] * w[k] for k in w) / sum(w.values())
    mi = [i['id'] for i in mods[mod]]; tmi = 100 * sum(m[i] for i in mi) / len(mi)
    tsc = F['core_share'] * csi + F['module_share'] * tmi
    # compare published (one decimal, halves rounded up) with the unrounded value
    diffs = [abs(csi - l['CSI']), abs(tmi - l['TMI']), abs(tsc - l['TSC'])]
    diffs += [abs(dims[k] - l['dims'][k]) for k in dims if dims[k] is not None]
    nonapp = all((l['dims'].get(k) is None) == (dims[k] is None) for k in dims)
    md = max(diffs); maxdiff = max(maxdiff, md)
    if md > 0.0501 or not nonapp or band(l['TSC']) != l['band']: bad.append(l['key'])
check('S1 every score recomputed from marks (core, module, total, 11 dimensions)', not bad, f'{len(L)} libraries; max difference {maxdiff:.3f}; mismatches {bad[:10]}')
check('S2 band matches thresholds for every library', all(band(l['TSC']) == l['band'] for l in L))
bc = collections.Counter(l['band'] for l in L)
check('S3 band counts', True, dict(bc))
check('S4 no score outside 0 to 100', all(0 <= l['TSC'] <= 100 for l in L))

# 3 Places within peer groups (standard competition ranking)
rb = []
for g in D['type_order']:
    G = [l for l in L if l['type'] == g]
    for l in G:
        r = 1 + sum(1 for o in G if o['TSC'] > l['TSC'])
        if r != l['rank'] or l['n'] != len(G): rb.append(l['key'])
check('P1 every place is a correct competition rank within its peer group', not rb, rb[:10])
check('P2 no cross-group (all-India) rank is published', all('india_rank' not in l for l in L))
# ties
ties = sum(1 for g in D['type_order'] for v, c in collections.Counter(l['TSC'] for l in L if l['type'] == g).items() if c > 1)
check('P3 tied scores share a place', not rb, f'{ties} tied score values')

# 4 Peer-group summaries used by the charts
ts = {t['type']: t for t in D['type_summary']}
sb = []
for g in D['type_order']:
    G = [l['TSC'] for l in L if l['type'] == g]; t = ts[g]
    lst = sum(1 for r in REG if r['type'] == g)
    if t['n'] != len(G) or t['listed'] != lst or abs(t['mean_TSC'] - statistics.mean(G)) > 0.0501 \
       or abs(t['median_TSC'] - statistics.median(G)) > 0.0501 or abs(t['max_TSC'] - max(G)) > 0.051: sb.append(g)
check('G1 peer-group listed, scored, mean, median and maximum', not sb, sb)
check('G2 summary order matches peer-group order used by the interface', [t['type'] for t in D['type_summary']] == D['type_order'])
from decimal import Decimal as _Dc, ROUND_HALF_UP as _HU
import statistics as _sx
def _half_up(x): return float(_Dc(str(round(float(x)*10,6))).quantize(_Dc('1'),rounding=_HU))/10
_g3=[]
for t in D['type_summary']:
    g=[l['TSC'] for l in D['libraries'] if l['type']==t['type']]
    if (t['mean_TSC'],t['median_TSC'])!=(_half_up(_sx.mean(g)),_half_up(_sx.median(g))): _g3.append(t['type'])
check('G3 group mean and median stored with the same half-up rounding the portal displays', not _g3, _g3 or 'all 7 groups exact')

# 5 Register and coverage
rid = [r['id'] for r in REG]
check('R1 register ids unique; 747 academic institutions (data revision 4.0.2); no library bodies', len(rid) == len(set(rid)) == 747 == dict(D['stats']).get('Government institutions listed') and not any(r['type'] == 'Library bodies' for r in REG) and all(l['module'] == 'Academic' for l in L), len(rid))
check('R2 57 Central and 523 State universities', sum(r['type'] == 'Central universities' for r in REG) == 57 and sum(r['type'] == 'State universities' for r in REG) == 523)
sc = {r['id'] for r in REG if r['status'] == 'Scored'}
check('R3 scored register entries = scored libraries', sc == {l['key'] for l in L}, f'{len(sc)} vs {len(L)}')
check('R4 coverage table equals register status counts', D['coverage'] == dict(collections.Counter(r['status'] for r in REG)))
check('R5 no private or deemed institution (IISc the only deemed)', all(str(r.get('funding')).startswith(('Central Government', 'State Government')) for r in REG) and not any(re.search(r'private|deemed', str(r.get('funding')), re.I) for r in REG), collections.Counter(r.get('funding') for r in REG))
check('R6 every institution has a map position', all(r.get('geo') and r['geo'].get('lat') is not None for r in REG))
check('R7 unscored institutions carry no score', all(r.get('score') in (None, '') for r in REG if r['status'] != 'Scored'))
# recheck
rc = D['recheck']
check('R8 re-check totals add up', rc['found'] + rc['homepage_only'] + rc['still_unreachable'] == rc['checked'], rc)
check('R9 unreachable count matches register (after the 4.0.1 reclassifications)', rc['still_unreachable'] - len(rc.get('after_4_0_1', {}).get('reclassified', [])) == rc.get('after_4_0_1', {}).get('still_unreachable', rc['still_unreachable']) == D['coverage'].get('Website not reachable on repeated checks (23 Dec 2026)'))

# 6 Findings recomputed independently
I = D['insights']; ac = [l for l in L if l['module'] == 'Academic']
wp = I['web_presence']
check('I1 web presence', wp['scored'] == len(L) and wp['register'] == len(REG))
cf = [l['TSC'] for l in ac if l['type'] != 'State universities']; st = [l['TSC'] for l in ac if l['type'] == 'State universities']
cv = I['central_vs_state']
check('I2 central vs state means and n', abs(np.mean(cf) - cv['mean_central_funded']) < .051 and abs(np.mean(st) - cv['mean_state']) < .051 and len(cf) == cv['n_central_funded'] and len(st) == cv['n_state'], f'{np.mean(cf):.2f} (n {len(cf)}) vs {np.mean(st):.2f} (n {len(st)})')
rng = np.random.default_rng(7); bs = [rng.choice(cf, len(cf)).mean() - rng.choice(st, len(st)).mean() for _ in range(4000)]
lo, hi = np.percentile(bs, [2.5, 97.5])
check('I3 bootstrap CI reproduced with a different seed (within 0.5)', abs(lo - cv['ci95'][0]) < .5 and abs(hi - cv['ci95'][1]) < .5, f'{lo:.1f} to {hi:.1f} vs {cv["ci95"]}')
tz = I['triad_zero']
check('I4 research and literacy zero counts', tz['no_IL_evidence'] == sum(l['dims']['D3'] == 0 for l in ac) and tz['no_research_support'] == sum(l['dims']['D4'] == 0 for l in ac) and tz['no_research_visibility'] == sum(l['dims']['D5'] == 0 for l in ac) and tz['none_of_three'] == sum(l['dims']['D3'] == l['dims']['D4'] == l['dims']['D5'] == 0 for l in ac))
lvb = []
for r in I['least_visible'] + I['most_visible']:
    dim = r[2]; app = [l for l in L if l['dims'].get(dim) is not None]
    v = round(100 * sum(l['marks'][r[0]] for l in app) / len(app), 1)
    if abs(v - r[3]) > .051: lvb.append((r[0], v, r[3]))
check('I5 least and most visible services (prevalence)', not lvb, lvb)
sf = I['staff']
check('I6 staff counts S1 to S6 and none of six', all(sf[k] == sum(l['marks'][k] for l in L) for k in ['S1', 'S2', 'S3', 'S4', 'S5', 'S6']) and sf['none_of_six'] == sum(l['dims']['D11'] == 0 for l in L))
rest = [l['TSC'] for l in L]; rho = spearmanr([l['dims']['D11'] for l in L], [ (l['CSI'] * 100 - l['dims']['D11'] * 8) for l in L]).correlation
check('I7 staff vs rest of score is positive and moderate', 0.3 < rho < 0.7, f'independent rho (D11 vs core without D11) {rho:.3f}; published {sf["rho_with_rest_of_score"]}')
hv = [(l['holdings']['Books and volumes']['value'], l['TSC']) for l in L if isinstance(l.get('holdings'), dict) and isinstance(l['holdings'].get('Books and volumes'), dict) and l['holdings']['Books and volumes'].get('value')]
if hv:
    r_ = spearmanr([a for a, b in hv], [b for a, b in hv]).correlation
    check('I8 holdings vs score', abs(r_ - I['collection_vs_service']['spearman_rho']) < .02 and len(hv) == I['collection_vs_service']['n'], f'rho {r_:.3f}, n {len(hv)}')
so = I['social']
check('I9 social media and outreach counts', so['newsletter_or_alerts'] == sum(l['marks']['M7'] for l in L) and so['new_arrivals'] == sum(l['marks']['M8'] for l in L))
ps = I['policy_signals']
check('I10 policy signals', ps['plagiarism_service_R4'] == sum(l['marks']['R4'] for l in ac) and ps['institutional_repository_R1'] == sum(l['marks']['R1'] for l in ac) and ps['citizens_charter_Q2'] == sum(l['marks']['Q2'] for l in L))
nb = []
for c in I['nirf']:
    pr = [(x['rank'], l['TSC']) for l in L for x in (l.get('nirf') or []) if x.get('list') == c['nirf_list'] and x.get('rank')]
    if pr:
        r_ = spearmanr([a for a, b in pr], [b for a, b in pr]).correlation
        # published rho is sign-adjusted (rank 1 = best) so compare magnitudes and n
        if len(pr) != c['n'] or abs(abs(r_) - abs(c['spearman_rho'])) > .02: nb.append((c['nirf_list'], round(r_, 3), len(pr)))
    else: nb.append((c['nirf_list'], 'no data'))
check('I11 NIRF correlations', not nb, nb)

# 7 Downloads consistency
if DL:
    sums = {}
    for line in open(os.path.join(DL, 'SHA256SUMS.txt')):
        h, f = line.split(None, 1); sums[f.strip()] = h
    badh = [f for f, h in sums.items() if hashlib.sha256(open(os.path.join(DL, f), 'rb').read()).hexdigest() != h]
    check('D1 every download matches its SHA-256 checksum', not badh, f'{len(sums)} files; bad {badh}')
    def rows(fn): return list(csv.DictReader(open(os.path.join(DL, fn), encoding='utf-8-sig')))
    lib = rows('libraries_scores.csv'); reg = rows('register.csv')
    sk = [k for k in lib[0] if 'Score' in k][0]; kk = [k for k in lib[0] if k.lower() == 'key'][0]
    J = {l['key']: l['TSC'] for l in L}
    check('D2 libraries_scores.csv: one row per scored library, scores equal JSON', len(lib) == len(L) and all(abs(float(r[sk]) - J[r[kk]]) < .051 for r in lib), f'{len(lib)} rows, column {sk}')
    check('D3 register.csv: one row per institution', len(reg) == len(REG), len(reg))
    rcs = rows('recheck_register.csv')
    check('D4 recheck_register.csv: 179 rows', len(rcs) == rc['checked'], len(rcs))
    ff = rows('findings.csv')
    check('D5 findings.csv covers findings 1 to 10', {str(r[list(r)[0]]) for r in ff} >= {str(i) for i in range(1, 11)}, sorted({r[list(r)[0]] for r in ff}))
    jj = json.load(open(os.path.join(DL, 'libra_full_data.json')))
    check('D6 JSON download identical to portal data', jj == D)

# 8 User feedback layer (release 3.3)
FM = D.get('feedback_meta')
check('U1 feedback_meta present and every scored library has a feedback record', bool(FM) and all('feedback' in l for l in L), len([l for l in L if 'feedback' in l]))
if FM:
    cnt = {'channel': sum(1 for l in L if l['feedback'].get('channel')),
           'testimonials': sum(1 for l in L if l['feedback'].get('testimonials')),
           'suggestion': sum(1 for l in L if l['feedback'].get('suggestion')),
           'survey_results': sum(1 for l in L if l['feedback'].get('survey_results')),
           'external': sum(1 for l in L if l['feedback'].get('external'))}
    cnt['any_signal'] = sum(1 for l in L if any(l['feedback'].get(k) for k in ('channel','testimonials','suggestion','survey_results','external')))
    check('U2 feedback counts equal the per-library records', all(FM['counts'][k] == v for k, v in cnt.items()), cnt)
    rej = {k for g in FM.get('rejected', {}).values() for k in g}
    acc = [l['key'] for l in L if (l['feedback'].get('testimonials') and l['key'] in FM['rejected'].get('testimonials', {})) or (l['feedback'].get('survey_results') and l['key'] in FM['rejected'].get('survey_results', {}))]
    check('U3 no rejected feedback item is shown as accepted', not acc, acc)
    ext = [l['key'] for l in L if l['feedback'].get('external') and not (isinstance(l['feedback']['external'], dict) and l['feedback']['external'].get('source'))]
    check('U4 no external rating without a named source', not ext, ext)
    bg = FM['by_group']; gs = collections.Counter(l['type'] for l in L)
    check('U5 feedback group totals add up (all 423 libraries reviewed for feedback in release 3.6)', sum(v['n'] for v in bg.values()) == len(L) and sum(v['channel'] for v in bg.values()) == cnt['channel'], {g: v['n'] for g, v in bg.items()})
if len(sys.argv) > 3:
    B = json.load(open(sys.argv[3])); BL = {l['key']: l for l in B['libraries']}
    chg = [l['key'] for l in L if {k: v for k, v in l.items() if k != 'feedback'} != BL.get(l['key'])]
    top = [k for k in B if k != 'libraries' and B[k] != D.get(k)]
    # release 3.5: baseline is the 3.4 data. D6 gains M9 and M10; every other check, text rule and weight is unchanged.
    BC = {i['id']: (i.get('rx'), x['weight']) for x in B['core'] for i in x['items']}; NC = {i['id']: (i.get('rx'), x['weight']) for x in D['core'] for i in x['items']}
    extra = sorted(set(NC) - set(BC)); d6 = next(x for x in D['core'] if x['id'] == 'D6')
    check('V1 only M9 and M10 added to D6; all other checks, text rules, weights, module and bands unchanged', extra == ['M10', 'M9'] and all(NC[k] == v for k, v in BC.items()) and {'M9', 'M10'} <= {i['id'] for i in d6['items']} and B['modules']['Academic'] == D['modules']['Academic'] and B['framework']['bands'] == D['framework']['bands'], extra)
    lost = [l['key'] for l in L if l['key'] in BL and any(v and not l['marks'].get(i) for i, v in BL[l['key']]['marks'].items())]
    check('V2 no mark from the baseline release removed', not lost, lost[:10])
    HS = {h['key']: h['source'] for h in D.get('association_hosts', [])}
    added = []; bad = []
    for l in L:
        b = BL.get(l['key'])
        if not b and not l.get('new_v35'): bad.append(l['key']); continue
        a = sorted(i for i, v in l['marks'].items() if v and not (b or {'marks': {}})['marks'].get(i)); added += a
        if a != sorted(l.get('new_marks_v35', [])): bad.append(l['key'])
        for i in a:
            e = l['evidence'].get('Core:' + i) or l['evidence'].get('Academic:' + i) or ''
            u = e.rsplit('[page: ', 1)[-1].rstrip(']') if '[page: ' in e else ''
            if not u or (u not in l['pages_read'] and not (i == 'M10' and HS.get(l['key']) == u)): bad.append(l['key'] + ':' + i)
    check('V3 every added mark is listed, has an excerpt and names a page that was read (or, for M10 hosts, the source document)', not bad, f'{len(added)} added marks; problems {bad[:10]}')
    keys_b = {l['key'] for l in B['libraries']}; keys_n = {l['key'] for l in L if l.get('new_v35')}
    check('V4 the scored set is the baseline plus the libraries added in 3.5, each marked Scored in the register', keys_b | keys_n == {l['key'] for l in L} and not keys_b & keys_n and all(r['status'] == 'Scored' for r in REG if r['id'] in keys_n), f'{len(keys_b)} + {len(keys_n)} = {len(L)}')
    import csv as _csv
    CH = list(_csv.DictReader(open('/srv/libra/india/score_changes_v35.csv', encoding='utf-8')))
    J2 = {l['key']: l for l in L}
    check('V5 change log matches scores in both releases', len(CH) == len(L) and all(abs(float(r['score_v3_5']) - J2[r['library_id']]['TSC']) < .051 and (r['score_v3_4'] == '' if r['library_id'] in keys_n else abs(float(r['score_v3_4']) - BL[r['library_id']]['TSC']) < .051) for r in CH), len(CH))
    AU = list(_csv.DictReader(open('/srv/libra/india/library_audit_v35.csv', encoding='utf-8')))
    check('V6 audit table has one row per scored library and matches pages read and scores', len(AU) == len(L) and all(int(r['pages_read_v3_5']) == len(J2[r['library_id']]['pages_read']) and abs(float(r['score_v3_5']) - J2[r['library_id']]['TSC']) < .051 for r in AU), len(AU))

json.dump({'checks': R, 'failed': FAIL, 'n_checks': len(R), 'n_failed': len(FAIL)}, sys.stdout, indent=1, ensure_ascii=False, default=str)
