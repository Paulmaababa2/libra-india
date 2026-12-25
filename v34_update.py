"""LIBRA India release 3.4.
(1) Scope: academic libraries only. National, state/public and special library bodies are removed from the register and
    the ranking, because their remit (open to all; national collections) cannot be compared with academic libraries.
(2) Evidence: every scored library is re-read on its main library page AND on the library's own linked pages captured by
    subcrawl/subcrawl.py (staff, about, contact, services, research support, training, rules, reports, events).
    The same text rules are applied to every page; a mark is given when the rule is met on any of the pages.
    No mark is entered or assumed by hand.
(3) Everything that depends on the marks is recomputed: dimensions, scores, bands, ranks, plans, item statistics,
    reliability, NIRF comparison, coverage and the change log.
Input: /srv/libra/india/libra_pre_v34.json. Output: /srv/libra/glpir-site/data/libra.json and change log."""
import json,re,sys,csv,collections
import numpy as np
sys.path.insert(0,'/srv/libra/verify/v32'); from staff_items import ITEMS as SITEMS
sys.path.insert(0,'/srv/libra/india')
D=json.load(open('/srv/libra/india/libra_pre_v34.json'))
IDX=json.load(open('/srv/libra/india/subcrawl/index.json'))
PG='/srv/libra/india/subcrawl/pages'
DROP='Library bodies'
_ns={}; exec(open('/srv/libra/india/subcrawl/subcrawl.py').read().split('def pick')[0].split("D=json.load")[0]+"\n"+"def host(u): h=urlparse(u).netloc.lower().split(':')[0]; return h[4:] if h.startswith('www.') else h\n"+open('/srv/libra/india/subcrawl/subcrawl.py').read().split('def scope_ok')[1].join(['def scope_ok','']) if False else '', _ns)
from urllib.parse import urlparse
_src=open('/srv/libra/india/subcrawl/subcrawl.py').read()
exec('import re\nfrom urllib.parse import urlparse\n'+_src[_src.index('def host'):_src.index('def pick')], _ns)
scope_ok=_ns['scope_ok']
old={l['key']:dict(TSC=l['TSC'],rank=l['rank'],n=l['n'],band=l['band'],dims=dict(l['dims'])) for l in D['libraries']}
# ---- scope
D['libraries']=[l for l in D['libraries'] if l['type']!=DROP]
removed_reg=[r for r in D['register'] if r['type']==DROP]
D['register']=[r for r in D['register'] if r['type']!=DROP]
D['type_order']=[t for t in D['type_order'] if t!=DROP]
D['type_def'].pop(DROP,None)
D['modules']={'Academic':D['modules']['Academic']}
keep={r['id'] for r in D['register']}
D['thin']=[t for t in D['thin'] if t['key'] in keep]
D['data_corrections']=[c for c in D['data_corrections'] if c[0] in keep]
RRx=[x for x in json.load(open('/srv/libra/india/recrawl/recheck_register.json')) if x['id'] in keep]
_c=collections.Counter(x['result'] for x in RRx)
D['recheck'].update(checked=len(RRx),found=_c['captured'],homepage_only=_c['library_page_not_found'],still_unreachable=_c['homepage_unreachable'],
   website_updated=sum(1 for r in D['register'] if r.get('listed_website')))
# ---- rename D11 so that it reads as published information, not as a judgement of staff skill
for x in D['core']:
    if x['id']=='D11': x['name']='Library staff information'; x['hi']='पुस्तकालय कर्मियों की जानकारी'
