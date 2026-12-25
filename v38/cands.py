import json,re,sys,collections
sys.path.insert(0,'/srv/libra/india/v38'); from texts import *
from urllib.parse import urljoin,urldefrag
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
SERV=re.compile(r"open access|\boer\b|e-?resources?|services?|facilit|question ?papers?|\bndli\b|national digital library|rfid|self[- ]?(issue|check)|training|literacy|workshop|orientation|webinar|events?\b|programmes?|feedback|charter|chat|ask (a )?librarian|booking|reading room|policy|policies|repository|statistics|annual report|innovation|initiatives?|research support|user (education|awareness)|know your library|help ?desk|faq",re.I)
LINK=re.compile(r'\[([^\]]{2,90})\]\((https?://[^)\s]+)\)')
BAD=re.compile(r'\.(pdf|jpe?g|png|gif|docx?|xlsx?|pptx?|zip|mp4)(\?|$)|facebook|twitter|x\.com|instagram|youtube|linkedin|google\.com/forms|docs\.google|forms\.gle|mailto:|javascript:',re.I)
out={}; tot=0
for l in D['libraries']:
    T=load(l); seen={u.rstrip('/').lower() for u,*_ in T}; c=[]
    for u,t,_,kd in T:
        for m in LINK.finditer(t):
            a,h=m.group(1).strip(),urldefrag(m.group(2))[0]
            if BAD.search(h) or h.rstrip('/').lower() in seen or not SERV.search(a): continue
            if not (scope_ok(h,l,a) or (kd in ('library_home','portal') and scope_ok(h,{'url':u},a))): continue
            seen.add(h.rstrip('/').lower()); c.append(dict(url=h,anchor=a[:80]))
    out[l['key']]=c[:6]; tot+=len(c[:6])
json.dump(out,open('/srv/libra/india/v38/ext/cands.json','w'),indent=0)
print('libraries',len(out),'with cands',sum(1 for v in out.values() if v),'total',tot)
print(json.dumps(out['in0054'],indent=0)[:900])
