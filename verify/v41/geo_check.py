import json,re
g=json.load(open('/srv/libra/india/india_states_s.json'))
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
def pip(x,y,ring):
    n=len(ring);ins=False;j=n-1
    for i in range(n):
        xi,yi=ring[i][:2];xj,yj=ring[j][:2]
        if (yi>y)!=(yj>y) and x<(xj-xi)*(y-yi)/(yj-yi)+xi: ins=not ins
        j=i
    return ins
def inpoly(x,y,geom):
    polys=geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
    return any(pip(x,y,p[0]) and not any(pip(x,y,h) for h in p[1:]) for p in polys)
nm=lambda s:re.sub(r'[^a-z]','',s.lower().replace('&','and').replace('islands','island'))
alias={'delhi':'nctofdelhi','jammuandkashmir':'jammuandkashmir','odisha':'odisha'}
names=[f['properties']['ST_NM'] for f in g['features']];print(sorted(names))
bad=[];miss=[]
for r in D['register']:
    lat,lon=r['geo'].get('lat'),r['geo'].get('lon')
    if lat is None: miss.append(r['id']);continue
    hit=[f['properties']['ST_NM'] for f in g['features'] if inpoly(lon,lat,f['geometry'])]
    s=nm(r['state'])
    if not any(nm(h)==s or nm(h)==alias.get(s,'') or s in nm(h) or nm(h) in s for h in hit):
        bad.append((r['id'],r['name'],r['state'],hit,lat,lon,r['geo'].get('geo_src','')[:60]))
print('missing',len(miss),miss[:10]);print('outside state',len(bad))
for b in bad: print(b)
json.dump({'missing':miss,'outside':bad},open('geo_check.json','w'),indent=1)
