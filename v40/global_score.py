import json,re,sys
sys.path.insert(0,'/srv/libra/india/v38'); from texts import clean,norm
sys.path.insert(0,'/srv/libra/india/v40'); from rules40 import *
sys.path.insert(0,'/srv/libra/verify/v32'); from staff_items import ITEMS as SITEMS
D=json.load(open(sys.argv[1]))
SRX={i:re.compile(rx) for i,_,_,rx in SITEMS}
SOC={'M1':r'facebook\.com/(?!sharer|share|dialog)[\w.\-]+','M2':r'(twitter|x)\.com/(?!intent|share|home)[\w]+','M3':r'instagram\.com/[\w.]+','M4':r'youtube\.com/(@|c/|channel/|user/)[\w\-]+','M5':r'linkedin\.com/(company|school|showcase)/[\w\-]+','M6':r'bsky\.app/profile|tiktok\.com/@|threads\.net/@|mastodon|flickr\.com/photos|weibo\.com'}
items=[(c['id'],i) for c in D['core'] for i in c['items']]+[('Module',i) for i in D['modules']['Academic']]
R=json.load(open('/srv/libra/india/v40/global/index.json')); out=[]
for r in R:
    P=[]
    for n,u in enumerate(r['pages']):
        T=norm(open(f"/srv/libra/india/v40/global/pages/{r['host']}_{n:02d}.txt").read()); P.append((u,T,T.lower()))
    marks={}
    for dim,it in items:
        iid=it['id']
        if iid in NA_GLOBAL: continue
        for u,T,Tl in P:
            if iid in SOC: m=re.search(SOC[iid],T,re.I); C=T
            elif iid in SRX: m=SRX[iid].search(Tl); C=Tl
            elif not it.get('rx'): m=None; C=''
            else: C=clean(T); m=guarded(iid,it['rx'],C,u)
            if m: marks[iid]=dict(page=u,excerpt=clean(C[max(0,m.start()-80):m.end()+80])); break
    out.append(dict(name=r['name'],institution=r['institution'],country=r['country'],url=r['url'],pages_read=len(P),pages=r['pages'],marks=marks))
cnt={it['id']:(None if it['id'] in NA_GLOBAL else sum(1 for o in out if it['id'] in o['marks'])) for _,it in items}
G=dict(date='2026-12-24',refs=out,count=cnt,n=len(out),must=[i for i,c in cnt.items() if c is not None and c>=4],na=NA_GLOBAL,
 rule='Each reference library was read on its home page and up to 30 linked pages on its own site whose link names a service, and tested with the same patterns as Indian libraries. A check met by at least 4 of the 5 reference libraries is treated as a global must-have. India-specific checks are not applicable. Reference libraries are not scored or ranked.')
json.dump(G,open('/srv/libra/india/v40/global/global_ref.json','w'),indent=1,ensure_ascii=False)
for o in out: print(o['name'],o['pages_read'],len(o['marks']))
print('must',len(G['must']),G['must'])
print('fewer',{i:c for i,c in cnt.items() if c is not None and c<4})
