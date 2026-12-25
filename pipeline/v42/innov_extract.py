"""LIBRA India 4.1: Innovation and emerging practices layer.

Reads only the pages already captured for each scored library (the 'Pages read' list and the
library PDFs read in release 4.0). For each tracked service it records every mention, the
verbatim excerpt, the page URL and its retrieval time, a stage (planned, experimental,
operational, integrated, impact demonstrated) set by explicit wording in the excerpt, and any
year that the source ties to an implementation verb. Nothing is inferred from absence.
Scores, ranks and checks are not touched. Output: site/data/innov/<key>.json and _summary.json.
"""
import json, os, re, sys, collections, datetime
sys.path.insert(0, os.path.dirname(__file__))
from corpus import pages, D, norm

OUT = '/srv/libra/glpir-site/data/innov'
RUN = '2026-12-24'

# ---- lexicon: equivalent wording for the same service (case-insensitive, JS-compatible) ----
AREAS = [
 ('access', 'Access and discovery', 'अभिगम एवं खोज'),
 ('self', 'Self-service and user support', 'स्व-सेवा एवं उपयोगकर्ता सहायता'),
 ('research', 'Research support technology', 'शोध सहायता प्रौद्योगिकी'),
 ('open', 'Digital and open scholarship', 'डिजिटल एवं मुक्त विद्वत्ता'),
 ('space', 'Learning spaces and making', 'अधिगम स्थान एवं निर्माण'),
 ('incl', 'Inclusion and AI', 'समावेशन एवं कृत्रिम बुद्धि'),
]
S = [
 # id, area, label en, label hi, pattern, related LIBRA checks
 ('remote', 'access', 'Remote access to e-resources', 'ई-संसाधनों तक दूरस्थ पहुँच',
  r'remote ?access|remotexs|knimbus|ezproxy|openathens|shibboleth|\binfed\b(?= ?(remote|access|login|\(|:|-? ?inflibnet))|myloft|off[- ]campus access|access (from|at) (home|anywhere)', ['A2']),
 ('discovery', 'access', 'Single-search discovery service', 'एकल-खोज डिस्कवरी सेवा',
  r'discovery (service|tool|platform|portal|layer|interface)|single[- ]window search|ebsco discovery|\bsummon\b|primo|federated search|one[- ]search', []),
 ('onos', 'access', 'One Nation One Subscription access', 'वन नेशन वन सब्सक्रिप्शन पहुँच',
  r'one nation,? one subscription|\bonos\b', []),
 ('app', 'access', 'Library mobile app or mobile catalogue', 'पुस्तकालय मोबाइल ऐप या मोबाइल कैटलॉग',
  r'library (mobile )?app\b|\bm-?opac\b|mobile opac|(mobile|android|ios) app\b', ['I5']),
 ('rfid', 'self', 'RFID and self-service circulation', 'RFID एवं स्व-सेवा परिसंचरण',
  r'\brfid\b|self[- ]?(check|issue|return)|self[- ]service (kiosk|station|machine)|book ?drop|automated (book )?return', []),
 ('chat', 'self', 'Chat, chatbot or virtual enquiry', 'चैट, चैटबॉट या आभासी पूछताछ',
  r'chat ?bot|virtual (reference )?assistant|live chat|ask (a|the|our) librarian|ask a question|tawk\.to|libchat|whatsapp (enquir|help|service|support)', ['I1']),
 ('hours', 'self', 'Round-the-clock or extended reading access', 'चौबीसों घंटे या विस्तारित पठन सुविधा',
  r'24 ?[x×*] ?7|24 hours? (reading|open|access)|round[- ]the[- ]clock|open (till|until) (midnight|[1-3] ?am)', []),
 ('repo', 'research', 'Institutional repository', 'संस्थागत रिपॉज़िटरी',
  r'institutional (digital )?repository|\bdspace\b|\be-?prints\b|digital repository|knowledge repository|open access repository', ['R1']),
 ('rdm', 'research', 'Research data management', 'शोध डेटा प्रबंधन',
  r'research data management|\brdm\b|data repository|dataverse|data management plan|\bzenodo\b', []),
 ('profiles', 'research', 'Researcher profiles and identifiers', 'शोधकर्ता प्रोफ़ाइल एवं पहचानकर्ता',
  r'\birins\b|\bvidwan\b|\borcid\b|research information (management )?system|expert database', []),
 ('analytics', 'research', 'Bibliometric and research analytics service', 'ग्रंथमितीय एवं शोध विश्लेषण सेवा',
  r'bibliometric|scientometric|\bscival\b|\bincites\b|research analytics|citation analysis|research (impact|performance) (analysis|report)', []),
 ('digitise', 'open', 'Digitisation and digital heritage', 'डिजिटलीकरण एवं डिजिटल धरोहर',
  r'digiti[sz](ation|ed|ing)|digital archive|rare (books?|manuscripts?) (collection|digit)|manuscripts? (digit|library|collection)|heritage collection', ['I4']),
 ('oapub', 'open', 'Open-access publishing support', 'मुक्त-अभिगम प्रकाशन सहायता',
  r'transformative (agreement|deal)|read (and|&) publish|article processing charge|\bapc\b|open access publishing|journal hosting|open journal systems|\bojs\b', []),
 ('etd', 'open', 'Electronic theses deposit (Shodhganga)', 'इलेक्ट्रॉनिक शोध-प्रबंध जमा (शोधगंगा)',
  r'shodh ?ganga|electronic thes[ie]s|\betds?\b', []),
 ('maker', 'space', 'Makerspace, innovation lab or 3D printing', 'मेकरस्पेस, नवाचार प्रयोगशाला या 3D प्रिंटिंग',
  r'maker ?space|fab ?lab|3d print|innovation lab|tinkering (lab|space)|ideation (lab|space)', ['I6']),
 ('media', 'space', 'Media studio or e-content recording', 'मीडिया स्टूडियो या ई-सामग्री रिकॉर्डिंग',
  r'media (studio|lab)|recording studio|podcast|lecture capture|e-?content (studio|development centre|recording)|video studio', ['I6']),
 ('commons', 'space', 'Learning commons and collaborative spaces', 'लर्निंग कॉमन्स एवं सहयोगी स्थान',
  r'learning commons|information commons|collaborative (learning )?(space|zone|area)|discussion rooms?|group study (rooms?|area)|research carrels?', ['I6']),
 ('tour', 'space', 'Virtual tour', 'वर्चुअल टूर',
  r'virtual tour|360 ?(°|degree|deg)? ?(tour|view)', ['I6']),
 ('assist', 'incl', 'Assistive technology for print-disabled users', 'दृष्टिबाधित एवं प्रिंट-विकलांग उपयोगकर्ताओं हेतु सहायक तकनीक',
  r'assistive technolog|visually (impaired|challenged)|divyang|\bbraille\b|screen[- ]reader|\bjaws\b|\bnvda\b|kurzweil|talking books?|sugamya|daisy (books?|format|player)|print[- ]disabled', []),
 ('ai', 'incl', 'AI tools and AI literacy', 'कृत्रिम बुद्धि उपकरण एवं AI साक्षरता',
  r'artificial intelligence|generative ai|\bai[- ](powered|tools?|based|literacy|assistant|enabled|driven)|chat ?gpt|\bscite(\.ai)?\b|\belicit\b|consensus\.app|research ?rabbit|scopus ai|\bcopilot\b|perplexity|scholarcy|iris\.ai', ['I2']),
]
STAGES = [
 ('planned', 'Planned', 'नियोजित'),
 ('experimental', 'Experimental', 'प्रायोगिक'),
 ('operational', 'Operational', 'संचालित'),
 ('integrated', 'Integrated', 'एकीकृत'),
 ('impact', 'Impact demonstrated', 'प्रभाव प्रदर्शित'),
]
CUE = {
 'planned': r'^\s*to (develop|create|establish|make|set up|introduce|implement)\b|^(objectives?|goals?)\b|:\s*to (create|establish|develop|make|set up|introduce)\b|\bto make an?\b|will (soon )?be (soon )?(fully )?(automated|introduced|implemented|installed|launched|started)|\bwill soon\b|in (the )?near future|future plans?\b|strives to|aims? to (introduce|install|set up|implement)|will be (introduced|launched|implemented|started|installed|set up|made available|extended)|is being (implemented|installed|set up|developed)|\bproposed\b|plann(ing|ed) to (introduce|launch|implement|install|set up|start|develop)|plans? to (introduce|launch|implement|install|set up|start|develop)|in the pipeline|coming soon|under (implementation|development|installation)|to be (launched|introduced|installed|implemented)|(tender|quotation|bid|expression of interest|request for proposal)s? (notice )?(is |are )?(invited )?(for|of)\b',
 'experimental': r'\bpilot (project|basis|phase|service|study)\b|on (a )?(pilot|trial) basis|trial (period|version) (of|for)|\bbeta version\b|\bexperimental (basis|service|phase)\b|testing phase',
 'integrated': r'integrated (with|into)|integration (with|of)|single sign[- ]on|\bsso\b|\bldap\b|(linked|connected) (with|to) (the )?(opac|koha|lms|erp|catalogue|institute)|through (the )?(institute|institutional|campus|erp) (login|id|e-?mail|credentials|network|account)|(using|with) (your |their )?(institute|institutional|campus|official|college|university) (login|id|e-?mail|credentials|account)',
 'impact': r'\b\d[\d,]*\+?\s+(users|downloads|visits|visitors|queries|enquiries|participants|attendees|searches|registrations|beneficiaries|full[- ]text downloads|items (deposited|uploaded)|theses (uploaded|deposited)|documents (uploaded|deposited)|records (uploaded|deposited))\b(?! ?licen[cs]e)|(usage|use|downloads?|footfall|visits) (has |have )?(increased|grew|rose) (by|from|to) \d|\d+(\.\d+)? ?% (increase|growth|rise)',
}
NEG = r'(\bi am interested|interests? include|research interests?|areas? of (interest|speciali[sz]ation)|\b(he|she) believes|not (yet )?(available|provided|functional|working|operational)|no such facility|discontinued|unavailable|under maintenance|temporarily (closed|suspended)|\brecruitment\b|\bvacancy\b)'
YEAR_VERB = r'(introduced|launched|inaugurated|started|installed|implemented|commenced|initiated|set up|began|subscribed|established|organi[sz]ed|conducted|held|since|w\.?\s?e\.?\s?f\.?)'
CITE = r'this (paper|study|article)|\bwe (propose|present|analy[sz]e)|articles based on|\bvol\.|\bet al\b|\(\d{4}\)|\btransactions on\b|proceedings of|\bdoi\b|\d+\(\d+\)|\bpp\. ?\d'
EXTDESC = r'\bit is (a|an|the)\b|\b(is|was) (a|an|the) (online|digital|open|national|premier|multi|free|web)|\brun by\b|\bmanaged by\b|\bdeveloped by\b|\bmaintained by\b|\binitiative of\b|\bis the premier\b|privacy policy|terms of use|software (serves|is)|shares some feature'
TRAIN = r'hands-on|workshop on|training (programme|course)s? on|course on|participants'
NATIONAL = ['onos', 'etd', 'profiles']
IMPACT_EXCL = r'caters? to|\bserv(es|ing)\b|registered members|strength of|accommodat|seating|capacity|at a time|total visitors|visitors? count|visits \(24|hit counter|page views|this month'
EXCL = {'discovery': r'national digital library|ndl india|\bndli\b',
        'assist': r'skip to (main )?content|navigate directly|accessibility statement|this (website|site|portal)',
        'ai': r'department|departments|school of|centre for|b\.? ?tech|m\.? ?tech|minor in|degree',
        'hours': r'wi-?fi|internet|\blan\b|channel|\bdth\b|swayam ?prabha|television|opac|e-?resources?|remote|off-campus|online',
        'digitise': r'jstor|back volumes|provides full-text',
        'repo': r'dspace@(mit|cambridge)|emory|harvard|caltech|open access theses repositories|library science (concepts|course)|curriculum|syllabus|semester|regulations?,? (19|20)\d\d|amendment|assigned to the inflibnet|gazette',
        'maker': r'\bvol\.|journal of|\bdoi\b|et al|certificate course|technician|application for',
        'media': r'is a (web-based )?(platform|database)|provides access to|entrepreneurship', 'mooc': r'\bswayam prabha\b(?!.*\bswayam\b(?! prabha))'}
