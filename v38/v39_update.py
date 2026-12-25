"""LIBRA India release 3.9 (one rule for every library).
(1) Evidence-page extension: up to 6 further linked pages per library whose link text names a service, on the library's
    own site (ext/cands.py, ext/fetch.py). Existing checks are tested on these new pages only.
(2) IL3 pattern widened (information literacy programmes on e-resources, training on named databases) and tested on all pages.
(3) Two new core checks, tested on all pages: E1 User interaction and engagement evidenced (D2), I6 Library virtual tour,
    makerspace, innovation lab or learning commons (D7). Weights unchanged.
(4) Marks are only added from published evidence. Everything depending on marks is recomputed."""
import json,re,sys,csv,collections
import numpy as np
sys.path.insert(0,'/srv/libra/india/v38'); from texts import load,clean; from rules381 import IL3_ADD,E1,I6
sys.path.insert(0,'/srv/libra/verify/v32'); from staff_items import ITEMS as SITEMS
D=json.load(open('/srv/libra/india/v38/libra_pre39.json')); EXT=json.load(open('/srv/libra/india/v38/ext/index.json'))
old={l['key']:dict(TSC=l['TSC'],rank=l['rank'],band=l['band'],pages=len(l['pages_read'])) for l in D['libraries']}
core=D['core']; mod=D['modules']['Academic']
D2=next(x for x in core if x['id']=='D2'); D7=next(x for x in core if x['id']=='D7')
il3=next(i for i in next(x for x in core if x['id']=='D3')['items'] if i['id']=='IL3')
if 'scc online' not in il3['rx']: il3['rx']+=IL3_ADD
NEWRX=IL3_ADD.lstrip('|')
for d,it in ((D2,E1),(D7,I6)):
    d['items']=[i for i in d['items'] if i['id']!=it['id']]+[dict(it)]
NEG=re.compile(r'attended|participat|presented|paper|award|proceedings|delegate|resource person|isbn|edited|editor|\brank|achiev|milestone|prestigious',re.I)
NEGIN=re.compile(r'proceedings|repository|full-text|articles|e-?books|exhibition|display|\b(hall|room|auditorium)s?\b',re.I)
SRX={i:re.compile(rx) for i,_,_,rx in SITEMS}
SOC={'M1','M2','M3','M4','M5','M6'}
def hit(iid,rx,T,Tl):
    if iid in SRX: return SRX[iid].search(Tl)
    if iid=='M9':
        C=clean(T)
        for m in re.finditer(rx,C,re.I):
            if NEG.search(C[max(0,m.start()-100):m.start()]) or NEGIN.search(m.group(0)): continue
            return m
        return None
    if iid=='M10': return re.search(rx,clean(T),re.I)
    return re.search(rx,T,re.I)

NEGPLAN=re.compile(r"\b(do(es)? not|don't|not (yet )?(available|provided|offered)|no (discussion|group|study|separate)|planning to|plans? to|working on|will be (started|made|provided|available|uploaded)|proposed|under process|initial stage|coming soon|yet to)\b",re.I)
XTRA={'A7':re.compile(r'telecast|satellite|channels?|swayam prabha|dth|respond|reply|within 24',re.I),'I4':re.compile(r'heritage library|digital library of (india|the commons)|world digital|million books',re.I),
      'G3':re.compile(r'provides|offers|indexes|access to (over|more)|items about|archive|gutenberg|digital library|open access|consortium|institutes|free',re.I)}
STRICT={'I4':r'digital collections?|digiti[sz]ed|heritage|rare (books|manuscripts|collection)','R1':r'institutional repository|dspace|eprints|digital repository',
        'I2':r'artificial intelligence|generative ai|\bai[- ](tools?|based|literacy|powered)|chatgpt|quillbot|agentic',
        'L3':r'events? calendar|upcoming events|library events|events? (and|&) activities|programmes? calendar'}
