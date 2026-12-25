import json, re, difflib, random, sys
from urllib.parse import urlparse
from collections import Counter, defaultdict
import numpy as np
def rankdata(a):
    a=np.asarray(a,float); o=a.argsort(kind='mergesort'); r=np.empty(len(a)); r[o]=np.arange(1,len(a)+1)
    for v in np.unique(a):
        m=a==v; r[m]=r[m].mean()
    return r
class _R:
    def __init__(s,c): s.correlation=c
def spearmanr(x,y): return _R(float(np.corrcoef(rankdata(x),rankdata(y))[0,1]))
sys.path.insert(0,'/srv/libra/glpir-site/build')
SITE='/srv/libra/glpir-site/'
G=json.load(open(SITE+'build/previous/glpir_global.json'))
FW=json.load(open('/srv/libra/verify/framework_v3.json'))
GEO=json.load(open('/srv/libra/india/geo.json'))
geo=lambda i:{k:GEO[i][k] for k in ('lat','lon','geo_src','approx','state_only') if k in GEO.get(i,{})}
S=json.load(open('/srv/libra/india/scored.json'))
P=json.load(open('/srv/libra/india/plans.json'))
NIRF=json.load(open('/srv/libra/india/nirf2025_lists.json'))
REG=json.load(open('/srv/libra/india/registry.json'))
def clean(t):
    t=re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',t); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
    t=re.sub(r'https?://\S+',' ',t); t=re.sub(r'[*#|\\_`>]+',' ',t); t=re.sub(r'[\[\]()]+',' ',t)
    t=re.sub(r'\s+',' ',t).strip(); return ('… '+t.split(' ',1)[1]+' …') if ' ' in t else t
SHORT={'Institutes of National Importance: technology and science':'Technology institutes','Institutes of National Importance: management':'Management institutes',
 'Institutes of National Importance: medicine and health':'Medical institutes','Institutes of National Importance: specialised':'Specialised institutes',
 'Central universities':'Central universities','State universities':'State universities',
 'National and state library bodies':'Library bodies'}
ORDER=list(SHORT.values())
DEF={'Technology institutes':'Institutes of National Importance in engineering, technology and science (IITs, NITs, IIITs, IISERs, and IISc), funded by the Government of India.',
 'Management institutes':'Indian Institutes of Management, Institutes of National Importance under the IIM Act 2017.',
 'Medical institutes':'AIIMS, PGIMER, JIPMER and other Institutes of National Importance in medicine and health.',
 'Specialised institutes':'Other Institutes of National Importance: planning and architecture, statistics, design, petroleum, pharmaceutical education and similar fields.',
 'Central universities':'Universities established by Acts of Parliament and listed by the UGC as Central Universities.',
 'State universities':'Universities established by State Acts and listed by the UGC as State (public) Universities. State private universities are excluded.',
 'Library bodies':'National, state and specialised government libraries: the National Library of India, state central libraries, Ministry of Culture and research council libraries. Their remits differ, so read their places with care.'}
ALIAS={'bhu':'banaras hindu university','ism':'indian school mines','banglore':'bangalore','bengaluru':'bangalore'}
GENERIC={'indian institute technology','institute national technology','university','indian institute management'}
def _k(s):
    s=re.sub(r'[^a-z ]',' ',s); s=' '.join(ALIAS.get(w,w) for w in s.split())
    s=re.sub(r'\b(the|of|and|at|in)\b',' ',s); return ' '.join(sorted(s.split()))
def nm(s):
    s=re.sub(r'\[[^\]]*\]','',s).lower().replace('&',' and ')
    ks={_k(re.sub(r'\(.*?\)',' ',s)),_k(s.replace('(',' ').replace(')',' '))}
    return {k for k in ks if k and k not in GENERIC}
nirf_idx=[(lst,e) for lst,es in NIRF.items() for e in es]
for _,e in nirf_idx: e['_k']=nm(e['name'])
def nirf_for(name):
    k=nm(name); out=[]
    for lst,e in nirf_idx:
        k2=e['_k']
        if k & k2: out.append(dict(list=lst,score=e['score'],rank=e['rank'],nirf_name=e['name']))
    return out
