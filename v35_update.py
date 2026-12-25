"""LIBRA India release 3.5.
(1) Outreach (D6) gains two items: M9 conferences, seminars or symposia organised by the library; M10 engagement with
    professional associations (ILA, IASLIC, CALIBER and similar). M10 is also given, with the source, to libraries
    recorded as hosts of the ILA annual conference or the INFLIBNET CALIBER convention in 2016-2027.
(2) Every library is re-read: main page + v3.4 linked pages + subcrawl2 pages (library home above the scored page,
    the library's own e-library portal on another domain, JS pages rendered in a browser). Marks are only added, never removed.
(3) 18 libraries found by the register re-check are scored by the same rules.
(4) Everything depending on marks is recomputed. Baseline: libra_v34_final.json (v3.4 values for the change log)."""
import json,re,sys,csv,collections
import numpy as np
sys.path.insert(0,'/srv/libra/verify/v32'); from staff_items import ITEMS as SITEMS
from urllib.parse import urlparse
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
B=json.load(open('/srv/libra/india/libra_v34_final.json'))
IDX=json.load(open('/srv/libra/india/subcrawl/index.json')); PG='/srv/libra/india/subcrawl/pages'
IDX2=json.load(open('/srv/libra/india/subcrawl2/index.json')); PG2='/srv/libra/india/subcrawl2/pages'
_ns={}; _src=open('/srv/libra/india/subcrawl/subcrawl.py').read()
exec('import re\nfrom urllib.parse import urlparse\n'+_src[_src.index('def host'):_src.index('def pick')], _ns); scope_ok=_ns['scope_ok']
old={l['key']:dict(TSC=l['TSC'],rank=l['rank'],n=l['n'],band=l['band'],pages=len(l.get('pages_read') or [l['url']])) for l in B['libraries']}
core=D['core']; mod=D['modules']['Academic']
# ---- (1) two new D6 items
D6=next(x for x in core if x['id']=='D6')
D6['items']=[i for i in D6['items'] if i['id'] not in ('M9','M10')]
if True:
    D6['items']+= [
     dict(id='M9',label='Conferences, seminars or symposia organised or hosted by the library',hi='पुस्तकालय द्वारा आयोजित सम्मेलन, संगोष्ठी या परिसंवाद',
          rx=r'\blibrar(y|ies)\b[^.]{0,80}?\b(organi[sz]|host|conduct)(e|ed|es|ing|s)?\b[^.]{0,80}?\b(conference|seminar|symposium|symposia|convention|colloquium|conclave|lecture series)|\b(conference|seminar|symposium|convention)[^.]{0,150}?\b(organi[sz]ed|hosted|conducted)\s+by\s+(the\s+)?[^.]{0,60}?\blibrar|\b(conference|seminar|symposium|convention)\s+on\s+[^.]{0,80}?\blibrar',
          std='ACRL Standards for Libraries in Higher Education, 2026 revision (indicator 9.2: engaging events such as lecture series and workshops)'),
     dict(id='M10',label='Professional association engagement (ILA, IASLIC, CALIBER and similar)',hi='व्यावसायिक संघ से जुड़ाव (ILA, IASLIC, CALIBER आदि)',
          rx=r'indian library association|\biaslic\b|\bmanlibnet\b|\biatlis\b|\bkelpro\b|\bifla\b|\bcaliber[- ]?(19|20)\d\d|\bplanner[- ]?(19|20)\d\d|\bila\b.{0,40}?(award|conference|convention|member)|(award|conference|member).{0,40}?\bila\b|inflibnet convention',
          std='ACRL Standards for Libraries in Higher Education, 2026 revision (indicators 8.4 and 9.1: contribution to the profession; collaboration with professional organisations)')]
    if 'ACRL' not in D6['std']: D6['std']+='; ACRL Standards for Libraries in Higher Education 2026 (Principle 9, Campus and external relations)'