def ghit(iid,rx,T,Tl,u):
    if iid in SRX: return SRX[iid].search(Tl)
    C=clean(T); r=STRICT.get(iid,rx)
    if iid=='L3' and re.search(r'event',u,re.I): r=rx
    for m in re.finditer(r,C,re.I):
        w=C[max(0,m.start()-90):m.end()+90]
        if NEGPLAN.search(w): continue
        if iid in XTRA and XTRA[iid].search(w): continue
        if iid=='G3' and not re.search(r'library (has|holds|possesses)|collection (includes|of the library)|section has|our collection|we have|holdings',C[max(0,m.start()-140):m.start()],re.I): continue
        if iid=='M9' and (NEG.search(C[max(0,m.start()-100):m.start()]) or NEGIN.search(m.group(0))): continue
        return m
    return None
gain_core={i['id']:0.75*x['weight']/len(x['items']) for x in core for i in x['items']}
gain_mod={i['id']:25/len(mod) for i in mod}
order=[i['id'] for x in core for i in x['items']]+[i['id'] for i in mod]
bands=sorted(D['framework']['bands'],key=lambda b:-b[0])
def band(v): return next(n for t,n in bands if v>=t)
def r1(v): return float(np.floor(v*10+0.5+1e-9)/10)
W={x['id']:x['weight'] for x in core}
marklog=[]; changes=[]
for l in D['libraries']:
    k=l['key']; texts=load(l,EXT); new=[]
    def give(iid,src,u,ex):
        l['marks'][iid]=1; l['evidence'][f'{src}:{iid}']=ex[:240]+' [page: '+u+']'; new.append(iid); marklog.append([k,l['name'],iid,u,ex[:200]])
    for src,items in [('Core',[i for x in core for i in x['items']]),('Academic',mod)]:
        for it in items:
            iid=it['id']
            if l['marks'].get(iid) or iid in SOC: continue
            for u,T,Tl,kind in texts:
                if iid in ('E1','I6','IL3'):
                    C=clean(T); m=re.search(it['rx'] if iid!='IL3' else NEWRX,C,re.I)
                    if not m and iid=='IL3' and kind=='v381': m=re.search(it['rx'],C,re.I)
                    if m and NEGPLAN.search(C[max(0,m.start()-90):m.end()+90]): m=None
                    if m: give(iid,src,u,'… '+C[max(0,m.start()-70):m.end()+70]+' …'); break
                    continue
                if kind!='v381': continue
                if iid=='M9' and re.search(r'librarian|staff|profile|team|/head/|faculty|people',u,re.I): continue
                m=ghit(iid,it.get('rx'),T,Tl,u)
                if m:
                    TT=Tl if iid in SRX else clean(T)
                    give(iid,src,u,'… '+clean(TT[max(0,m.start()-70):m.end()+70])+' …'); break
    for it in [i for x in core for i in x['items']]+mod: l['marks'].setdefault(it['id'],0)
    l['pages_read']=list(dict.fromkeys(list(l['pages_read'])+[u for u,_,_,kd in texts if kd=='v381']))
    dims={x['id']:100*sum(l['marks'].get(i['id'],0) for i in x['items'])/len(x['items']) for x in core}
    csi=sum(dims[x]*W[x] for x in W)/sum(W.values()); tmi=100*sum(l['marks'].get(i['id'],0) for i in mod)/len(mod)
    tsc=D['framework']['core_share']*csi+D['framework']['module_share']*tmi
    l['dims']={a:r1(v) for a,v in dims.items()}; l['CSI']=r1(csi); l['TMI']=r1(tmi); l['TSC']=r1(tsc); l['band']=band(l['TSC'])
    l['heads']={h['id']:round(sum(W[x]*l['dims'][x] for x in h['dims'])/h['weight'],1) for h in D['heads']}
    l['new_marks_v39']=new
    miss=sorted([i for i in order if not l['marks'].get(i)],key=lambda i:(-(gain_core.get(i) or gain_mod.get(i)),order.index(i)))
    g=lambda i:round(gain_core.get(i) or gain_mod.get(i),2)
    nb=next(((n,t) for t,n in sorted(bands) if t>l['TSC']),None)
    if nb:
        cur=tsc; steps=[]
        for i in miss:
            if cur>=nb[1]-1e-9: break
            steps.append([i,g(i)]); cur+=gain_core.get(i) or gain_mod.get(i)
        l['plan']=dict(next_band=nb[0],threshold=nb[1],projected=r1(cur),steps=steps,missing=[[i,g(i)] for i in miss[:8]])
    else: l['plan']=dict(next_band=None,threshold=None,projected=l['TSC'],steps=[],missing=[[i,g(i)] for i in miss[:8]])