def libtitle(r):
    nm0=re.sub(r'\[[^\]]*\]','',r['name']).strip()
    t=(r.get('library_title') or '').strip()
    t=re.split(r'\s+[|\-\u2013:\u00bb]\s+',t)[0].strip() if t else ''
    t=re.sub(r'^(about|welcome to)\s+(the\s+)?','',t,flags=re.I).strip()
    if (not t or len(t)<4 or t.lower() in ('library','home','welcome','university library','libraries','the library','index')
        or re.match(r'(the )?official website',t,re.I) or t.lower()==nm0.lower()):
        t=nm0 if 'librar' in nm0.lower() else nm0+' Library'
    return t[:110]
EXCLUDE={r['id']:'Page found was a departmental library, not the central library' for r in S if 'anaesthesia-library' in (r.get('library_url') or '')}
print('excluded',EXCLUDE)
libs=[]
for r in S:
    if 'TSC' not in r or r['id'] in EXCLUDE: continue
    ty=SHORT[r['group']]
    ev={k:clean(v) for k,v in (r.get('evidence') or {}).items()}
    libs.append(dict(key=r['id'],name=re.sub(r'\[[^\]]*\]','',r['name']).strip(),library=libtitle(r),parent=r['name'],state=r.get('state') or '',
      funding=r.get('funding') or '',type=ty,module=r['module'],url=r['library_url'],home=r.get('home_final') or r['website'],
      method=r.get('method',''),captured=r.get('utc',''),chars=int(r.get('chars') or 0),dims={k:(round(v,1) if v is not None else None) for k,v in r['dims'].items()},geo=geo(r['id']),
      CSI=round(float(r['CSI']),1),TMI=round(float(r['TMI']),1),TSC=round(float(r['TSC']),1),band=r['band'],
      marks=r['marks'],evidence=ev,social=r.get('social') or '',plan=P[r['id']],holdings=r.get('holdings') or {},
      nirf=nirf_for(r['name']),source=r.get('source','')))
ABBR=[('Indian Institute of Science Education and Research','IISER'),('Indian Institute of Information Technology, Design and Manufacturing','IIITDM'),('Indian Institute of Information Technology','IIIT'),
 ('Indian Institute of Technology','IIT'),('Indian Institute of Management','IIM'),('All India Institute of Medical Sciences','AIIMS'),('National Institute of Technology','NIT'),
 ('National Institute of Pharmaceutical Education and Research','NIPER'),('National Institute of Design','NID'),('School of Planning and Architecture','SPA'),('Central University of','CU')]
for l in libs:
    sh=l['name']
    for a,b in ABBR: sh=sh.replace(a,b)
    sh=re.sub(r'^(IISER|IIITDM|IIIT|IIT|IIM|AIIMS|NIT|NIPER|NID|SPA),\s*',r'\1 ',sh).replace('The Indira','Indira')
    l['short']=sh
# competition ranking within group
for ty in ORDER:
    g=sorted([l for l in libs if l['type']==ty],key=lambda l:-l['TSC']); n=len(g)
    for l in g:
        lo=1+sum(1 for x in g if x['TSC']>l['TSC']); hi=sum(1 for x in g if x['TSC']>=l['TSC'])
        l.update(rank=lo,rank_lo=lo,rank_hi=hi,n=n,pct=round(100*(n-lo)/(n-1),1) if n>1 else 100.0)
    gc=sorted(g,key=lambda l:-l['CSI'])
    for l in g: l['core_rank']=1+sum(1 for x in g if x['CSI']>l['CSI'])
libs.sort(key=lambda l:(ORDER.index(l['type']),l['rank'],l['name']))
print('NIRF matches:'); [print(' ',l['name'],'->',[(m['list'],m['nirf_name']) for m in l['nirf']]) for l in libs if l['nirf']]
# summaries
ts=[]
for ty in ORDER:
    g=[l for l in libs if l['type']==ty]
    reg=[r for r in S if SHORT[r['group']]==ty]
    ts.append(dict(type=ty,listed=len(reg),n=len(g),mean_CSI=round(np.mean([l['CSI'] for l in g]),1),mean_TMI=round(np.mean([l['TMI'] for l in g]),1),
      mean_TSC=round(np.mean([l['TSC'] for l in g]),1),median_TSC=round(float(np.median([l['TSC'] for l in g])),1),max_TSC=max(l['TSC'] for l in g)))
