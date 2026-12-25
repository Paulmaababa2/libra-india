"""LIBRA India release 4.0. (1) Linked library documents (PDF) are read for every library and existing checks tested on them.
(2) Q1 and I6 patterns widened and tested on all pages. Marks only added; everything recomputed."""
import json,re,sys,csv,collections
import numpy as np
sys.path.insert(0,'/srv/libra/india/v38'); from texts import load,clean; from rules381 import IL3_ADD,E1,I6
sys.path.insert(0,'/srv/libra/india/v40'); from rules40 import Q1_ADD,I6_ADD,guarded,NEGPLAN as NP40
sys.path.insert(0,'/srv/libra/verify/v32'); from staff_items import ITEMS as SITEMS
D=json.load(open('/srv/libra/india/v40/libra_pre40.json')); EXT=json.load(open('/srv/libra/india/v38/ext/index.json'))
old={l['key']:dict(TSC=l['TSC'],rank=l['rank'],band=l['band'],pages=len(l['pages_read'])) for l in D['libraries']}
core=D['core']; mod=D['modules']['Academic']
DOCS=json.load(open('/srv/libra/india/v40/docs/index.json'))
allit={i['id']:i for x in core for i in x['items']}
for iid,add in (('Q1',Q1_ADD),('I6',I6_ADD)):
    if add not in allit[iid]['rx']: allit[iid]['rx']+=add
LIBDOC=re.compile(r'librar|[/.]lib[/_.]|lib_|krc|libcom|central-library|clib',re.I)
NOTLIB=re.compile(r'user[ _%20-]*manual|user ?guide|installation|registration|quillbot|grammarly|drillbit|endnote|scifinder|mcgraw|mhexpress|capital|ace_|india data portal|title ?list|journal ?list|onos|ugc ?regulation|copy_?right|summaryugcreport|executive_summary|call for papers|submission-guidelines|prospectus|btech|duplicate|anti-ragging|newsletter|/cv|reccomform|check report|license ?agreement|mylo',re.I)
def DOCOK(dk,r):
    """A library document: linked from the library's pages, named as a library document in its address or link text,
    not a vendor manual, title list, institution-wide regulation or form, and mentioning the library at least twice."""
    ua=r['url']+' '+(r.get('anchor') or '')
    if not LIBDOC.search(ua) or NOTLIB.search(ua): return False
    try: T=open(f'/srv/libra/india/v40/docs/pages/{dk}.txt',encoding='utf-8').read().lower()
    except FileNotFoundError: return False
    return len(re.findall(r'librar',T))>=2
DOCITEMS={'AC1','AC2','AC4','Q1','Q2','RV5','S1','S3','S4','S5','S6','E1','I6','M9','IL3','L1','A6','R4'}
DOCSTRICT={'A6':re.compile(r'(hours|timings?|open)[^.]{0,60}?(\d{1,2}[:.]\d{2}|\d{1,2} ?(am|a\.m)|24 ?x ?7)',re.I),
 'R4':re.compile(r'plagiarism (check|detection|software|testing|scan)|drillbit|turnitin|urkund|ouriginal|ithenticate',re.I),
 'S4':re.compile(r'librar[a-z]*[^.@]{0,80}?[a-z0-9._-]+@[a-z0-9.-]+|[a-z0-9._-]*lib[a-z0-9._-]*@[a-z0-9.-]+',re.I),
 'S5':re.compile(r'staff (training|development)|training (programme|program|course)s? for (library )?(staff|professionals)|library (staff|professionals?) (attended|participated|training)|(attended|participated in)[^.]{0,80}(refresher|orientation programme|training|workshop|faculty development)',re.I),
 'S3':re.compile(r'(librarian|library assistant|professional assistant|information scientist|documentation officer)[^.]{0,120}?(\bm\.?\s?lib\.?\s?(i\.?\s?)?sc\b|\bmlisc?\b|ph\.?\s?d\.?[^.]{0,25}librar|ugc[- ]?net)|(\bm\.?\s?lib\.?\s?(i\.?\s?)?sc\b|\bmlisc?\b|ph\.?\s?d\.?[^.]{0,25}library)[^.]{0,120}?(librarian|library assistant|professional assistant)',re.I)}