for ty in D['type_order']:
    G=[l for l in D['libraries'] if l['type']==ty]; n=len(G)
    for l in G:
        lo=1+sum(1 for x in G if x['TSC']>l['TSC']); hi=sum(1 for x in G if x['TSC']>=l['TSC'])
        l.update(rank=lo,rank_lo=lo,rank_hi=hi,n=n,pct=round(100*(n-lo)/(n-1),1) if n>1 else 100.0)
        l['core_rank']=1+sum(1 for x in G if x['CSI']>l['CSI'])
D['libraries'].sort(key=lambda l:(D['type_order'].index(l['type']),l['rank'],l['name']))
libs=D['libraries']
for l in libs:
    o=old[l['key']]; changes.append([l['key'],l['name'],l['type'],o['TSC'],l['TSC'],round(l['TSC']-o['TSC'],1),o['rank'],l['rank'],l['n'],o['band'],l['band'],o['pages'],len(l['pages_read']),' '.join(l['new_marks_v39'])])
ts=[]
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
J={l['key']:l for l in libs}
D['live_rows']=[dict(r,live_TSC=J[r['key']]['TSC'],diff=round(J[r['key']]['TSC']-r['audited_TSC'],1)) for r in D['live_rows'] if r['key'] in J]
ov=[r for r in D['live_rows'] if r.get('item_agreement') is not None]
D['live_check']['mean_abs_diff']=round(float(np.mean([abs(r['diff']) for r in ov])),1)
D['live_check']['spearman_rho']=round(float(np.corrcoef(rankdata([r['audited_TSC'] for r in ov]),rankdata([r['live_TSC'] for r in ov]))[0,1]),3)
# NIRF context (same code as social/engagement.py, seed 36)
def ranked(l): return bool(l.get('nirf'))
def best(l): return min((x['rank'] for x in l['nirf'] if isinstance(x.get('rank'), int)), default=None) if l.get('nirf') else None
RNG=np.random.default_rng(36)
def _rank(x):
    x=np.asarray(x,float); o=x.argsort(); r=np.empty(len(x)); r[o]=np.arange(len(x))
    for v in np.unique(x):
        m=x==v; r[m]=r[m].mean()
    return r
def spear(a,b):
    ra,rb=_rank(a),_rank(b); rho=np.corrcoef(ra,rb)[0,1]
    perm=np.array([np.corrcoef(ra,RNG.permutation(rb))[0,1] for _ in range(2000)]); return rho,(1+np.sum(np.abs(perm)>=abs(rho)))/2001
def mwp(a,b):
    x=np.array(a+b,float); n=len(a); d=np.mean(a)-np.mean(b)
    perm=[np.mean(p[:n])-np.mean(p[n:]) for p in (RNG.permutation(x) for _ in range(2000))]; return (1+np.sum(np.abs(perm)>=abs(d)))/2001