LIBCTX = r'librar|\bkrc\b|knowledge (resource|centre|center)|learning resource|resource cent|reading|e-?resources?|opac|catalogue|circulation|\bbooks?\b|borrow|loan|patrons?|readers?|theses|repositor|journals?|database|granth'
LIBURL = r'lib|krc|granth|knowledge|clib'
RECENT_VERB = r'(introduced|launched|inaugurated|started|installed|implemented|commenced|initiated|set up|began|subscribed|established)'

def clean(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)              # images
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)          # link text only
    t = re.sub(r'https?://\S+', ' ', t)                      # bare urls (years in paths)
    t = re.sub(r'[#*_`>|]+', ' ', t)
    return re.sub(r'\s+', ' ', t)

def window(t, a, b, w=170):
    s = max(0, a - w); e = min(len(t), b + w)
    while s > 0 and t[s-1] not in ' .;': s -= 1
    while e < len(t) and t[e] not in ' .;': e += 1
    return s, e

FW = re.compile(r'\b(the|of|and|to|is|are|was|were|for|with|in|by|on|from|has|have|can|be|this|which|its|their|through|at|an|a)\b', re.I)
def sentence(t, a, b):
    s = a
    while s > 0 and a - s < 320 and not (t[s-1] in '.!?;' and t[s:s+1] == ' '): s -= 1
    e = b
    while e < len(t) and e - b < 320 and not (t[e] in '.!?;' and t[e+1:e+2] in (' ', '')): e += 1
    return t[s:e+1].strip()
