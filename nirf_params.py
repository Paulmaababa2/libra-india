"""NIRF-inspired additions to LIBRA India (release 3.5).
(1) Five parameter heads, NIRF style, formed ONLY by regrouping the 11 existing dimensions
    (weights unchanged, so every score and rank stays exactly as published).
(2) Eight NIRF-linked indicators, read from the SAME stored pages (main library page + linked
    library pages) with ONE text rule each, for every scored library. Reported, not weighted.
(3) Improvement plan per library: unmet checks ordered by marks they would add.
"""
import json, re, csv, collections
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
IDX = json.load(open('/srv/libra/india/subcrawl/index.json'))
IDX2 = json.load(open('/srv/libra/india/subcrawl2/index.json')); PG2 = '/srv/libra/india/subcrawl2/pages'
CAP = '/srv/libra/india/caps'; PG = '/srv/libra/india/subcrawl/pages'
NIRF = 'https://www.nirfindia.org/Home/Parameter'

HEADS = [
 dict(id='LRA', name='Learning Resources and Access', hi='अधिगम संसाधन एवं पहुँच', dims=['D1','D2','D7'],
      nirf='TLR: Teaching, Learning and Resources', nirf_hi='टीएलआर: शिक्षण, अधिगम एवं संसाधन'),
 dict(id='RSV', name='Research Support and Visibility', hi='शोध सहायता एवं दृश्यता', dims=['D4','D5'],
      nirf='RP: Research and Professional Practice', nirf_hi='आरपी: शोध एवं व्यावसायिक अभ्यास'),
 dict(id='ILO', name='Information Literacy and Learning Outcomes', hi='सूचना साक्षरता एवं अधिगम परिणाम', dims=['D3','D8'],
      nirf='GO: Graduation Outcomes', nirf_hi='जीओ: स्नातक परिणाम'),
 dict(id='OAI', name='Outreach and Inclusivity', hi='पहुँच-विस्तार एवं समावेशिता', dims=['D6','D9'],
      nirf='OI: Outreach and Inclusivity', nirf_hi='ओआई: पहुँच-विस्तार एवं समावेशिता'),
 dict(id='TPS', name='Transparency, People and Standards', hi='पारदर्शिता, कर्मी एवं मानक', dims=['D10','D11'],
      nirf='PR: Perception (replaced by published evidence; no opinion survey)', nirf_hi='पीआर: धारणा (राय सर्वेक्षण के स्थान पर प्रकाशित साक्ष्य)'),
]
W = {d['id']: d['weight'] for d in D['core']}
for h in HEADS: h['weight'] = sum(W[x] for x in h['dims'])
assert sum(h['weight'] for h in HEADS) == 100