core_ids=[(d['id'],i['id'],i['label']) for d in FW['core'] for i in d['items']]
acad=[l for l in libs if l['module']=='Academic']
X=np.array([[l['marks'].get(i,0) for _,i,_ in core_ids] for l in acad],float)
k=X.shape[1]; pq=(X.mean(0)*(1-X.mean(0))).sum(); kr20=k/(k-1)*(1-pq/X.sum(1).var(ddof=0))
Dm=np.array([[l['dims'][d['id']] for d in FW['core']] for l in acad]); kd=Dm.shape[1]
alpha=kd/(kd-1)*(1-Dm.var(0,ddof=1).sum()/Dm.sum(1).var(ddof=1))
ci=[]
for j,(dim,i,lab) in enumerate(core_ids):
    row=dict(item=i,label=lab,dimension=dim,prevalence_all=round(float(np.mean([l['marks'][i] for l in libs if i in l['marks']])),3))
    tot=X.sum(1)-X[:,j]; row['corrected_item_total_r']=round(float(np.corrcoef(X[:,j],tot)[0,1]),2) if X[:,j].std()>0 else None
    for ty in ORDER:
        vv=[l['marks'][i] for l in libs if l['type']==ty and i in l['marks']]; row['p_'+ty]=round(float(np.mean(vv)),2) if vv else None
    ci.append(row)
# coverage register
STAT={'captured':'Scored','homepage_unreachable':'Website not reachable on capture date','library_page_not_found':'No library page found from the homepage',
      'no_website_in_source':'No website in the official list'}
QUAL={'thin':'Library page too short to judge (under 1,500 characters)','not_library_content':'Page found was not about the library','homepage_not_library':'Only the institution homepage was reachable'}
scored_ids={l['key'] for l in libs}
register=[]
for r in S:
    st='Scored' if r['id'] in scored_ids else EXCLUDE[r['id']] if r['id'] in EXCLUDE else (QUAL.get(r.get('quality')) if r['status']=='captured' else STAT[r['status']])
    register.append(dict(id=r['id'],name=re.sub(r'\[[^\]]*\]','',r['name']).strip(),state=r.get('state') or '',type=SHORT[r['group']],funding=r.get('funding') or '',
      website=r.get('website') or '',geo=geo(r['id']),library_url=r.get('library_url') or '',status=st,checked=r.get('utc') or '',source=r.get('source') or ''))
cov=Counter(x['status'] for x in register)
# hand audit overlap
host=lambda u:(urlparse(u or '').netloc or '').lower().replace('www.','')
reg_dom=lambda u:'.'.join(host(u).split('.')[-3:]) if host(u).endswith(('.ac.in','.gov.in','.nic.in','.res.in','.edu.in','.org.in')) else '.'.join(host(u).split('.')[-2:])
byd={}
for l in libs: byd.setdefault(reg_dom(l['url']),l)
live_rows=[]
for o in G['libraries']:
    if o.get('country')!='India': continue
    m=byd.get(reg_dom(o['url']))
    if not m: continue
    ids=[i for i in o['marks'] if i in m['marks']]
    agree=np.mean([1 if (o['marks'].get(i,0)>0)==(m['marks'].get(i,0)>0) else 0 for i in ids]) if o['type']==m['module'] else None
    live_rows.append(dict(key=m['key'],name=o['name'],type=m['type'],audited_TSC=o['TSC'],live_TSC=m['TSC'],diff=round(m['TSC']-o['TSC'],1),item_agreement=round(float(agree),2) if agree is not None else None))
print('overlap',[(r['name'],r['audited_TSC'],r['live_TSC'],r['item_agreement']) for r in live_rows])
# criterion vs NIRF
rng=np.random.default_rng(2026); crit=[]
for lst in NIRF:
    pairs=[(l,m) for l in libs for m in l['nirf'] if m['list']==lst]
    if len(pairs)<5: continue
    y=np.array([m['score'] for _,m in pairs])
    for meas in ('TSC','CSI','TMI'):
        x=np.array([l[meas] for l,_ in pairs]); rho=spearmanr(x,y).correlation
        rx=rankdata(x);ry=rankdata(y);ry=(ry-ry.mean())/ry.std();rx=(rx-rx.mean())/rx.std()
        PM=np.array([rng.permutation(rx) for _ in range(5000)]);perm=(PM*ry).mean(1)
        p=(1+int((np.abs(perm)>=abs(rho)-1e-12).sum()))/5001
        crit.append(dict(nirf_list=lst,n=len(pairs),measure=meas,spearman_rho=round(float(rho),3),permutation_p=round(float(p),3)))