HOSTS={'in0281':("62nd ILA International Conference, Karnataka State Women's University, Vijayapura, 9-11 February 2017",'https://ilaindia.co.in/pdf/listofpublications.pdf'),
 'in0002':('63rd ILA International Conference, Babasaheb Bhimrao Ambedkar University, Lucknow, 23-25 November 2017','https://ilaindia.co.in/pdf/listofpublications.pdf'),
 'in0460':('65th ILA International Conference, Sant Gadge Baba Amravati University, 26-28 February 2021','https://ilaindia.co.in/pdf/listofpublications.pdf'),
 'in0501':('14th International CALIBER (INFLIBNET convention) in collaboration with Sri Venkateswara University, Tirupati, 17-19 November 2025','https://www.inflibnet.ac.in/convention/caliber.php')}
D['association_hosts']=[dict(key=k,event=e,source=u) for k,(e,u) in HOSTS.items()]+[
 dict(key='in0055',event='72nd Annual ILA Conference (FLARE 2027), Indira Gandhi Memorial Library, University of Hyderabad, 7-9 January 2027',source='https://ilaindia.co.in/pdf/brochure72Conference.pdf',note='not scored: library site refuses access from outside India'),
 dict(key='in0210',event='66th ILA International Conference, Gulbarga University Library, Kalaburagi, 2021',source='https://ilaindia.co.in/pdf/listofpublications.pdf',note='not scored: no library page found'),
 dict(key='in0469',event='61st ILA International Conference, Saurashtra University Library, 2016',source='https://ilaindia.co.in/pdf/listofpublications.pdf',note='not scored: no library page found')]
SOCP=[('M1',r'facebook\.com'),('M2',r'//x\.com|twitter\.com'),('M3',r'instagram\.com'),('M4',r'youtube\.com'),('M5',r'linkedin\.com'),
      ('M6',r'whatsapp\.com/channel|t\.me/|flickr\.com|pinterest\.com|bsky\.app|threads\.net|kooapp\.com')]