IND = [
 ('N1','SWAYAM, NPTEL or MOOC support','स्वयं, एनपीटीईएल या मूक सहायता','TLR-OE: Online Education',
  r'(?:librar\w*|e-?resources?|learning resources?|collections?|access|videos?).{0,90}?(?:swayam|nptel|e-?pg ?pathshala|moocs?)\b|\b(?:swayam|nptel|e-?pg ?pathshala|moocs?).{0,50}?(?:videos?|courses? (?:available|through|via)|local chapter|study cent(?:re|er)|e-?content)'),
 ('N2','Indian Knowledge System, manuscripts or rare books','भारतीय ज्ञान परंपरा, पांडुलिपियाँ या दुर्लभ पुस्तकें','TLR-MIR: Indian Knowledge System and regional languages',
  r'manuscripts? (collection|section|library|unit)|rare (books?|collections?)|palm[- ]leaf|(indian knowledge systems?|\biks\b) (collection|corner|section|books|resources)|indology (collection|section|books)'),
 ('N3','Library budget or expenditure published','पुस्तकालय बजट या व्यय प्रकाशित','TLR-FRU: Financial Resources and their Utilisation',
  r'library (budget|expenditure|grants?)\b|(total|annual) expenditure on (books|journals|library|e-?resources)|budget (allocation|allotted) (for|to) (the )?library|library fund\b|(e-?books|e-?journals|books) expenditure'),
 ('N4','Usage statistics published (footfall, circulation, e-resource use)','उपयोग आँकड़े प्रकाशित (आगंतुक, परिसंचरण, ई-संसाधन उपयोग)','GO / data transparency: verifiable outcome data',
  r'footfall|\bgate[- ]?counts?\b|(usage|circulation|download|visitors?) statistics|usage reports?|e-?resources? usage (statistics|reports?)|number of (visitors|users|books issued) (per|in|during)'),
 ('N5','Patent and IPR information service','पेटेंट एवं बौद्धिक संपदा सूचना सेवा','RP-IPR: IPR and Patents',
  r'patents? (search|databases?|information|literature)|\bderwent\b|patentscope|espacenet|questel|orbit intelligence|intellectual property (rights )?(information|resources) (service|centre|center)'),
 ('N6','Book bank or textbook support for students in need','ज़रूरतमंद विद्यार्थियों हेतु बुक बैंक या पाठ्यपुस्तक सहायता','OI-ESCS: Economically and Socially Challenged Students',
  r'book[- ]bank|text ?book (lending|bank|scheme)|sc/?st book|books? for (economically|socially) (weaker|backward)'),
]
RX = {i: re.compile(rx, re.I) for i, _, _, _, rx in IND}

