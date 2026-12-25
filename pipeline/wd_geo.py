import httpx, json, re
q='''SELECT ?item ?itemLabel ?site ?coord WHERE {
 ?item wdt:P17 wd:Q668; wdt:P856 ?site; wdt:P625 ?coord.
 { ?item wdt:P31/wdt:P279* wd:Q2385804 } UNION { ?item wdt:P31/wdt:P279* wd:Q7075 }
 SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }'''
r=httpx.post('https://query.wikidata.org/sparql',data={'query':q,'format':'json'},headers={'User-Agent':'LibraryIndexIndia/1.0 (https://YOUR-USERNAME.github.io/libra-india; contact@example.org) python-httpx','Accept':'application/sparql-results+json'},timeout=110)
print(r.status_code)
b=r.json()['results']['bindings']; print(len(b))
json.dump(b,open('wd_geo.json','w'))