def is_prose(x):
    w = re.findall(r"[A-Za-z][A-Za-z'-]*", x)
    return len(w) >= 6 and len(FW.findall(x)) / len(w) >= 0.12
def stage_of(x):
    if not is_prose(x): return 'operational'
    for k in ('impact', 'integrated', 'planned', 'experimental'):
        if k == 'impact' and re.search(IMPACT_EXCL, x, re.I): continue
        if re.search(CUE[k], x, re.I): return k
    return 'operational'

ORD = {s[0]: i for i, s in enumerate(STAGES)}

def years(x):
    out = []
    for m in re.finditer(r'\b(19[9]\d|20[0-2]\d)\b', x):
        y = int(m.group(1))
        if y > 2026: continue
        near = x[max(0, m.start()-70): m.end()+70]
        v = re.search(YEAR_VERB, near, re.I)
        if v: out.append((y, bool(re.search(RECENT_VERB, near, re.I)), v.group(1).lower()))
    return out

SUM = {'run': RUN, 'libctx': LIBCTX, 'liburl': LIBURL, 'impact_excl': IMPACT_EXCL, 'excl': EXCL, 'areas': AREAS, 'stages': STAGES,
       'services': [{'id': s[0], 'area': s[1], 'en': s[2], 'hi': s[3], 'rx': s[4], 'checks': s[5], 'national': s[0] in NATIONAL} for s in S], 'cite': CITE, 'extdesc': EXTDESC, 'train': TRAIN,
       'cues': CUE, 'neg': NEG, 'year_verb': YEAR_VERB, 'recent_verb': RECENT_VERB, 'lib': {}}
