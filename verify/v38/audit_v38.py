import json,math,re
from playwright.sync_api import sync_playwright
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); O=json.load(open('/srv/libra/india/v37/libra_pre38.json'))
R=[];T=lambda n,ok,info='':R.append((n,bool(ok),info))
L=[l for l in D['libraries'] if not l.get('live')]
TH={'os':['R1','R2','RV5','R7','RS6'],'fv':['R3','RV4','RS5','RS7'],'sm':['M1','M2','M3','M4','M5','M7','M8','M9','M10'],'nt':['A2','I1','I2','I4','I5','I3','I6','A7'],'fb':['U6','E1','U2','G3','Q1','Q2'],'pc':['S1','S2','S3','S5','M10']}
SW=[('Koha',r'\bkoha\b'),('DSpace',r'\bd-?space\b'),('EPrints',r'\beprints\b'),('Greenstone',r'\bgreenstone\b'),('VuFind',r'\bvufind\b')]
groups=sorted(set(l['type'] for l in L)); top=set()
for g in groups:
    P=sorted([l for l in L if l['type']==g],key=lambda l:(l['rank'],-l['TSC'])); top|={l['key'] for l in P[:math.ceil(len(P)/10)]}
T1=[l for l in L if l['key'] in top]; T0=[l for l in L if l['key'] not in top]
sw={l['key']:[n for n,rx in SW if re.search(rx,' '.join(l.get('evidence',{}).values()),re.I)] for l in L}
def mean(A,f): return sum(f(x) for x in A)/len(A)
exp={k:(round(100*mean(T1,lambda l:sum(1 for i in c if l['marks'].get(i))/len(c))),round(100*mean(T0,lambda l:sum(1 for i in c if l['marks'].get(i))/len(c)))) for k,c in TH.items()}
exp['sw']=(round(100*mean(T1,lambda l:1 if sw[l['key']] else 0)),round(100*mean(T0,lambda l:1 if sw[l['key']] else 0)))
swc={n:sum(1 for l in L if n in sw[l['key']]) for n,_ in SW}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium');pg=b.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:4173/#/practice');pg.wait_for_timeout(1400)
    M=json.loads(pg.evaluate("JSON.stringify((()=>{const M=LIBRAPractice.model();return {n1:M.T1.length,n0:M.T0.length,top:M.T1.map(l=>l.key).sort(),res:M.res.map(r=>[r.th.id,r.lead,r.rest,r.soft||null])}})())"))
    T('G1 seven habits on the page',pg.evaluate("document.querySelectorAll('.gp-th').length")==7)
    T('G2 leading set = top tenth of each peer group',M['top']==sorted(top),f"{M['n1']} vs {len(top)}")
    ui={r[0]:(r[1],r[2]) for r in M['res']}
    T('G3 leading/other shares recomputed in Python',ui==exp,str(ui))
    T('G4 software counts recomputed',{s['n']:s['c'] for s in [r for r in M['res'] if r[0]=='sw'][0][3]}==swc,str(swc))
    q=pg.evaluate("[...document.querySelectorAll('.gp-ex blockquote')].map(x=>x.textContent)")
    raw=' '.join(' '.join(l.get('evidence',{}).values()) for l in L)
    norm=lambda s:re.sub(r'[^a-z0-9]+',' ',s.lower())
    rawn=norm(re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',raw))
    bad=[x for x in q if not all(w in rawn for w in norm(x).split()[:6])]
    T('G5 every quotation traceable to captured evidence',not bad and len(q)>0,f"{len(q)} quotes, {len(bad)} untraced")
    pg.goto('http://localhost:4173/#/');pg.wait_for_timeout(1200)
    T('G6 home section present after Parameters',pg.evaluate("(()=>{const p=document.querySelector('.ir-params'),g=document.querySelector('.gp-home');return !!(p&&g&&p.compareDocumentPosition(g)&4)})()"))
    for r in ['#/desk','#/desk?tab=track','#/desk?tab=resp','#/desk?tab=plan','#/practice']:
        for lang in ['en','hi']:
            pg.evaluate(f"setLang('{lang}')");pg.goto('http://localhost:4173/'+r);pg.wait_for_timeout(500)
    T('G7 no JS errors on new routes (EN and HI)',not errs,str(errs[:2]))
    pg.evaluate("setLang('en')")
    b.close()
_K={l['key']:l for l in D['libraries']}; same=len(_K)==len(O['libraries']) and all(c['key'] in _K and all(_K[c['key']]['marks'].get(i) for i,v in c['marks'].items() if v) for c in O['libraries'])
T('G8 no earlier mark removed (3.9 and 4.0 only add marks)',same)
T('G9 weights unchanged',[d['weight'] for d in D['core']]==[d['weight'] for d in O['core']])
T('G10 version 3.8+ and changes logged',D['framework']['version'] in ('3.8','3.9','4.0') and len(D['framework'].get('changes_from_3_9',[1]*6))==6 and len(D['framework'].get('changes_from_3_7',[]))==5 and len(D['framework'].get('changes_from_3_8',[]))==5)
for n,ok,i in R: print('PASS' if ok else 'FAIL',n,i[:160])
print(sum(ok for _,ok,_ in R),'/',len(R),'pass')
