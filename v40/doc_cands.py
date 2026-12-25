import json,re,sys
sys.path.insert(0,'/srv/libra/india/v38'); from texts import *
from urllib.parse import urldefrag
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); EXT=json.load(open('/srv/libra/india/v38/ext/index.json'))
LINK=re.compile(r'\[([^\]]{0,120})\]\((https?://[^)\s]+\.pdf)(?:\?[^)\s]*)?\)',re.I)
KW=re.compile(r'hand ?book|annual report|report|best practi|polic|charter|staff|team|committee|brochure|prospectus|at a glance|profile|statistic|newsletter|guide ?line|rules|regulation|manual|information booklet|citizen|service standard|collection development',re.I)
NOT=re.compile(r'question|syllabus|thesis guide|form\b|application|tender|quotation|notice|circular|invoice|admit|result|timetable|calendar|fee',re.I)
out={}; tot=0
for l in D['libraries']:
    T=load(l,EXT); seen=set(); c=[]
    for u,t,_,kd in T:
        for m in LINK.finditer(t):
            a,h=m.group(1).strip(),urldefrag(m.group(2))[0]
            fn=h.rsplit('/',1)[-1]; lab=a+' '+fn
            k=h.lower().replace('http://','https://')
            if k in seen or fn.lower() in {x.rsplit('/',1)[-1].lower() for x in seen}: continue
            if not KW.search(lab) or NOT.search(lab): continue
            if not (scope_ok(h,l,a) or (kd in ('library_home','portal') and scope_ok(h,{'url':u},a))): continue
            seen.add(k); c.append(dict(url=h,anchor=re.sub(r'\s+',' ',a)[:80]))
    out[l['key']]=c[:3]; tot+=len(c[:3])
json.dump(out,open('docs/cands.json','w'),indent=0)
print('with docs',sum(1 for v in out.values() if v),'total',tot)
print(json.dumps(out['in0585'],indent=0))