WIDE={'Q1':Q1_ADD.lstrip('|'),'I6':I6_ADD.lstrip('|')}
NEG=re.compile(r'chair|attended|participat|presented|paper|award|proceedings|delegate|resource person|isbn|edited|editor|\brank|achiev|milestone|prestigious',re.I)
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
    if iid in SRX:
        for m in SRX[iid].finditer(Tl):
            if iid=='S3' and re.search(r'student|course|programme|program|admission|seat|syllabus',Tl[m.end():m.end()+40]): continue
            if NP40.search(Tl[max(0,m.start()-90):m.end()+90]): continue
            return m
        return None
    C=clean(T)
    if iid=='M9':
        for m in re.finditer(rx,C,re.I):
            if NEG.search(C[max(0,m.start()-100):m.start()]) or NEGIN.search(m.group(0)) or NP40.search(C[max(0,m.start()-90):m.end()+90]): continue
            return m
        return None
    return guarded(iid,rx,C,u)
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
    for dk,r in DOCS.items():
        if r['key']!=k or not r.get('used') or not DOCOK(dk,r): continue
        try: T=re.sub(r'\s+',' ',open(f'/srv/libra/india/v40/docs/pages/{dk}.txt',encoding='utf-8').read())
        except FileNotFoundError: continue
        texts.append((r['url'],T,T.lower(),'doc40'))
    def give(iid,src,u,ex):
        ex=re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\ufffe\uffff]',' ',ex)
        l['marks'][iid]=1; l['evidence'][f'{src}:{iid}']=ex[:240]+' [page: '+u+']'; new.append(iid); marklog.append([k,l['name'],iid,u,ex[:200]])
    for src,items in [('Core',[i for x in core for i in x['items']]),('Academic',mod)]:
        for it in items:
            iid=it['id']
            if l['marks'].get(iid) or iid in SOC: continue
            for u,T,Tl,kind in texts:
                if iid in WIDE:
                    C=clean(T); m=None
                    for mm in re.finditer(WIDE[iid],C,re.I):
                        if not NP40.search(C[max(0,mm.start()-90):mm.end()+90]): m=mm; break
                    if m: give(iid,src,u,'… '+C[max(0,m.start()-70):m.end()+70]+' …'); break
                    if kind!='doc40': continue
                if kind!='doc40' or iid not in DOCITEMS: continue
                if iid in DOCSTRICT:
                    C=clean(T); m=None
                    for mm in DOCSTRICT[iid].finditer(C):
                        if NP40.search(C[max(0,mm.start()-90):mm.end()+90]) or re.search(r'no provision|not (allowed|permitted)',C[max(0,mm.start()-60):mm.end()+60],re.I): continue
                        if iid=='S3' and re.search(r'student|course|syllabus|admission|publication|paper',C[mm.start():mm.end()+40],re.I): continue
                        m=mm; break
                    if m: give(iid,src,u,'… '+C[max(0,m.start()-70):m.end()+70]+' …'); break
                    continue
                if iid=='M9' and re.search(r'librarian|staff|profile|team|/head/|faculty|people',u,re.I): continue
                m=ghit(iid,it.get('rx'),T,Tl,u)
                if m:
                    TT=Tl if iid in SRX else clean(T)
                    give(iid,src,u,'… '+clean(TT[max(0,m.start()-70):m.end()+70])+' …'); break
    for it in [i for x in core for i in x['items']]+mod: l['marks'].setdefault(it['id'],0)
    l['pages_read']=list(dict.fromkeys(list(l['pages_read'])+[u for u,_,_,kd in texts if kd=='doc40']))
    dims={x['id']:100*sum(l['marks'].get(i['id'],0) for i in x['items'])/len(x['items']) for x in core}
    csi=sum(dims[x]*W[x] for x in W)/sum(W.values()); tmi=100*sum(l['marks'].get(i['id'],0) for i in mod)/len(mod)
    tsc=D['framework']['core_share']*csi+D['framework']['module_share']*tmi
    l['dims']={a:r1(v) for a,v in dims.items()}; l['CSI']=r1(csi); l['TMI']=r1(tmi); l['TSC']=r1(tsc); l['band']=band(l['TSC'])
    l['heads']={h['id']:round(sum(W[x]*l['dims'][x] for x in h['dims'])/h['weight'],1) for h in D['heads']}
    l['new_marks_v39']=l.get('new_marks_v39',[]); l['new_marks_v40']=new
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
    o=old[l['key']]; changes.append([l['key'],l['name'],l['type'],o['TSC'],l['TSC'],round(l['TSC']-o['TSC'],1),o['rank'],l['rank'],l['n'],o['band'],l['band'],o['pages'],len(l['pages_read']),' '.join(l['new_marks_v40'])])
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
NDOC=sum(1 for dk,r in DOCS.items() if r.get('used') and DOCOK(dk,r)); NDL=len({r['key'] for dk,r in DOCS.items() if r.get('used') and DOCOK(dk,r)})
S=[x for x in S if not x[0].startswith('Release 4.0')]+[['Release 4.0: library documents (PDF) read',NDOC],['Release 4.0: libraries with a library document read',NDL],
   ['Release 4.0: linked documents with no text layer (scanned, not read)',sum(1 for r in DOCS.values() if 'scanned' in (r.get('note') or ''))]]
