import json,urllib.parse,urllib.request
H={'User-Agent':'GLPIR-research/1.0 (library study)'}
titles=['Central Reference Library','National Library of India','Asiatic Society','Delhi Public Library','Khuda Baksh Oriental Public Library','Nehru Memorial Museum and Library','Raza Library','Saraswathi Mahal Library']
u='https://en.wikipedia.org/w/api.php?action=query&redirects=1&prop=pageprops&ppprop=wikibase_item&format=json&titles='+urllib.parse.quote('|'.join(titles))
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60))
q={p['title']:p.get('pageprops',{}).get('wikibase_item') for p in d['query']['pages'].values()}
e=json.load(urllib.request.urlopen(urllib.request.Request('https://www.wikidata.org/w/api.php?action=wbgetentities&props=claims|labels&languages=en&format=json&ids='+'|'.join(v for v in q.values() if v),headers=H),timeout=60))['entities']
out=[]
for t,i in q.items():
    w=[x['mainsnak'].get('datavalue',{}).get('value') for x in e.get(i,{}).get('claims',{}).get('P856',[])]
    out.append(dict(name=t,wikidata=i,website=(w or [None])[0],source='Wikipedia: Ministry of Culture (India), Libraries & Archives; website from Wikidata P856'))
sp='''SELECT DISTINCT ?i ?l ?w WHERE { ?i wdt:P17 wd:Q668; wdt:P31/wdt:P279* wd:Q7075; wdt:P856 ?w; rdfs:label ?l. FILTER(lang(?l)="en")
FILTER(regex(?l,"State Central Library|State Library|Connemara|Central Library|Government|District Library|Public Library","i")) }'''
r=json.load(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(sp),headers=H),timeout=60))
for b in r['results']['bindings']: print('SPARQL',b['l']['value'],'|',b['w']['value'],'|',b['i']['value'].split('/')[-1])
json.dump(out,open('nat_libs.json','w'),indent=1); [print(o) for o in out]
