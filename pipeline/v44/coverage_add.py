# Data revision 4.0.2: register coverage check of 24 Dec 2026.
# Adds two functioning AIIMS that are missing from the source table, records why
# other groups are not on the register, and logs every change in data_corrections.
import json, collections, re, shutil, os
P = '/srv/libra/glpir-site/data/libra.json'
os.makedirs('/srv/libra/india/v44/bak4', exist_ok=True)
shutil.copy(P, '/srv/libra/india/v44/bak4/libra_pre402.json')
D = json.load(open(P))
R = D['register']; RI = {r['id']: r for r in R}; C = D['data_corrections']
assert 'in0762' not in RI and 'in0763' not in RI
S_COV = 'Verification pending: added in the coverage check (24 Dec 2026), library not yet assessed'
SRC = ('Official institution website, read 2026-12-24; listed in the AIIMS navigation box of Wikipedia, '
       'Institutes of National Importance, but not in its table of institutes; PMSSY status from PIB, 19 Dec 2023')
NEW = [
    ('in0762', 'All India Institute of Medical Sciences, Rewari', 'Haryana', 'https://aiimsrewari.edu.in/',
     {'lat': 28.1957, 'lon': 76.6165, 'geo_src': 'Town-level: Rewari (OpenStreetMap)', 'approx': True},
     'aiimsrewari.edu.in answered HTTP 200 on 24 Dec 2026 (OPD services, Executive Director, notices dated 2026). '
     'Campus at Majra; the OpenStreetMap result for Majra fell in Rajasthan, so the Rewari town position is used. '
     'Secondary reports (March 2026) state that the Ministry of Health approved 50 MBBS seats from 2026-27; not yet checked against an official notice'),
    ('in0763', 'All India Institute of Medical Sciences, Awantipora', 'Jammu and Kashmir', 'https://aiimsawantipora.edu.in/',
     {'lat': 33.9399, 'lon': 75.0252, 'geo_src': 'OpenStreetMap: AIIMS Awantipora, Awantipora, Pulwama, Jammu and Kashmir, India'},
     'aiimsawantipora.edu.in answered HTTP 200 on 24 Dec 2026 (OPD and IPD services, AIIMS Act listed, last updated 4 Nov 2026). '
     'The site links a Central Library page (/central-library/), which has not yet been read to the same depth as other libraries'),
]
for nid, name, state, web, geo, note in NEW:
    rec = {'id': nid, 'name': name, 'state': state, 'type': 'Medical institutes', 'funding': 'Central Government',
           'website': web, 'geo': geo, 'library_url': '', 'status': S_COV, 'checked': '2026-12-24T21:45:00Z',
           'source': SRC, 'recheck_note': note, 'verification': 'Verification pending'}
    R.append(rec)
    C.append([nid, name, 'Register', 'not listed', 'added',
              'Found in the register coverage check of 24 Dec 2026: a functioning AIIMS with an official website, '
              'absent from the source table of Institutes of National Importance'])
assert len({r['id'] for r in R}) == len(R)

