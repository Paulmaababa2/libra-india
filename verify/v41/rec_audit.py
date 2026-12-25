import json,re,collections
from urllib.parse import urlparse
D=json.load(open('/srv/libra/glpir-site/data/libra.json'));R=D['register'];L=D['libraries']
M=json.load(open('/srv/libra/glpir-site/data/india_map.json'))
out={}
norm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('&','and'))
c=collections.Counter(norm(r['name']) for r in R);out['dup_names']=[ (r['id'],r['name']) for r in R if c[norm(r['name'])]>1]
dom=lambda u:(urlparse(u if '//' in u else 'http://'+u).netloc.lower().removeprefix('www.')) if u else ''
c=collections.Counter(dom(r['website']) for r in R if r['website']);out['dup_web']=sorted([(r['id'],r['name'],dom(r['website'])) for r in R if r['website'] and c[dom(r['website'])]>1],key=lambda x:x[2])
c=collections.Counter(r['library_url'].rstrip('/').lower() for r in R if r.get('library_url'));out['dup_lib']=sorted([(r['id'],r['name'],r['library_url']) for r in R if r.get('library_url') and c[r['library_url'].rstrip('/').lower()]>1],key=lambda x:x[2])
out['states']=collections.Counter(r['state'] for r in R)
out['types_funding']=collections.Counter(r['type']+' | '+r['funding'] for r in R)
out['src']=collections.Counter(r['source'][:70] for r in R)
out['badurl']=[(r['id'],r['website']) for r in R if r['website'] and not re.match(r'https?://[^/\s]+\.[a-z]{2,}',r['website'])]
out['name_ws']=[(r['id'],r['name']) for r in R if r['name']!=r['name'].strip() or '  ' in r['name'] or re.search(r'[a-z][A-Z]{2}',r['name'])]
# lib vs register consistency
RI={r['id']:r for r in R}
out['lib_not_in_reg']=[l['key'] for l in L if l['key'] not in RI]
out['lib_reg_mismatch']=[(l['key'],f) for l in L for f in('name','state','type','funding') if l['key'] in RI and l[f]!=RI[l['key']][f]]
out['scored_status']=sum(RI[l['key']]['status']=='Scored' for l in L if l['key'] in RI), sum(r['status']=='Scored' for r in R)
# geo
print(type(M).__name__, list(M)[:5] if isinstance(M,dict) else len(M))
json.dump(out,open('rec_audit.json','w'),indent=1,ensure_ascii=False,default=list)
for k,v in out.items(): print(k, len(v) if hasattr(v,'__len__') else v)