print(crit)
ov=[r for r in live_rows if r['item_agreement'] is not None]
live_check=dict(n=len(ov),overall_item_agreement=round(float(np.mean([r['item_agreement'] for r in ov])),3),
   spearman_rho=round(float(spearmanr([r['audited_TSC'] for r in ov],[r['live_TSC'] for r in ov]).correlation),3),
   mean_abs_diff=round(float(np.mean([abs(r['diff']) for r in ov])),1))
stats=[['Government institutions listed',len(register)],['Libraries scored',len(libs)]]+[[f"{t['type']} scored (of {t['listed']} listed)",t['n']] for t in ts]+[
 ['Core items',len(core_ids)],['Core dimensions',len(FW['core'])],[f'KR-20, {len(core_ids)} core items (academic libraries)',round(float(kr20),3)],[f"Cronbach alpha, {len(FW['core'])} core dimensions (academic libraries)",round(float(alpha),3)],
 ['Bands: Exemplary / Strong / Developing / Emerging',' / '.join(str(sum(1 for l in libs if l['band']==b)) for b in ['Exemplary','Strong','Developing','Emerging'])],
 ['Library pages stating holdings',sum(1 for l in libs if l['holdings'])]]
checks=[['Official lists used','UGC Central and State University lists; Institutes of National Importance; Ministry of Culture and state library bodies'],
 ['Private and deemed universities included','No (IISc, an Institute of Eminence funded by the Government of India, is the only deemed university included)'],
 ['Institutions on the register',len(register)]]+[[k,v] for k,v in cov.most_common()]+[
 ['Libraries matched with the earlier hand audit',len(ov)],['Item agreement with the hand audit',live_check['overall_item_agreement']],
 ['Mean absolute score difference from the hand audit',live_check['mean_abs_diff']],
 ['User feedback, surveys or ratings used in scores','None'],['Marks with a recorded evidence snippet','Every positive text-based mark']]
thin=[dict(key=r['id'],name=r['name'],capture_chars=int(r.get('chars') or 0),risk=EXCLUDE.get(r['id']) or QUAL.get(r.get('quality'),'')) for r in S if r['status']=='captured' and r['id'] not in scored_ids]
out=dict(core=FW['core'],modules=FW['modules'],framework=dict((k,FW[k]) for k in ('name','full','version','date','formula','core_share','module_share','bands')))
out.update(name='LIBRA India',captured='2026-12-23',type_order=ORDER,type_def=DEF,libraries=libs,type_summary=ts,stats=stats,core_items=ci,
  criterion=crit,checks=checks,live_rows=live_rows,live_check=live_check,thin=thin,register=register,coverage=dict(cov))
for l in out['libraries']:
    p=l['plan']; l['plan']=dict(next_band=p['next_band'],threshold=p['threshold'],projected=p['projected'],steps=[[x['item'],x['gain']] for x in p['steps']],missing=[[x['item'],x['gain']] for x in p['missing']])
    l.pop('source',None); l['name']=l['name'].replace('AmbedkarTechnological','Ambedkar Technological'); l['short']=l['short'].replace('AmbedkarTechnological','Ambedkar Technological'); l['evidence']={k:v[:230] for k,v in l['evidence'].items()}
for x in out['register']: x['name']=x['name'].replace('AmbedkarTechnological','Ambedkar Technological')
out['sources']={'UGC':'UGC, Getuniversity_details (https://www.ugc.gov.in/universitydetails/university), accessed 2026-12-23'}
json.dump(out,open(SITE+'data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(dict(ts=ts,cov=dict(cov),stats=stats,live_check=live_check),open('/srv/libra/india/summary.json','w'),indent=1)
print(ts,cov,live_check,round(kr20,3),round(alpha,3))
print('crit',[(c['nirf_list'],c['n'],c['spearman_rho'],c['permutation_p']) for c in crit if c['measure']=='TSC'])
for t in ORDER: print(t,[(l['short'],l['TSC']) for l in libs if l['type']==t][:3])
