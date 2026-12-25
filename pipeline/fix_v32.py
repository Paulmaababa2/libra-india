"""LIBRA India v3.2, applied after build_libra.py and fix_v31.py.
1 records the second check of every website that was not reachable on 23 December 2026;
2 logs each website address that was replaced because the address on the official list no longer answers;
3 sets the framework version to 3.2 (new dimension D11 Library staff and expertise)."""
import json,collections
SITE='/srv/libra/glpir-site/data/libra.json'
d=json.load(open(SITE)); C={x['id']:x for x in json.load(open('/srv/libra/india/crawl_merged.json'))}
RR={x['id']:x for x in json.load(open('/srv/libra/india/recrawl/recheck_register.json'))}
d['framework']['version']='3.2'
F=json.load(open('/srv/libra/verify/framework_v3.json'))
d['framework']['changes_from_3_1']=F['changes_from_3_1']
OLD='Website not reachable on capture date'; NEW='Website not reachable on repeated checks (23 Dec 2026)'
for r in d['register']:
    x=RR.get(r['id'])
    if not x: continue
    r['first_check']=x['first']; r['second_check']=x['recheck']
    if r['status']==OLD: r['status']=NEW
    c=C[r['id']]
    if c.get('listed_website'):
        r['listed_website']=c['listed_website']; r['website']=c['website']
    r['recheck_result']={'captured':'Library page found on second check','library_page_not_found':'Homepage reached on second check; no library page found','homepage_unreachable':'Still not reachable'}[x['result']]
    if x['note']: r['recheck_note']=x['note']
d['coverage']=dict(collections.Counter(r['status'] for r in d['register']))
d['checks']=[[NEW if c[0]==OLD else c[0],*c[1:]] for c in d['checks']]
corr=[c for c in d['data_corrections'] if c[2]!='Website address']
for r in d['register']:
    if r.get('listed_website'):
        c=C[r['id']]
        corr.append([r['id'],r['name'],'Website address',r['listed_website'],r['website'],
          'Address on the official list did not answer on repeated checks on 23 Dec 2026; current address taken from '+(c.get('website_source') or 'the institution')+' and confirmed by the institution name on the page reached'])
d['data_corrections']=corr
s=dict((k,v) for k,v in d['stats']); 
d['recheck']=dict(checked=len(RR),found=sum(x['result']=='captured' for x in RR.values()),homepage_only=sum(x['result']=='library_page_not_found' for x in RR.values()),
                  still_unreachable=sum(x['result']=='homepage_unreachable' for x in RR.values()),first='2026-12-23 20:12 to 21:40 UTC',second='2026-12-23 23:18 to 23:58 UTC',
                  website_updated=sum(1 for r in d['register'] if r.get('listed_website')))
import os
if os.path.exists('/srv/libra/india/insights.json'): d['insights']=json.load(open('/srv/libra/india/insights.json'))
# v3.2.1: peer-group summaries rounded half up, as the portal displays them
from decimal import Decimal, ROUND_HALF_UP
import statistics as _st
def _hu(x):
    v=round(float(x)*10,6)  # remove binary noise, e.g. 32.549999 -> 325.5
    return float(Decimal(str(v)).quantize(Decimal('1'),rounding=ROUND_HALF_UP))/10
for t in d['type_summary']:
    g=[l for l in d['libraries'] if l['type']==t['type']]
    t['mean_CSI']=_hu(_st.mean(l['CSI'] for l in g)); t['mean_TMI']=_hu(_st.mean(l['TMI'] for l in g))
    t['mean_TSC']=_hu(_st.mean(l['TSC'] for l in g)); t['median_TSC']=_hu(_st.median(l['TSC'] for l in g)); t['max_TSC']=max(l['TSC'] for l in g)
json.dump(d,open(SITE,'w'),ensure_ascii=False,separators=(',',':'))
print(d['recheck']); print(collections.Counter(c[2] for c in corr)); print(d['coverage'])