D['coverage_scope'] = {
    'checked': '2026-12-24',
    'lists': [
        ['UGC university details, Central Universities', 'https://www.ugc.gov.in/universitydetails/university', 57, 57,
         'Fetched again on 24 Dec 2026; identical to the 23 Dec copy', '24 दिसंबर 2026 को पुनः लिया गया; 23 दिसंबर की प्रति के समान'],
        ['UGC university details, State Universities', 'https://www.ugc.gov.in/universitydetails/university', 523, 523,
         'Fetched again on 24 Dec 2026; identical to the 23 Dec copy', '24 दिसंबर 2026 को पुनः लिया गया; 23 दिसंबर की प्रति के समान'],
        ['Institutes of National Importance (table following the Ministry of Education list)', 'https://en.wikipedia.org/wiki/Institutes_of_National_Importance', 173, 172,
         'Last edited 14 Nov 2026. Ten rows are Central universities already listed; one non-academic body removed',
         'अंतिम संपादन 14 नवंबर 2026। दस पंक्तियाँ केंद्रीय विश्वविद्यालय हैं जो पहले से सूचीबद्ध हैं; एक गैर-शैक्षणिक संस्था हटाई गई'],
    ],
    'not_included': [
        ['Private universities', 'निजी विश्वविद्यालय', 561,
         'Outside scope: LIBRA India covers government (central and state) institutions only.',
         'दायरे से बाहर: LIBRA India केवल सरकारी (केंद्र और राज्य) संस्थानों को शामिल करता है।'],
        ['Deemed-to-be universities', 'मानद (डीम्ड) विश्वविद्यालय', 166,
         'Not included, apart from IISc. The UGC list mixes government-funded and private deemed universities and does not state the funding of each, so including them would need a separate, documented funding check for every one.',
         'IISc को छोड़कर शामिल नहीं। UGC सूची में सरकारी और निजी मानद विश्वविद्यालय साथ हैं और प्रत्येक का वित्तपोषण नहीं बताया गया, इसलिए इन्हें जोड़ने के लिए हर एक की अलग, प्रलेखित वित्तपोषण जाँच आवश्यक होगी।'],
        ['Colleges affiliated to universities', 'विश्वविद्यालयों से संबद्ध महाविद्यालय', None,
         'Not included: the register is at university and institute level; college libraries are not ranked.',
         'शामिल नहीं: रजिस्टर विश्वविद्यालय और संस्थान स्तर पर है; महाविद्यालय पुस्तकालयों की रैंकिंग नहीं की जाती।'],
        ['Public, national and special library bodies', 'सार्वजनिक, राष्ट्रीय और विशेष पुस्तकालय निकाय', None,
         'Removed in release 3.4, when LIBRA India was limited to academic libraries.',
         'रिलीज़ 3.4 में हटाए गए, जब LIBRA India को केवल शैक्षणिक पुस्तकालयों तक सीमित किया गया।'],
        ['India International Arbitration Centre', 'भारत अंतरराष्ट्रीय मध्यस्थता केंद्र', 1,
         'Removed in revision 4.0.1: an arbitral body, not an academic institution.',
         'संशोधन 4.0.1 में हटाया गया: यह मध्यस्थता संस्था है, शैक्षणिक संस्थान नहीं।'],
    ],
    'watch': [
        ['All India Institute of Medical Sciences, Darbhanga', 'Bihar',
         'Not added. No official website answered on 24 Dec 2026, and the last official status found (PIB, 19 Dec 2023) is that encumbrance-free land had not been handed over. It will be added once an official source shows the institute functioning.',
         'नहीं जोड़ा गया। 24 दिसंबर 2026 को कोई आधिकारिक वेबसाइट उपलब्ध नहीं थी, और मिली अंतिम आधिकारिक स्थिति (PIB, 19 दिसंबर 2023) के अनुसार भार-मुक्त भूमि नहीं सौंपी गई थी। किसी आधिकारिक स्रोत से संस्थान के कार्यरत होने की पुष्टि होने पर जोड़ा जाएगा।',
         'https://www.pib.gov.in/PressReleasePage.aspx?PRID=1988387'],
    ],
    'added': ['in0762', 'in0763'],
}

# recompute coverage, type counts and stats exactly as in revision 4.0.1
D['coverage'] = dict(collections.Counter(r['status'] for r in R))
lc = collections.Counter(r['type'] for r in R)
for t in D['type_summary']: t['listed'] = lc[t['type']]
new = []
for s in D['stats']:
    m = re.match(r'(\w+ \w+) scored \(of \d+ listed\)', s[0])
    if s[0] == 'Government institutions listed': s = [s[0], len(R)]
    elif m: s = [f"{m.group(1)} scored (of {lc[m.group(1)]} listed)", s[1]]
    new.append(s)
D['stats'] = new
D['revision'] = {'id': '4.0.2', 'date': '2026-12-24',
                 'note': 'Register coverage check against the UGC and Institutes of National Importance lists: two functioning AIIMS added (Rewari, Awantipora) as "Verification pending"; reasons recorded for every group not on the register. Earlier 4.0.1 audit corrections retained. Scores and ranks are unchanged.',
                 'corrections_added': len(C) - 56, 'previous': '4.0.1'}
json.dump(D, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print('register', len(R), 'corrections', len(C), 'added', len(C) - 56)
print(D['coverage'].get(S_COV), dict(lc)['Medical institutes'], collections.Counter(r['verification'] for r in R))