ctx=dict(note=D['nirf_context']['note'],groups=[])
for g in D['type_order']+['All']:
    P=[l for l in libs if g=='All' or l['type']==g]
    a=[l['TSC'] for l in P if ranked(l)]; b=[l['TSC'] for l in P if not ranked(l)]
    ea=[l['engagement']['EOI'] for l in P if ranked(l)]; eb=[l['engagement']['EOI'] for l in P if not ranked(l)]
    rec=dict(group=g,n=len(P),nirf_ranked=len(a),unranked=len(b),tsc_mean_ranked=r1(np.mean(a)) if a else None,tsc_mean_unranked=r1(np.mean(b)) if b else None,
             eoi_mean_ranked=r1(np.mean(ea)) if ea else None,eoi_mean_unranked=r1(np.mean(eb)) if eb else None)
    if len(a)>=5 and len(b)>=5: rec['perm_p_tsc']=round(float(mwp(a,b)),4)
    bb=[(l['TSC'],best(l)) for l in P if best(l)]
    if len(bb)>=8:
        rho,p=spear([x for x,_ in bb],[-y for _,y in bb]); rec['rho_tsc_vs_best_nirf_rank']=round(float(rho),3); rec['rho_p']=round(float(p),4)
    ctx['groups'].append(rec)
D['nirf_context']=ctx
nc=len(core_ids); BN=' / '.join(str(sum(1 for l in libs if l['band']==b)) for b in ['Exemplary','Strong','Developing','Emerging'])
S=[]
for a,b in D['stats']:
    if a.startswith('Core items'): b=nc
    elif a.startswith('KR-20'): a=f'KR-20, {nc} core items (academic libraries)'; b=round(float(kr20),3)
    elif a.startswith('Cronbach'): b=round(float(alpha),3)
    elif a.startswith('Bands:'): b=BN
    elif a.startswith('Libraries read on more'): b=sum(1 for l in libs if len(l['pages_read'])>1)
    elif a.startswith('Library pages read in total'): b=sum(len(l['pages_read']) for l in libs)
    S.append([a,b])
S+= [['Release 3.9: further linked service pages read',sum(1 for r in [x for v in EXT.values() for x in v] if r['used'])],
     ['Libraries showing user interaction and engagement (E1)',sum(1 for l in libs if l['marks'].get('E1'))],
     ['Libraries showing a virtual tour, makerspace or learning commons (I6)',sum(1 for l in libs if l['marks'].get('I6'))]]
D['stats']=S
NUSED=sum(1 for v in EXT.values() for x in v if x['used']); NLIB=sum(1 for v in EXT.values() if any(x['used'] for x in v))
F=D['framework']; F['version']='3.9'; F['date']='2026-12-24'
F['changes_from_3_8']=[
 "Every library is read on up to six further pages of its own site whose link names a service (open access, e-resources, events, training, rules, feedback and similar); "+f"{NUSED} pages were added for {NLIB} libraries."+" The same checks and patterns apply.",
 "Check IL3 (training on e-resources and databases) now also recognises information literacy programmes that focus on e-resources and training sessions on a named database such as SCC Online, J-Gate, EBSCO or SciFinder.",
 "New check E1 in D2, user interaction and engagement evidenced, online or offline: published footfall or visit figures, enquiries or chat sessions answered, participation in library sessions, user meets, or action taken on user feedback. Offering a channel alone is already counted by U4, I1 and U6.",
 "New check I6 in D7: a library virtual tour, makerspace, innovation lab, media or recording studio, or learning commons.",
 "Marks are only added from published evidence; weights are unchanged; the core now has 61 checks."]
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
with open('/srv/libra/india/v38/score_changes_v39.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','library','peer_group','score_v3_8','score_v3_9','change','rank_v3_8','rank_v3_9','group_size','band_v3_8','band_v3_9','pages_read_v3_8','pages_read_v3_9','checks_newly_evidenced']); w.writerows(changes)
with open('/srv/libra/india/v38/new_marks_evidence_v39.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','institution','check','page','evidence']); w.writerows(marklog)
print('kr20',round(kr20,3),'alpha',round(alpha,3),'new marks',len(marklog),collections.Counter(m[2] for m in marklog).most_common())
ch=[c for c in changes if c[5]!=0]; print('changed',len(ch),'up',sum(1 for c in ch if c[5]>0),'down',sum(1 for c in ch if c[5]<0))
print([s for s in D['stats'] if 'Band' in s[0] or 'KR' in s[0] or 'pages' in s[0]])
for c in changes:
    if c[0] in ('in0054','in0585','in0603','in0000','in0284'): print(c)