os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
LIBS = {L['key']: L for L in D['libraries']}
for k, L in LIBS.items():
    pr = {norm(u) for u in (L.get('pages_read') or [L['url']])}
    plist = [p for p in pages.get(k, []) if norm(p['url']) in pr or p['kind'].startswith('library document')]
    svc = {}
    for p in plist:
        t = clean(p['text'])
        for sid, area, en, hi, rx, chk in S:
            seen = set()
            for m in re.finditer(rx, t, re.I):
                a, b = window(t, m.start(), m.end())
                ex = t[a:b].strip()
                key = ex[:80]
                if key in seen: continue
                seen.add(key)
                sen = sentence(t, m.start(), m.end())
                if re.search(NEG, sen, re.I): continue
                if sid in EXCL and re.search(EXCL[sid], sen, re.I): continue
                if re.search(CITE, sen, re.I): continue
                if sid in ('ai', 'maker', 'media') and not re.search(LIBCTX, sen, re.I): continue
                if sid == 'ai' and re.search(r'conference|symposium|call for papers|\bic-', sen, re.I) and not re.search(r'workshop|training|session|literacy', sen, re.I): continue
                if sid not in NATIONAL and re.search(EXTDESC, sen, re.I): continue
                if sid in ('repo', 'rfid', 'app', 'discovery', 'digitise') and re.search(TRAIN, sen, re.I): continue
                near = t[max(0, m.start()-170): m.end()+170]
                if not (re.search(LIBCTX, sen, re.I) or (is_prose(sen) and re.search(LIBURL, p['url'], re.I)) or re.search(LIBCTX, near, re.I) and re.search(LIBURL, p['url'], re.I)): continue
                if len(sen) > 420:
                    c = m.start() - t.find(sen) if t.find(sen) >= 0 else 0
                    a2 = max(0, c - 200); sen_show = sen[a2:a2 + 420]
                else: sen_show = sen
                ex = ('… ' if not sen_show.startswith(sen[:20]) else '') + sen_show.strip()
                prose = is_prose(sen)
                st = stage_of(sen)
                ti = sen.lower().find(m.group(0).lower()); loc = sen[max(0, ti-150): ti+len(m.group(0))+150] if ti >= 0 else sen
                ys = years(loc) if prose else []
                svc.setdefault(sid, []).append({'stage': st, 'text': ex[:420], 'term': m.group(0), 'url': p['url'],
                                                'utc': p['utc'], 'kind': p['kind'], 'years': ys, 'ctx': 'prose' if prose else 'link'})
    rec = {'key': k, 'pages': [{'url': p['url'], 'utc': p['utc'], 'kind': p['kind']} for p in plist], 'services': {}, 'timeline': []}
    for sid, ms in svc.items():
        ms.sort(key=lambda m: (-ORD[m['stage']], m['ctx'] != 'prose', -len(m['years'])))
        top = max(ORD[m['stage']] for m in ms)
        # stage is the highest explicit stage; a service with operational evidence is never reduced by a plan
        rec['services'][sid] = {'stage': STAGES[top][0], 'n': len(ms), 'pages': len({m['url'] for m in ms}), 'prose': sum(1 for m in ms if m['ctx'] == 'prose'),
                                'terms': sorted({m['term'].lower() for m in ms})[:8],
                                'ev': [{x: m[x] for x in ('stage', 'text', 'url', 'utc', 'kind', 'ctx', 'term')} for m in ms[:4]]}
        for m in ms:
            for y, recent, verb in m['years']:
                rec['timeline'].append({'y': y, 'sid': sid, 'verb': verb, 'recent': recent and y >= 2024,
                                        'text': m['text'][:300], 'url': m['url'], 'utc': m['utc'], 'stage': m['stage']})
    # dedupe timeline
    tl, seen = [], set()
    for e in sorted(rec['timeline'], key=lambda e: (-e['y'], e['sid'])):
        kk = (e['y'], e['sid'], e['text'][:60])
        if kk in seen: continue
        seen.add(kk); tl.append(e)
    rec['timeline'] = tl[:40]
    utcs = [p['utc'] for p in plist if p['utc']]
    rec['retrieved_first'] = min(utcs) if utcs else ''
    rec['retrieved_last'] = max(utcs) if utcs else ''
    rec['extracted'] = RUN
    json.dump(rec, open(f'{OUT}/{k}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    SUM['lib'][k] = {sid: v['stage'][0:3] for sid, v in rec['services'].items()}
# ---- hand checks (spot sample 4, 24 Dec 2026) applied to the first evidence item ----
HAND = json.load(open(os.path.join(os.path.dirname(__file__), 'hand_checks.json')))
nh = 0
for k in LIBS:
    fp = f'{OUT}/{k}.json'; rec = json.load(open(fp)); ch = False
    for sid, v in rec['services'].items():
        for e in v['ev']:
            j = HAND.get(f"{k}|{sid}")
            if j and e['text'][:60] == j['t']:
                e['hand'] = j['v']; ch = True; nh += 1
    if ch: json.dump(rec, open(fp, 'w'), ensure_ascii=False, separators=(',', ':'))
print('hand-checked items applied', nh)
# peer statistics by peer group, counting only operational or higher
peer = collections.defaultdict(lambda: collections.Counter()); n = collections.Counter()
for k, L in LIBS.items():
    n[L['type']] += 1
    for sid, st in SUM['lib'][k].items():
        if st not in ('pla', 'exp'): peer[L['type']][sid] += 1
SUM['peer'] = {t: {'n': n[t], 'seen': dict(peer[t])} for t in n}
SUM['n_libs'] = len(LIBS)
json.dump(SUM, open(f'{OUT}/_summary.json', 'w'), ensure_ascii=False, separators=(',', ':'))
tot = collections.Counter(); stc = collections.Counter()
for k in SUM['lib']:
    for sid, st in SUM['lib'][k].items(): tot[sid] += 1; stc[st] += 1
print('libraries', len(LIBS), 'files', len(os.listdir(OUT)))
print('service-library pairs', sum(tot.values()), dict(stc))
for s in S: print(f"{s[0]:10s} {tot[s[0]]:4d}")
print('size KB', round(sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)) / 1024))
