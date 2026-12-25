import json,glob,re,datetime,numpy as np,csv
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); B=json.load(open('/srv/libra/india/libra_v35_final.json'))
YT=json.load(open('/srv/libra/india/social/youtube.json'))
L=D['libraries']; BB={l['key']:l for l in B['libraries']}; R=[]
def chk(i,desc,ok,det=''): R.append(dict(id=i,desc=desc,ok=bool(ok),detail=str(det)[:300]))
r1=lambda v: float(np.floor(v*10+0.5+1e-9)/10)
bad=[l['key'] for l in L if not (0<=l['engagement']['EOI']<=100 and abs(l['engagement']['EOI']-r1(sum(l['engagement']['components'].values())))<0.051)]
chk('W1','EOI in 0-100 and equals the sum of its components for every library',not bad and len(L)==423,bad[:5])
bad=[l['key'] for l in L if (l['TSC'],l['rank'],l['band'])!=(BB[l['key']]['TSC'],BB[l['key']]['rank'],BB[l['key']]['band'])]
chk('W2','LIBRA score, place and band unchanged from release 3.5 for all 423',not bad,bad[:5])
yb=[];xb=[]
X={}
for f in glob.glob('/srv/libra/india/social/x_*.md')+['/srv/libra/india/social/probe_x.md']:
    t=open(f).read(); u=re.search(r'username\*\*: (\S+)',t); c=re.search(r'followers_count\*\*: (\d+)',t)
    if u and c: X[u.group(1).lower()]=int(c.group(1))
for l in L:
    for a in l['engagement']['accounts']:
        m=a['metrics']
        if a['platform']=='YouTube' and m:
            y=YT[a['url']]
            if (m['subscribers'],m['videos'],m['last_upload'])!=(y['subscribers'],y['videos'],y['last_upload']): yb.append(l['key'])
        if a['platform']=='X' and m:
            if X.get(a['url'].rstrip('/').split('/')[-1].lower())!=m['followers']: xb.append(l['key'])
chk('W3','Every YouTube figure shown matches the captured channel record',not yb,yb[:5])
chk('W4','Every X follower count shown matches the captured profile',not xb,xb[:5])
nb=[l['key'] for l in L for a in l['engagement']['accounts'] if a['platform'] in ('Facebook','Instagram','LinkedIn') and a['metrics']]
chk('W5','No figure is shown for Facebook, Instagram or LinkedIn (login required)',not nb,nb[:5])
eb=[]
for l in L:
    E=l['engagement']; a=E['accounts']; lib=[x for x in a if x['scope']=='library']
    e1=int(bool(lib)); e2=int(any(x['platform']=='YouTube' and x['metrics'] and x['metrics']['active_12m'] for x in lib))
    if (E['E']['E1'],E['E']['E2'])!=(e1,e2) or E['components']['own_accounts']!=20*e1: eb.append(l['key'])
    for x in a:
        if x['platform']=='YouTube' and x['metrics'] and x['metrics']['last_upload']:
            act=(datetime.date(2026,12,24)-datetime.date.fromisoformat(x['metrics']['last_upload'])).days<=365
            if act!=x['metrics']['active_12m']: eb.append(l['key'])
chk('W6','E1, E2 and the 12-month activity flags recomputed independently',not eb,eb[:5])
rb=[]
for g in D['type_order']:
    P=[l for l in L if l['type']==g]
    for l in P:
        if l['engagement']['rank']!=1+sum(m['engagement']['EOI']>l['engagement']['EOI'] for m in P) or l['engagement']['n']!=len(P): rb.append(l['key'])
chk('W7','EOI peer-group places follow competition ranking',not rb,rb[:5])
M=D['feedback_meta']
chk('W8','Feedback layer covers all 423 libraries in every peer group',M['n']==423 and sum(v['n'] for v in M['by_group'].values())==423 and all('pages_scanned' in l['feedback'] for l in L))
fb=[l['key'] for l in L if (l['feedback']['testimonials'] and not l['feedback'].get('testimonials_url')) or (l['feedback']['suggestion'] and not l['feedback'].get('suggestion_url'))]
chk('W9','Every accepted testimonial or suggestion excerpt carries its page address',not fb,fb[:5])
rej=set(M['rejected']['testimonials'])
chk('W10','No rejected testimonial is shown',not [l['key'] for l in L if l['key'] in rej and l['feedback']['testimonials']])
cb=[]
for g in D['nirf_context']['groups']:
    P=[l for l in L if g['group']=='All' or l['type']==g['group']]
    a=[l['TSC'] for l in P if l.get('nirf')]; b=[l['TSC'] for l in P if not l.get('nirf')]
    if (len(a),len(b))!=(g['nirf_ranked'],g['unranked']) or (a and abs(r1(np.mean(a))-g['tsc_mean_ranked'])>0.05) or (b and abs(r1(np.mean(b))-g['tsc_mean_unranked'])>0.05): cb.append(g['group'])
chk('W11','NIRF context counts and means recomputed',not cb,cb)
rows=list(csv.reader(open('/srv/libra/glpir-site/data/downloads/engagement_index.csv',encoding='utf-8-sig')))
chk('W12','Engagement index CSV has one row per library',len([r for r in rows[1:] if r and r[0].startswith('in')])==423,len(rows))
pers=[a['url'] for l in L for a in l['engagement']['accounts'] if 'librarian517' in a['url'] and a['scope']!='personal (excluded)']
chk('W13','Personal librarian account not counted as a library account',not pers)
print(sum(r['ok'] for r in R),'/',len(R)); [print(r) for r in R if not r['ok']]
json.dump(R,open('/srv/libra/verify/audit/audit_v36_result.json','w'),indent=1)
