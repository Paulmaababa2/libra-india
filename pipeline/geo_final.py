import json,collections,re,statistics as st
reg=json.load(open('registry.json')); g=json.load(open('geo.json'))
MAP={'Jammu and Kashmir':'Jammu & Kashmir','Puducherry':'Pondicherry','Ladakh':'Jammu & Kashmir'}
gs=collections.defaultdict(list); pinst={}; places=collections.defaultdict(list)
for line in open('geon/IN.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    try:
        ll=(float(p[9]),float(p[10])); gs[p[3].strip()].append(ll); pinst.setdefault(p[1],p[3].strip())
        for k in (p[2],p[5],p[7]):
            if k: places[k.strip().lower()].append((p[3].strip(),ll))
    except: pass
ALIAS={'bombay':'mumbai','madras':'chennai','calcutta':'kolkata','shilliong':'shillong','calicut':'kozhikode','sonepat':'sonipat','trichy':'tiruchirappalli','tiruchirappalli':'tiruchirappalli'}
mism=0
for r in reg:
    v=g.get(r['id']); sg=MAP.get(r['state'],r['state'])
    if v and v.get('pin') and v['geo_src'].startswith('PIN') and pinst.get(v['pin']) and pinst[v['pin']]!=sg:
        v['approx']=True; v['note']='PIN code state differs from listed state'; mism+=1
    if r['id'] in g: continue
    nm=re.sub(r'\[[^\]]*\]','',r['name'])
    toks=[t.strip().lower() for t in re.split(r'[,()]',nm) if t.strip()][::-1]+nm.lower().split()[::-1]
    hit=None
    for t in toks:
        t=ALIAS.get(t,t)
        c=[ll for s,ll in places.get(t,[]) if s==sg]
        if c and len(t)>3: hit=(t,c); break
    if hit:
        g[r['id']]=dict(lat=round(st.median(x[0] for x in hit[1]),4),lon=round(st.median(x[1] for x in hit[1]),4),geo_src='Town "%s" (GeoNames postal codes)'%hit[0].title(),approx=True)
    elif gs.get(sg):
        pts=gs[sg]; g[r['id']]=dict(lat=round(st.median(x[0] for x in pts),4),lon=round(st.median(x[1] for x in pts),4),geo_src='State-level position only (%s)'%r['state'],approx=True,state_only=True)
print('pin-state mismatches',mism,'total',len(g),'state-only',sum(1 for v in g.values() if v.get('state_only')),'approx',sum(1 for v in g.values() if v.get('approx')))
json.dump(g,open('geo.json','w'),ensure_ascii=False,indent=0)
