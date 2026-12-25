import json,urllib.parse,urllib.request
rows=json.load(open('ini_rows.json'))
miss=[r for r in rows if not r['website'] and r['wp']]
H={'User-Agent':'GLPIR-research/1.0'}
q='|'.join(r['wp'] for r in miss)
u='https://en.wikipedia.org/w/api.php?action=query&redirects=1&prop=pageprops&ppprop=wikibase_item&format=json&titles='+urllib.parse.quote(q)
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60))
red={x['from']:x['to'] for x in d['query'].get('redirects',[])}; norm={x['from']:x['to'] for x in d['query'].get('normalized',[])}
qid={p['title']:p.get('pageprops',{}).get('wikibase_item') for p in d['query']['pages'].values()}
ids=[]
for r in miss:
    t=norm.get(r['wp'],r['wp'].replace('_',' ')); t=red.get(t,t); r['wikidata']=qid.get(t); ids.append(r['wikidata'])
ids=[i for i in ids if i]
u='https://www.wikidata.org/w/api.php?action=wbgetentities&props=claims&format=json&ids='+'|'.join(ids)
e=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60))['entities']
for r in miss:
    c=e.get(r['wikidata'] or '',{}).get('claims',{}).get('P856',[])
    w=[x['mainsnak'].get('datavalue',{}).get('value') for x in c]; w=[x for x in w if x]
    r['website']=w[0] if w else None
    print(r.get('Institute'),'|',r['wikidata'],'|',r['website'])
json.dump(rows,open('ini_rows.json','w'),indent=1,ensure_ascii=False)
print('with site',sum(1 for r in rows if r['website']),'of',len(rows))