for a_,b_ in [['Libraries showing conferences or seminars (M9)','M9'],['Libraries showing professional association engagement (M10)','M10'],['Libraries showing user interaction and engagement (E1)','E1'],['Libraries showing a virtual tour, makerspace or learning commons (I6)','I6']]:
    S=[[x[0],sum(1 for l in libs if l['marks'].get(b_))] if x[0]==a_ else x for x in S]
D['stats']=S
F=D['framework']; F['version']='4.0'; F['date']='2026-12-24'
F['changes_from_3_9']=[
 f"Library documents linked from the pages already read (handbooks, annual reports, policies, rules, staff and committee lists) are now read as evidence for every library under one rule; {NDOC} PDF documents were read for {NDL} libraries. Scanned documents without a text layer are listed as unreadable; no OCR is used.",
 "Check Q1 now also recognises the wording 'Advisory Committee for the Library'.",
 "Check I6 now also recognises a 'Virtual Library Tour'.",
 "A global reference benchmark reads five research libraries outside India (MIT, Cambridge, Toronto, UCLA, HKU) with the same patterns. They are not scored or ranked. A check met by at least four of the five is labelled a global must-have; India-specific checks are not applicable.",
 "Each profile offers a live re-check of the library's home page for checks not yet seen. It does not change the published score, which changes only at the next capture.",
 "Marks are only added from published evidence; weights are unchanged; the core still has 61 checks."]
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
with open('/srv/libra/india/v40/score_changes_v40.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','library','peer_group','score_v3_9','score_v4_0','change','rank_v3_9','rank_v4_0','group_size','band_v3_9','band_v4_0','pages_read_v3_9','pages_read_v4_0','checks_newly_evidenced']); w.writerows(changes)
with open('/srv/libra/india/v40/new_marks_evidence_v40.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','institution','check','page','evidence']); w.writerows(marklog)
print('kr20',round(kr20,3),'alpha',round(alpha,3),'new marks',len(marklog),collections.Counter(m[2] for m in marklog).most_common())
ch=[c for c in changes if c[5]!=0]; print('changed',len(ch),'up',sum(1 for c in ch if c[5]>0),'down',sum(1 for c in ch if c[5]<0))
print([s for s in D['stats'] if 'Band' in s[0] or 'KR' in s[0] or 'pages' in s[0]])
for c in changes:
    if c[0] in ('in0054','in0585','in0603','in0000','in0284'): print(c)
