import json, re, collections, asyncio, httpx, statistics as st
reg=json.load(open('registry.json'))
u={}
for f in ['ugc_type1.json','ugc_type2.json']:
    for x in json.load(open(f))['List']: u[x['uni_name'].strip().lower()]=x
pin=collections.defaultdict(list); place={}
for line in open('geon/IN.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    try: pin[p[1]].append((float(p[9]),float(p[10])))
    except: pass
out={}
need=[]
for r in reg:
    x=u.get(r['name'].strip().lower())
    z=re.sub(r'\D','',(x or {}).get('Zip') or '')
    if len(z)==6 and z in pin:
        pts=pin[z]; out[r['id']]={'lat':round(st.median(p[0] for p in pts),4),'lon':round(st.median(p[1] for p in pts),4),'geo_src':'PIN %s (GeoNames postal codes)'%z,'pin':z,'address':(x.get('address') or '').strip()}
    else:
        if x and len(z)==6:
            # try nearby pin (same first 5 digits)
            c=[k for k in pin if k[:5]==z[:5]]
            if c:
                pts=sum((pin[k] for k in c),[]); out[r['id']]={'lat':round(st.median(p[0] for p in pts),4),'lon':round(st.median(p[1] for p in pts),4),'geo_src':'PIN area %sx (GeoNames postal codes)'%z[:5],'pin':z,'address':(x.get('address') or '').strip()}; continue
        need.append(r)
print('pin',len(out),'need',len(need))
import subprocess, urllib.parse
class C:
    async def get(self,url,params):
        u=url+'?'+urllib.parse.urlencode(params)
        p=await asyncio.create_subprocess_exec('curl','-s','-m','20','-A','LibraryIndexIndia/1.0 (research)',u,stdout=asyncio.subprocess.PIPE)
        o,_=await p.communicate()
        class R: pass
        R.json=lambda self=None: json.loads(o)
        return R()
async def wp(c,r):
    name=re.sub(r'\[[^\]]*\]','',r['name']).strip()
    try:
        q=await c.get('https://en.wikipedia.org/w/api.php',params={'action':'query','titles':name,'redirects':1,'prop':'coordinates|pageprops','ppprop':'wikibase_item','format':'json'})
        pg=[p for p in q.json().get('query',{}).get('pages',{}).values() if 'missing' not in p]
        if not pg:
            q=await c.get('https://en.wikipedia.org/w/api.php',params={'action':'query','list':'search','srsearch':name,'srlimit':1,'format':'json'})
            hits=q.json().get('query',{}).get('search',[])
            if not hits: return r['id'],None
            q=await c.get('https://en.wikipedia.org/w/api.php',params={'action':'query','titles':hits[0]['title'],'redirects':1,'prop':'coordinates|pageprops','ppprop':'wikibase_item','format':'json'})
            pg=list(q.json().get('query',{}).get('pages',{}).values())
        if not pg: return r['id'],None
        p=pg[0]
        if p.get('coordinates'):
            co=p['coordinates'][0]; return r['id'],{'lat':round(co['lat'],4),'lon':round(co['lon'],4),'geo_src':'Wikipedia: '+p['title']}
        qid=p.get('pageprops',{}).get('wikibase_item')
        if qid:
            w=await c.get('https://www.wikidata.org/w/api.php',params={'action':'wbgetentities','ids':qid,'props':'claims','format':'json'})
            cl=w.json()['entities'][qid].get('claims',{})
            for prop in ['P625']:
                if prop in cl:
                    v=cl[prop][0]['mainsnak'].get('datavalue',{}).get('value')
                    if v: return r['id'],{'lat':round(v['latitude'],4),'lon':round(v['longitude'],4),'geo_src':'Wikidata %s (%s)'%(qid,p['title'])}
            for prop in ['P131','P159']:
                if prop in cl:
                    loc=cl[prop][0]['mainsnak'].get('datavalue',{}).get('value',{}).get('id')
                    if loc:
                        w2=await c.get('https://www.wikidata.org/w/api.php',params={'action':'wbgetentities','ids':loc,'props':'claims','format':'json'})
                        c2=w2.json()['entities'][loc].get('claims',{})
                        if 'P625' in c2:
                            v=c2['P625'][0]['mainsnak']['datavalue']['value']; return r['id'],{'lat':round(v['latitude'],4),'lon':round(v['longitude'],4),'geo_src':'Wikidata %s, location %s (%s)'%(qid,loc,p['title']),'approx':True}
        return r['id'],None
    except Exception as e: return r['id'],None
async def main():
    sem=asyncio.Semaphore(4)
    c=C()
    if 1:
        async def g(r):
            async with sem: return await wp(c,r)
        res=await asyncio.gather(*[g(r) for r in need])
    for i,v in res:
        if v: out[i]=v
asyncio.run(main())
places=collections.defaultdict(list)
for line in open('geon/IN.txt',encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    try:
        for k in (p[2],p[5],p[7]):
            if k: places[(k.strip().lower(),p[3].strip().lower())].append((float(p[9]),float(p[10])))
    except: pass
ST={'odisha':'orissa','uttarakhand':'uttaranchal','telangana':'andhra pradesh','puducherry':'pondicherry'}
for r in reg:
    if r['id'] in out: continue
    x=u.get(r['name'].strip().lower()) or {}
    sts=r['state'].strip().lower(); cand=[sts,ST.get(sts,'')]
    toks=re.split(r'[,\-]',(x.get('address') or ''))+[r['name']]
    hit=None
    for t in reversed(toks):
        for w in [t.strip().lower()]+t.strip().lower().split():
            for sname in [c for c in cand if c]:
                if len(w)>3 and (w,sname) in places: hit=(w,places[(w,sname)]); break
            if hit: break
        if hit: break
    if hit:
        pts=hit[1]; out[r['id']]={'lat':round(st.median(p[0] for p in pts),4),'lon':round(st.median(p[1] for p in pts),4),'geo_src':'Place "%s" (GeoNames postal codes)'%hit[0].title(),'approx':True}
bad=[i for i,v in out.items() if not (6<v['lat']<37.5 and 68<v['lon']<98)]
for i in bad: out.pop(i)
print('total',len(out),'bad',len(bad),'missing',[r['name'] for r in reg if r['id'] not in out][:40])
json.dump(out,open('geo.json','w'),ensure_ascii=False,indent=0)