core=D['core']; mod=D['modules']['Academic']; SOC={'M1','M2','M3','M4','M5','M6'}
SRX={i:re.compile(rx) for i,_,_,rx in SITEMS}
def norm(t): return re.sub(r'\s+',' ',t)
def clean(t):
    t=re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',t); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
    t=re.sub(r'https?://\S+',' ',t); t=re.sub(r'[*#|\\_`>]+',' ',t); t=re.sub(r'[\[\]()]+',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def hit(iid,rx,T,Tl):
    if iid in SRX: m=SRX[iid].search(Tl)
    else: m=re.search(rx,T,re.I)
    return m
gain_core={i['id']:0.75*x['weight']/len(x['items']) for x in core for i in x['items']}
gain_mod={i['id']:25/len(mod) for i in mod}
order=[i['id'] for x in core for i in x['items']]+[i['id'] for i in mod]
bands=sorted(D['framework']['bands'],key=lambda b:-b[0])
def band(v): return next(n for t,n in bands if v>=t)
def r1(v): return float(np.floor(v*10+0.5+1e-9)/10)
changes=[]
for l in D['libraries']:
    k=l['key']; pages=[r for r in IDX.get(k,[]) if r['used'] and (r['final'].rstrip('/')==r['url'].rstrip('/') or scope_ok(r['final'],l,r['anchor']))]
    texts=[]
    for r in pages:
        try: T=open(f"{PG}/{k}_{r['n']:02d}.txt",encoding='utf-8').read()
        except FileNotFoundError: continue
        T=norm(T); texts.append((r['final'],T,T.lower()))
    l['pages_read']=[l['url']]+[u for u,_,_ in texts]
    new=[]
    for src,items in [('Core',[i for x in core for i in x['items']]),('Academic',mod)]:
        for it in items:
            iid=it['id']
            if l['marks'].get(iid) or iid in SOC: continue
            for u,T,Tl in texts:
                m=hit(iid,it.get('rx'),T,Tl)
                if m:
                    a,b=max(0,m.start()-70),min(len(T),m.end()+70)
                    l['marks'][iid]=1; l['evidence'][f'{src}:{iid}']=('… '+clean(T[a:b])+' …')[:240]+' [page: '+u+']'
                    new.append(iid); break
    dims={}
    for x in core:
        its=[i['id'] for i in x['items']]; dims[x['id']]=100*sum(l['marks'].get(i,0) for i in its)/len(its)
    csi=sum(dims[x['id']]*x['weight'] for x in core)/sum(x['weight'] for x in core)
    tmi=100*sum(l['marks'].get(i['id'],0) for i in mod)/len(mod)
    tsc=D['framework']['core_share']*csi+D['framework']['module_share']*tmi
    l['dims']={a:r1(v) for a,v in dims.items()}; l['CSI']=r1(csi); l['TMI']=r1(tmi); l['TSC']=r1(tsc); l['band']=band(l['TSC'])
    l['new_marks_v34']=new
    # plan
    miss=sorted([i for i in order if not l['marks'].get(i)],key=lambda i:(-(gain_core.get(i) or gain_mod.get(i)),order.index(i)))
    g=lambda i:round(gain_core.get(i) or gain_mod.get(i),2)
    nb=next(((n,t) for t,n in sorted(bands) if t>l['TSC']),None)
    if nb:
        cur=tsc; steps=[]
        for i in miss:
            if cur>=nb[1]-1e-9: break
            steps.append([i,g(i)]); cur+=gain_core.get(i) or gain_mod.get(i)
        l['plan']=dict(next_band=nb[0],threshold=nb[1],projected=r1(cur),steps=steps,missing=[[i,g(i)] for i in miss[:8]])
    else:
        l['plan']=dict(next_band=None,threshold=None,projected=l['TSC'],steps=[],missing=[[i,g(i)] for i in miss[:8]])
# ranks
for ty in D['type_order']:
    G=[l for l in D['libraries'] if l['type']==ty]; n=len(G)
    for l in G:
        lo=1+sum(1 for x in G if x['TSC']>l['TSC']); hi=sum(1 for x in G if x['TSC']>=l['TSC'])
        l.update(rank=lo,rank_lo=lo,rank_hi=hi,n=n,pct=round(100*(n-lo)/(n-1),1) if n>1 else 100.0)
        l['core_rank']=1+sum(1 for x in G if x['CSI']>l['CSI'])
D['libraries'].sort(key=lambda l:(D['type_order'].index(l['type']),l['rank'],l['name']))
for l in D['libraries']:
    o=old[l['key']]
    changes.append([l['key'],l['name'],l['type'],o['TSC'],l['TSC'],round(l['TSC']-o['TSC'],1),o['rank'],l['rank'],l['n'],o['band'],l['band'],len(l['pages_read'])-1,' '.join(l['new_marks_v34'])])
# summaries
libs=D['libraries']; ts=[]
for ty in D['type_order']:
    g=[l for l in libs if l['type']==ty]; reg=[r for r in D['register'] if r['type']==ty]
    ts.append(dict(type=ty,listed=len(reg),n=len(g),mean_CSI=r1(np.mean([l['CSI'] for l in g])),mean_TMI=r1(np.mean([l['TMI'] for l in g])),
      mean_TSC=r1(np.mean([l['TSC'] for l in g])),median_TSC=r1(float(np.median([l['TSC'] for l in g]))),max_TSC=max(l['TSC'] for l in g)))
D['type_summary']=ts
core_ids=[(x['id'],i['id'],i['label']) for x in core for i in x['items']]
X=np.array([[l['marks'].get(i,0) for _,i,_ in core_ids] for l in libs],float)
kk=X.shape[1]; pq=(X.mean(0)*(1-X.mean(0))).sum(); kr20=kk/(kk-1)*(1-pq/X.sum(1).var(ddof=0))
Dm=np.array([[l['dims'][x['id']] for x in core] for l in libs]); kd=Dm.shape[1]
alpha=kd/(kd-1)*(1-Dm.var(0,ddof=1).sum()/Dm.sum(1).var(ddof=1))
ci=[]
for j,(dim,i,lab) in enumerate(core_ids):
    row=dict(item=i,label=lab,dimension=dim,prevalence_all=round(float(X[:,j].mean()),3))
    tot=X.sum(1)-X[:,j]; row['corrected_item_total_r']=round(float(np.corrcoef(X[:,j],tot)[0,1]),2) if X[:,j].std()>0 else None
    for ty in D['type_order']:
        vv=[l['marks'].get(i,0) for l in libs if l['type']==ty]; row['p_'+ty]=round(float(np.mean(vv)),2) if vv else None
    ci.append(row)
D['core_items']=ci
# NIRF comparison (same procedure and seed as build_libra.py)
def rankdata(a):
    a=np.asarray(a,float); o=a.argsort(kind='mergesort'); r=np.empty(len(a)); r[o]=np.arange(1,len(a)+1)
    for v in np.unique(a):
        m=a==v; r[m]=r[m].mean()
    return r
rng=np.random.default_rng(2026); crit=[]
for lst in sorted({c['nirf_list'] for c in D['criterion']},key=[c['nirf_list'] for c in D['criterion']].index):
    pairs=[(l,m) for l in libs for m in (l.get('nirf') or []) if m['list']==lst and m.get('score') is not None]
    if len(pairs)<5: continue
    y=np.array([m['score'] for _,m in pairs])
    for meas in ('TSC','CSI','TMI'):
        x=np.array([l[meas] for l,_ in pairs]); rho=float(np.corrcoef(rankdata(x),rankdata(y))[0,1])
        rx=rankdata(x);ry=rankdata(y);ry=(ry-ry.mean())/ry.std();rx=(rx-rx.mean())/rx.std()
        PM=np.array([rng.permutation(rx) for _ in range(5000)]);perm=(PM*ry).mean(1)
        p=(1+int((np.abs(perm)>=abs(rho)-1e-12).sum()))/5001
        crit.append(dict(nirf_list=lst,n=len(pairs),measure=meas,spearman_rho=round(rho,3),permutation_p=round(float(p),3)))
D['criterion']=crit
# hand-audit overlap: refresh live score
J={l['key']:l for l in libs}
D['live_rows']=[dict(r,live_TSC=J[r['key']]['TSC'],diff=round(J[r['key']]['TSC']-r['audited_TSC'],1)) for r in D['live_rows'] if r['key'] in J]
ov=[r for r in D['live_rows'] if r.get('item_agreement') is not None]
D['live_check']['n']=len(ov); D['live_check']['mean_abs_diff']=round(float(np.mean([abs(r['diff']) for r in ov])),1)
D['live_check']['spearman_rho']=round(float(np.corrcoef(rankdata([r['audited_TSC'] for r in ov]),rankdata([r['live_TSC'] for r in ov]))[0,1]),3)
cov=collections.Counter(r['status'] for r in D['register']); D['coverage']=dict(cov)
D['stats']=[['Government institutions listed',len(D['register'])],['Libraries scored',len(libs)]]+[[f"{t['type']} scored (of {t['listed']} listed)",t['n']] for t in ts]+[
 ['Core items',len(core_ids)],['Core dimensions',len(core)],[f'KR-20, {len(core_ids)} core items (academic libraries)',round(float(kr20),3)],[f"Cronbach alpha, {len(core)} core dimensions (academic libraries)",round(float(alpha),3)],
 ['Bands: Exemplary / Strong / Developing / Emerging',' / '.join(str(sum(1 for l in libs if l['band']==b)) for b in ['Exemplary','Strong','Developing','Emerging'])],
 ['Library pages stating holdings',sum(1 for l in libs if l['holdings'])],
 ['Libraries read on more than one page',sum(1 for l in libs if len(l['pages_read'])>1)],['Library pages read in total',sum(len(l['pages_read']) for l in libs)]]
chk=[c for c in D['checks'] if c[0] not in cov and not c[0].startswith(('Website not reachable','Institutions on the register','Scored','No library page','No website','Library page too short','Page found','Only the institution','Item agreement','Mean absolute','Libraries matched'))]
chk[0]=['Official lists used','UGC Central and State University lists; Institutes of National Importance (academic institutions only)']
D['checks']=chk[:2]+[['Institutions on the register',len(D['register'])]]+[[a,b] for a,b in cov.most_common()]+[
 ['Libraries matched with the earlier hand audit',len(ov)],['Item agreement with the hand audit',D['live_check']['overall_item_agreement']],
 ['Mean absolute score difference from the hand audit',D['live_check']['mean_abs_diff']]]+chk[2:]+[
 ['Pages read for each library','Main library page plus up to 12 linked pages of the library itself, chosen by one rule for all libraries'],
 ['Public, national and special library bodies','Removed in release 3.4 (academic libraries only)']]
F=D['framework']; F['version']='3.4'; F['date']='2026-12-24'
F['descriptor']='Service Quality Ranking of Government Libraries in India'; F['descriptor_hi']='भारत के सरकारी पुस्तकालयों का सेवा-गुणवत्ता श्रेणीकरण'
F['nature']='An independent service-quality measurement based on public evidence of academic library services'
F['changes_from_3_3']=['Academic libraries only: the national library, state central (public) libraries and special library bodies are removed from the register and the ranking.',
 "Each library is now read on its main page and on up to 12 of the library's own linked pages (staff, about, contact, services, research support, training, rules, reports, events), chosen by one rule for all libraries.",
 'D11 renamed Library staff information: it records what is published about the staff, not their skill or experience.',
 'A library may submit evidence or a statement through the right-of-reply form; accepted evidence is applied at the next capture under the same rules for all.',
 'Criteria, items, text rules and weights are unchanged.']
D['captured_subpages']='2026-12-24'
D['removed_v34']=[[r['id'],r['name'],r['state'],r['status']] for r in removed_reg]
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
with open('/srv/libra/india/score_changes_v34.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','library','peer_group','score_v3_3','score_v3_4','change','rank_v3_3','rank_v3_4','group_size_v3_4','band_v3_3','band_v3_4','linked_pages_read','items_newly_evidenced'])
    w.writerows(changes)
print('libs',len(libs),'register',len(D['register']),'removed',len(removed_reg))
print('kr20',round(kr20,3),'alpha',round(alpha,3),D['stats'][-5:])
ch=[c for c in changes if c[5]>0]; print('changed',len(ch),'mean change',round(np.mean([c[5] for c in changes]),2),'max',max(c[5] for c in changes))
print([c for c in changes if c[0] in ('in0585','in0597','in0000')])