def clean(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t); t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'https?://\S+', ' ', t); t = re.sub(r'[*#|\\_`>]+', ' ', t); t = re.sub(r'[\[\]()]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

pages_used = set()
for l in D['libraries']:
    k = l['key']; texts = []
    try: texts.append((l['url'], clean(open(f'{CAP}/{k}.txt', encoding='utf-8').read())))
    except FileNotFoundError: pass
    used = set(l.get('pages_read', [])[1:])
    for r in IDX.get(k, []):
        if r['final'] in used:
            try: texts.append((r['final'], clean(open(f"{PG}/{k}_{r['n']:02d}.txt", encoding='utf-8').read())))
            except FileNotFoundError: pass
    have = {u for u, _ in texts}
    for r in IDX2.get(k, []):
        if r['used'] and r['final'] in used and r['final'] not in have:
            try: texts.append((r['final'], clean(open(f"{PG2}/{k}_{r['n']:02d}.txt", encoding='utf-8').read()))); have.add(r['final'])
            except FileNotFoundError: pass
    l['nirf_ev'] = {}
    res = {}
    for iid, *_ in IND:
        res[iid] = 0
        for u, T in texts:
            m = RX[iid].search(T)
            if m:
                a, b = max(0, m.end() - 120), min(len(T), m.end() + 60)
                res[iid] = 1; l.setdefault('nirf_ev', {})[iid] = {'url': u, 'text': '… ' + T[a:b] + ' …'}; break
    l['nirf_ind'] = res; l['nirf_pages'] = len(texts)
    l['heads'] = {h['id']: round(sum(W[x] * l['dims'][x] for x in h['dims']) / h['weight'], 1) for h in HEADS}

# improvement plan: unmet checks ordered by marks gained on the final score
core = D['core']; mod = D['modules']['Academic']
gain = {i['id']: 0.75 * x['weight'] / len(x['items']) for x in core for i in x['items']}
gain.update({i['id']: 25 / len(mod) for i in mod})
dim_of = {i['id']: x['id'] for x in core for i in x['items']}
GAINS = {}
for l in D['libraries']:
    miss = [i for i in gain if not l['marks'].get(i)]
    miss.sort(key=lambda i: (-gain[i], i))
    GAINS[l['key']] = [[i, round(gain[i], 2)] for i in miss]

# prevalence for the parameters page
groups = D['type_order'] if isinstance(D.get('type_order'), list) else sorted({l['type'] for l in D['libraries']})
prev = {}
for iid, *_ in IND:
    prev[iid] = {'All': round(sum(l['nirf_ind'][iid] for l in D['libraries']) / len(D['libraries']), 3)}
    for g in groups:
        L = [l for l in D['libraries'] if l['type'] == g]
        if L: prev[iid][g] = round(sum(x['nirf_ind'][iid] for x in L) / len(L), 3)
D['heads'] = HEADS
D['nirf_ind_def'] = [dict(id=i, label=a, hi=b, nirf=c, rx=rx, prevalence=prev[i]) for i, a, b, c, rx in IND]
D['nirf_source'] = {'url': NIRF, 'checked': '2026-12-24',
    'note': 'NIRF parameters (Overall): TLR, RP, GO, OI, PR, with sub-parameters SS, FSR, FQE, FRU, OE, MIR; PU, QP, IPR, FPPP, PSDGs; GUE, GPHD; RD, WD, ESCS, PCS; PR (peer perception survey).'}
D['framework']['params_added'] = '2026-12-24'
D['nirf_not_adopted'] = [
 ['PR Perception survey','Opinion surveys reward reputation and size, not service; LIBRA uses only published evidence. The LibQUAL+ style survey stays separate and unranked.'],
 ['SS Student strength, FSR Faculty-student ratio, FQE Faculty qualification','These measure the institution, not its library.'],
 ['FRU Expenditure per student','Not published in the same way by every library; disclosure of a library budget is reported instead (N3).'],
 ['PU, QP Publications and citations','These measure faculty output. LIBRA keeps the library role: repository, researcher profiles and research metrics support (D4, D5).'],
 ['PSDGs SDG publications','Tested as a text rule; most matches were institution menus or publication titles, so it was not adopted.'],
 ['NIRF or NAAC data reporting by the library','Tested as a text rule; most matches were institution-wide NAAC menus, so it was not adopted.'],
 ['GUE, GPHD Examination and PhD outcomes','Institution outcomes; the library part (Shodhganga thesis support) is already check RS6.'],
 ['PCS Facilities for physically challenged students','Already measured by check X1 (accessibility and assistive technology).'],
 ['RD, WD Region and women diversity','Student body measures; not a library service.']]
json.dump(D, open('/srv/libra/glpir-site/data/libra.json', 'w'), ensure_ascii=False, separators=(',', ':'))

out = '/srv/libra/glpir-site/data/downloads'
with open(f'{out}/nirf_linked_indicators.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['library_id', 'institution', 'library', 'peer_group', 'state'] + [f'{i} {a}' for i, a, *_ in IND] + ['evidence (indicator: page | text)'])
    for l in D['libraries']:
        ev = ' || '.join(f"{i}: {v['url']} | {v['text']}" for i, v in l.get('nirf_ev', {}).items())
        w.writerow([l['key'], l['name'], l.get('library', ''), l['type'], l['state']] + [l['nirf_ind'][i] for i, *_ in IND] + [ev])
LAB = {i['id']: i['label'] for x in core for i in x['items']}; LAB.update({i['id']: i['label'] for i in mod})
with open(f'{out}/parameter_heads_and_improvement_plan.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['library_id', 'institution', 'peer_group', 'score'] + [f"{h['id']} {h['name']} (weight {h['weight']})" for h in HEADS] + ['unmet checks, largest gain first (check | marks added)'])
    for l in D['libraries']:
        w.writerow([l['key'], l['name'], l['type'], l['TSC']] + [l['heads'][h['id']] for h in HEADS] + ['; '.join(f'{i} {LAB[i]} | +{g}' for i, g in GAINS[l['key']])])
for i, a, *_ in IND: print(i, a, prev[i]['All'], sum(l['nirf_ind'][i] for l in D['libraries']))
print('heads', [(h['id'], h['weight']) for h in HEADS]); print('ex', D['libraries'][0]['heads'], GAINS[D['libraries'][0]['key']][:4])
