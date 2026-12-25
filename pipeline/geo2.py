import json, re, subprocess, urllib.parse, time
reg=json.load(open('registry.json')); g=json.load(open('geo.json'))
def get(url,params):
    u=url+'?'+urllib.parse.urlencode(params)
    for k in range(3):
        o=subprocess.run(['curl','-s','-m','25','-A','LibraryIndexIndia/1.0 (academic research; library ranking map)',u],capture_output=True,text=True).stdout
        try: return json.loads(o)
        except Exception: time.sleep(4)
    return {}
cl=lambda s: re.sub(r'\s+',' ',re.sub(r'\[[^\]]*\]','',s)).strip()
target=[r for r in reg if r['id'] not in g or (r['group'] not in ('State universities','Central universities') and not g[r['id']]['geo_src'].startswith('Wikipedia'))]
print('target',len(target))
title={}
for i in range(0,len(target),40):
    ch=target[i:i+40]
    d=get('https://en.wikipedia.org/w/api.php',{'action':'query','titles':'|'.join(cl(r['name']) for r in ch),'redirects':1,'prop':'coordinates|pageprops','ppprop':'wikibase_item','format':'json','colimit':'max'})
    q=d.get('query',{}); m={}
    for x in q.get('normalized',[])+q.get('redirects',[]): m[x['from']]=x['to']
    pages={p['title']:p for p in q.get('pages',{}).values()}
    for r in ch:
        t=cl(r['name']); t=m.get(t,t); t=m.get(t,t); p=pages.get(t)
        if p and 'missing' not in p: title[r['id']]=p
    time.sleep(1)
print('titles',len(title))
# search for missing titles
for r in target:
    if r['id'] in title: continue
    d=get('https://en.wikipedia.org/w/api.php',{'action':'query','list':'search','srsearch':cl(r['name'])+' '+r['state'],'srlimit':1,'format':'json'})
    h=d.get('query',{}).get('search',[])
    if h:
        d2=get('https://en.wikipedia.org/w/api.php',{'action':'query','titles':h[0]['title'],'redirects':1,'prop':'coordinates|pageprops','ppprop':'wikibase_item','format':'json'})
        for p in d2.get('query',{}).get('pages',{}).values():
            if 'missing' not in p: p['_search']=True; title[r['id']]=p
    time.sleep(0.4)
print('titles+search',len(title))
need_q={k:p['pageprops']['wikibase_item'] for k,p in title.items() if not p.get('coordinates') and p.get('pageprops',{}).get('wikibase_item')}
qc={}
ql=list(set(need_q.values()))
for i in range(0,len(ql),45):
    d=get('https://www.wikidata.org/w/api.php',{'action':'wbgetentities','ids':'|'.join(ql[i:i+45]),'props':'claims','format':'json'})
    for q,e in d.get('entities',{}).items():
        c=e.get('claims',{})
        if 'P625' in c:
            v=c['P625'][0]['mainsnak'].get('datavalue',{}).get('value')
            if v: qc[q]=(v['latitude'],v['longitude'])
    time.sleep(1)
n=0
for r in target:
    p=title.get(r['id'])
    if not p: continue
    src='Wikipedia: '+p['title']+(' (search match)' if p.get('_search') else '')
    if p.get('coordinates'): la,lo=p['coordinates'][0]['lat'],p['coordinates'][0]['lon']
    elif need_q.get(r['id']) in qc: la,lo=qc[need_q[r['id']]]; src='Wikidata '+need_q[r['id']]+' ('+p['title']+')'
    else: continue
    if 6<la<37.5 and 68<lo<98:
        old=g.get(r['id'],{}); g[r['id']]=dict(lat=round(la,4),lon=round(lo,4),geo_src=src); n+=1
        if old.get('address'): g[r['id']]['address']=old['address']
        if old.get('pin'): g[r['id']]['pin']=old['pin']
print('updated',n,'total',len(g),'missing',[cl(r['name']) for r in reg if r['id'] not in g])
json.dump(g,open('geo.json','w'),ensure_ascii=False,indent=0)