SOCX=re.compile(r"(facebook\.com|//x\.com|twitter\.com|instagram\.com|youtube\.com|linkedin\.com|whatsapp\.com/channel|t\.me|flickr\.com|pinterest\.com|bsky\.app|threads\.net|kooapp\.com)/[^\s)\"'?#]*",re.I)
SOC={i for i,_ in SOCP}
SRX={i:re.compile(rx) for i,_,_,rx in SITEMS}
def norm(t): return re.sub(r'\s+',' ',t)
def clean(t):
    t=re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',t); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
    t=re.sub(r'https?://\S+',' ',t); t=re.sub(r'[*#|\\_`>]+',' ',t); t=re.sub(r'[\[\]()]+',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def strict_ok(T):
    t=re.sub(r'\]\([^)]*\)',']',T); t=re.sub(r'https?://\S+',' ',t).lower()
    return len(re.findall(r'librar|पुस्तकालय|ग्रंथालय',t))>=5 and not re.search(r'page not found|\b404\b|not found|error page',t[:250])
NEG=re.compile(r'attended|participat|presented|paper|award|proceedings|delegate|resource person|isbn|edited|editor|\brank|achiev|milestone|prestigious',re.I)
NEGIN=re.compile(r'proceedings|repository|full-text|articles|e-?books|exhibition|display|\b(hall|room|auditorium)s?\b',re.I)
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
gain_core={i['id']:0.75*x['weight']/len(x['items']) for x in core for i in x['items']}
gain_mod={i['id']:25/len(mod) for i in mod}
order=[i['id'] for x in core for i in x['items']]+[i['id'] for i in mod]
bands=sorted(D['framework']['bands'],key=lambda b:-b[0])
def band(v): return next(n for t,n in bands if v>=t)
def r1(v): return float(np.floor(v*10+0.5+1e-9)/10)
changes=[]; audit=[]; marklog=[]
for l in D['libraries']:
    k=l['key']; isnew=bool(l.get('new_v35'))
    if isnew: l['marks']={}; l['evidence']={}
    texts=[]
    try: T=norm(open(f'/srv/libra/india/caps/{k}.txt',encoding='utf-8').read()); texts.append((l['url'],T,T.lower(),'main'))
    except FileNotFoundError: pass
    for r in IDX.get(k,[]):
        if r['used'] and (r['final'].rstrip('/')==r['url'].rstrip('/') or scope_ok(r['final'],l,r['anchor'])):
            try: T=norm(open(f"{PG}/{k}_{r['n']:02d}.txt",encoding='utf-8').read()); texts.append((r['final'],T,T.lower(),'v34'))
            except FileNotFoundError: pass
    seen={u.rstrip('/').lower() for u,*_ in texts}; kinds=collections.Counter(); rendered=0
    for r in IDX2.get(k,[]):
        if not r['used']: continue
        u=r['final']
        if u.rstrip('/').lower() in seen: continue
        try: T=open(f"{PG2}/{k}_{r['n']:02d}.txt",encoding='utf-8').read()
        except FileNotFoundError: continue
        if r['kind']=='library_home' and not strict_ok(T): continue
        T=norm(T); seen.add(u.rstrip('/').lower()); texts.append((u,T,T.lower(),r['kind'])); kinds[r['kind']]+=1; rendered+=bool(r.get('rendered'))
    l['pages_read']=list(dict.fromkeys(u for u,*_ in texts)) or [l['url']]
    new=[]
    def give(iid,src,u,ex):
        l['marks'][iid]=1; l['evidence'][f'{src}:{iid}']=ex[:240]+' [page: '+u+']'; new.append(iid); marklog.append([k,l['name'],iid,u,ex[:200]])
    for src,items in [('Core',[i for x in core for i in x['items']]),('Academic',mod)]:
        for it in items:
            iid=it['id']
            if l['marks'].get(iid) or iid in SOC: continue
            for u,T,Tl,_ in texts:
                if iid=='M9' and re.search(r'librarian|staff|profile|team|/head/|faculty|people',u,re.I): continue  # CV pages describe a person, not the library
                m=hit(iid,it.get('rx'),T,Tl)
                if m:
                    TT=clean(T) if iid in ('M9','M10') else T
                    a,b=max(0,m.start()-70),min(len(TT),m.end()+70)
                    give(iid,src,u,'… '+clean(TT[a:b])+' …'); break
    if k in HOSTS and not l['marks'].get('M10'):
        e,u=HOSTS[k]; give('M10','Core',u,'Listed as host: '+e)
    # social: main page of new libraries, plus the library home and the library's own portal
    socs=[s for s in (l.get('social') or '').split('; ') if s]
    for u,T,Tl,kind in texts:
        if kind in ('library_home','portal') or (isnew and kind=='main'):
            for m in SOCX.finditer(T):
                g=m.group(0)
                if re.search(r'share|intent|sharer',g,re.I): continue
                s=g.split('//',1)[-1].lower() if g.startswith('//') else g.lower()
                if s not in socs: socs.append(s)
    l['social']='; '.join(socs)
    for iid,rx in SOCP:
        if not l['marks'].get(iid):
            hitp=[s for s in socs if re.search(rx,s if not s.startswith('x.com') else '//'+s)]
            if hitp: give(iid,'Core',l['url'] if isnew else l['pages_read'][-1] if False else next((u for u,T,_,kd in texts if hitp[0].split('/')[0] in T.lower()),l['url']),'Platform link: '+hitp[0])
    for it in [i for x in core for i in x['items']]+mod: l['marks'].setdefault(it['id'],0)
    dims={}
    for x in core:
        its=[i['id'] for i in x['items']]; dims[x['id']]=100*sum(l['marks'].get(i,0) for i in its)/len(its)
    csi=sum(dims[x['id']]*x['weight'] for x in core)/sum(x['weight'] for x in core)
    tmi=100*sum(l['marks'].get(i['id'],0) for i in mod)/len(mod)
    tsc=D['framework']['core_share']*csi+D['framework']['module_share']*tmi
    l['dims']={a:r1(v) for a,v in dims.items()}; l['CSI']=r1(csi); l['TMI']=r1(tmi); l['TSC']=r1(tsc); l['band']=band(l['TSC'])
    l['new_marks_v35']=new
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
    flags=[]
    if kinds['library_home']: flags.append('start page was not the library home')
    if kinds['portal']: flags.append('library portal on another domain')
    if rendered: flags.append('page needed a browser to render')
    if len(l['pages_read'])==1: flags.append('still read on one page only')
    l['audit_v35']=dict(pages=len(l['pages_read']),library_home=kinds['library_home'],portal=kinds['portal'],library_pages=kinds['library_page'],rendered=rendered,flags=flags)
for ty in D['type_order']:
    G=[l for l in D['libraries'] if l['type']==ty]; n=len(G)
    for l in G:
        lo=1+sum(1 for x in G if x['TSC']>l['TSC']); hi=sum(1 for x in G if x['TSC']>=l['TSC'])
        l.update(rank=lo,rank_lo=lo,rank_hi=hi,n=n,pct=round(100*(n-lo)/(n-1),1) if n>1 else 100.0)
        l['core_rank']=1+sum(1 for x in G if x['CSI']>l['CSI'])
D['libraries'].sort(key=lambda l:(D['type_order'].index(l['type']),l['rank'],l['name']))
for l in D['libraries']:
    o=old.get(l['key']); a=l['audit_v35']
    changes.append([l['key'],l['name'],l['type'],o['TSC'] if o else '',l['TSC'],round(l['TSC']-o['TSC'],1) if o else '',o['rank'] if o else '',l['rank'],l['n'],o['band'] if o else '',l['band'],' '.join(l['new_marks_v35'])])
    audit.append([l['key'],l['name'],l['library'],l['type'],l['state'],'Added in 3.5' if l.get('new_v35') else 'Scored in 3.4',l['url'],o['pages'] if o else '',a['pages'],a['library_home'],a['portal'],a['library_pages'],a['rendered'],
       '; '.join(a['flags']),' '.join(l['new_marks_v35']),'Yes' if l['marks'].get('M9') else 'No','Yes' if l['marks'].get('M10') else 'No',o['TSC'] if o else '',l['TSC'],o['band'] if o else '',l['band'],o['rank'] if o else '',l['rank'],l['n']])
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
D['live_check']['n']=len(ov); D['live_check']['mean_abs_diff']=round(float(np.mean([abs(r['diff']) for r in ov])),1)
D['live_check']['spearman_rho']=round(float(np.corrcoef(rankdata([r['audited_TSC'] for r in ov]),rankdata([r['live_TSC'] for r in ov]))[0,1]),3)
cov=collections.Counter(r['status'] for r in D['register']); D['coverage']=dict(cov)
nadd=sum(1 for l in libs if l.get('new_v35'))
D['stats']=[['Government institutions listed',len(D['register'])],['Libraries scored',len(libs)]]+[[f"{t['type']} scored (of {t['listed']} listed)",t['n']] for t in ts]+[
 ['Core items',len(core_ids)],['Core dimensions',len(core)],[f'KR-20, {len(core_ids)} core items (academic libraries)',round(float(kr20),3)],[f"Cronbach alpha, {len(core)} core dimensions (academic libraries)",round(float(alpha),3)],
 ['Bands: Exemplary / Strong / Developing / Emerging',' / '.join(str(sum(1 for l in libs if l['band']==b)) for b in ['Exemplary','Strong','Developing','Emerging'])],
 ['Library pages stating holdings',sum(1 for l in libs if l['holdings'])],
 ['Libraries read on more than one page',sum(1 for l in libs if len(l['pages_read'])>1)],['Library pages read in total',sum(len(l['pages_read']) for l in libs)],
 ['Libraries added in release 3.5',nadd],['Libraries showing conferences or seminars (M9)',sum(1 for l in libs if l['marks'].get('M9'))],
 ['Libraries showing professional association engagement (M10)',sum(1 for l in libs if l['marks'].get('M10'))]]
blk=sum(1 for r in D['register'] if r['status'].startswith('Library site refuses'))
dup=sum(1 for r in D['register'] if r['status'].startswith('Same library page'))
rej=sum(1 for r in D['register'] if r.get('recheck_v35'))
chk=[c for c in D['checks'] if c[0] not in cov and not c[0].startswith(('Institutions on the register','Libraries matched','Item agreement','Mean absolute','Release 3.5'))]
chk=[c for c in chk if not any(c[0].startswith(s) for s in ('Website not reachable','Scored','No library page','No website','Library page too short','Page found','Only the institution','Library site refuses','Same library page'))]
D['checks']=chk[:2]+[['Institutions on the register',len(D['register'])]]+[[a,b] for a,b in cov.most_common()]+[
 ['Libraries matched with the earlier hand audit',len(ov)],['Item agreement with the hand audit',D['live_check']['overall_item_agreement']],
 ['Mean absolute score difference from the hand audit',D['live_check']['mean_abs_diff']]]+chk[2:]+[
 ['Release 3.5 register re-check: libraries added',nadd],['Release 3.5 register re-check: sites refusing access from outside India',blk],
 ['Release 3.5 register re-check: institution listed twice',dup],['Release 3.5 register re-check: page found but rejected',rej],
 ['Release 3.5 library home, portal and rendered pages','Library home above the scored page, the library e-library portal on another domain, and pages that need a browser, read for every library by one rule']]
F=D['framework']; F['version']='3.5'; F['date']='2026-12-24'
F['changes_from_3_4']=['Outreach (D6) gains two checks: M9 conferences, seminars or symposia organised by the library, and M10 engagement with professional associations such as ILA, IASLIC and CALIBER. Libraries recorded by ILA or INFLIBNET as hosts of the ILA annual conference or the CALIBER convention (2016 to 2027) receive M10 with the source.',
 "Every library was read again: the library home above the scored page, the library's own e-library portal on another domain, and pages that only show their content in a browser are now read by one rule for all libraries.",
 '18 libraries found by a re-check of the register are scored by the same rules; 4 library sites refuse access from outside India and are listed, not scored.',
 'Marks are only added from published evidence; no mark is entered or assumed by hand. Weights and the other checks are unchanged.']
D['captured_v35']='2026-12-24'
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
with open('/srv/libra/india/score_changes_v35.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','library','peer_group','score_v3_4','score_v3_5','change','rank_v3_4','rank_v3_5','group_size_v3_5','band_v3_4','band_v3_5','items_newly_evidenced']); w.writerows(changes)
with open('/srv/libra/india/library_audit_v35.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','institution','library','peer_group','state','status','scored_page','pages_read_v3_4','pages_read_v3_5','library_home_pages','portal_pages','other_library_pages','rendered_pages','audit_flags','items_newly_evidenced','M9_conferences','M10_associations','score_v3_4','score_v3_5','band_v3_4','band_v3_5','rank_v3_4','rank_v3_5','group_size']); w.writerows(audit)
with open('/srv/libra/india/new_marks_evidence_v35.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['library_id','institution','item','page','evidence']); w.writerows(marklog)
print('libs',len(libs),'kr20',round(kr20,3),'alpha',round(alpha,3)); print(D['stats'][-8:])
ch=[c for c in changes if c[5]!='' and c[5]!=0]; print('changed',len(ch),'up',sum(1 for c in ch if c[5]>0),'down',sum(1 for c in ch if c[5]<0))
for c in changes:
    if c[0] in ('in0054','in0585','in0597','in0035','in0281','in0501'): print(c)
