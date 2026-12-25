# Recomputes every finding from libra_full_data.json (Python 3 + numpy). Output: findings_recomputed.json
import json,numpy as np,collections
rng=np.random.default_rng(2026)
d=json.load(open('libra_full_data.json'))
Ls=d['libraries'];A=[l for l in Ls if l['module']=='Academic']
def rank(a):
    a=np.asarray(a,float);o=a.argsort();r=np.empty(len(a));r[o]=np.arange(len(a));
    for v in np.unique(a):
        m=a==v; r[m]=r[m].mean()
    return r
def spear(x,y):
    rx,ry=rank(x),rank(y);return float(np.corrcoef(rx,ry)[0,1])
def perm_p(x,y,n=5000):
    r0=abs(spear(x,y));ry=rank(y);rx=rank(x);c=0
    for _ in range(n):
        if abs(np.corrcoef(rx,rng.permutation(ry))[0,1])>=r0-1e-12:c+=1
    return (c+1)/(n+1)
def boot_diff(a,b,n=5000):
    a,b=np.asarray(a),np.asarray(b);ds=[rng.choice(a,len(a)).mean()-rng.choice(b,len(b)).mean() for _ in range(n)]
    return float(a.mean()-b.mean()),float(np.percentile(ds,2.5)),float(np.percentile(ds,97.5))
I={}
# 1 coverage of web presence
cov=d['coverage'];N=len(d['register'])
I['web_presence']={'register':N,'scored':cov['Scored'],'share_scored':round(cov['Scored']/N,3),'unreachable':cov['Website not reachable on repeated checks (23 Dec 2026)'],'no_library_page':cov['No library page found from the homepage'],'no_website':cov['No website in the official list']}
# 2 central vs state
cen=[l['TSC'] for l in A if l['type']!='State universities'];sta=[l['TSC'] for l in A if l['type']=='State universities']
m,lo,hi=boot_diff(cen,sta)
I['central_vs_state']={'n_central_funded':len(cen),'n_state':len(sta),'mean_central_funded':round(np.mean(cen),1),'mean_state':round(np.mean(sta),1),'diff':round(m,1),'ci95':[round(lo,1),round(hi,1)]}
dg=[]
for dm in d['core']:
    a=[l['dims'][dm['id']] for l in A if l['type']!='State universities'];b=[l['dims'][dm['id']] for l in A if l['type']=='State universities']
    dg.append([dm['id'],dm['name'],round(np.mean(a),1),round(np.mean(b),1),round(np.mean(a)-np.mean(b),1)])
I['central_vs_state_by_dimension']=sorted(dg,key=lambda x:-x[4])
# 3 research and literacy triad
tri={}
for g in d['type_order']:
    P=[l for l in A if l['type']==g]
    if P: tri[g]={k:round(np.mean([l['dims'][k] for l in P]),1) for k in ['D3','D4','D5']}|{'n':len(P)}
I['triad_by_group']=tri
I['triad_zero']={'n':len(A),'no_IL_evidence':sum(1 for l in A if l['dims']['D3']==0),'no_research_support':sum(1 for l in A if l['dims']['D4']==0),'no_research_visibility':sum(1 for l in A if l['dims']['D5']==0),'none_of_three':sum(1 for l in A if l['dims']['D3']==0 and l['dims']['D4']==0 and l['dims']['D5']==0)}
# 4 least visible and most visible checks
ci=sorted(d['core_items'],key=lambda c:c['prevalence_all'])
I['least_visible']=[[c['item'],c['label'],c['dimension'],round(c['prevalence_all']*100,1)] for c in ci[:10]]
I['most_visible']=[[c['item'],c['label'],c['dimension'],round(c['prevalence_all']*100,1)] for c in ci[::-1][:5]]
# 5 collection size vs service score
pairs=[(l['holdings']['Books and volumes']['value'],l['TSC']) for l in Ls if l.get('holdings') and 'Books and volumes' in l['holdings'] and 100<=l['holdings']['Books and volumes']['value']<=5_000_000]
x=[p[0] for p in pairs];y=[p[1] for p in pairs]
I['collection_vs_service']={'n':len(pairs),'spearman_rho':round(spear(x,y),3),'perm_p':round(perm_p(x,y),3),'note':'Books and volumes as stated on the library page; values below 100 or above 5,000,000 excluded as implausible.'}
# 6 quick wins
qw=[l for l in Ls if l['plan'].get('next_band') and len(l['plan']['steps'])<=3]
I['quick_wins']={'libraries_one_to_three_checks_from_next_band':len(qw),'of':len(Ls),'by_next_band':dict(collections.Counter(l['plan']['next_band'] for l in qw)),'mean_points_to_next_band':round(np.mean([l['plan']['threshold']-l['TSC'] for l in Ls if l['plan'].get('next_band')]),1)}
# 7 social media and outreach
soc=['M1','M2','M3','M4','M5','M6']
I['social']={'n':len(Ls),'any_library_social_account':sum(1 for l in Ls if any(l['marks'].get(k) for k in soc)),'newsletter_or_alerts':sum(1 for l in Ls if l['marks'].get('M7')),'new_arrivals':sum(1 for l in Ls if l['marks'].get('M8'))}
# 8 policy compliance signals
I['policy_signals']={'n_academic':len(A),'plagiarism_service_R4':sum(l['marks'].get('R4',0) for l in A),'shodhganga_RS6':sum(l['marks'].get('RS6',0) for l in A),'institutional_repository_R1':sum(l['marks'].get('R1',0) for l in A),'open_access_policy_RV5':sum(l['marks'].get('RV5',0) for l in A),'citizens_charter_Q2':sum(l['marks'].get('Q2',0) for l in Ls),'annual_report_or_committee_Q1':sum(l['marks'].get('Q1',0) for l in Ls),'inflibnet_AC1':sum(l['marks'].get('AC1',0) for l in A),'onos_nlist_AC2':sum(l['marks'].get('AC2',0) for l in A)}
# 9 states with >=10 scored
st=collections.defaultdict(list);sr=collections.Counter(r['state'] for r in d['register'])
for l in Ls: st[l['state']].append(l['TSC'])
I['states']=sorted([[s,sr[s],len(v),round(len(v)/sr[s],2),round(np.mean(v),1)] for s,v in st.items() if len(v)>=10],key=lambda x:-x[4])
# 10 NIRF
I['nirf']=[c for c in d['criterion'] if c['measure']=='TSC']
# 11 library staff and expertise (D11, new in v3.2)
S=['S1','S2','S3','S4','S5','S6']
I['staff']={'n':len(Ls),**{k:sum(l['marks'].get(k,0) for l in Ls) for k in S},
  'none_of_six':sum(1 for l in Ls if not any(l['marks'].get(k) for k in S)),
  'named_librarian_and_contact':sum(1 for l in Ls if l['marks'].get('S1') and l['marks'].get('S4')),
  'mean_D11':round(float(np.mean([l['dims']['D11'] for l in Ls])),1)}
x=[l['dims']['D11'] for l in Ls]; y=[l['TSC']-0.75*l['dims']['D11']*8/sum(dd['weight'] for dd in d['core'] if (not dd.get('applies') or l['module'] in dd['applies'])) for l in Ls]
I['staff']['rho_with_rest_of_score']=round(spear(x,y),3); I['staff']['perm_p']=round(perm_p(x,y),3)
json.dump(I,open('findings_recomputed.json','w'),indent=1)
print(json.dumps(I)[:4000])
