import json, re, subprocess, urllib.parse, time, os
reg=json.load(open('registry.json')); g=json.load(open('geo.json'))
done=json.load(open('geo_osm_log.json'))
cl=lambda s: re.sub(r'\s+',' ',re.sub(r'\[[^\]]*\]|\(formerly[^)]*\)','',s).replace(',',' ')).strip()
UGC=('State universities','Central universities')
target=[r for r in reg if r['id'] not in done and (r['id'] not in g or r['group'] not in UGC or g[r['id']].get('approx'))]
print('target',len(target)); t0=time.time()
for r in target:
    if time.time()-t0>100: break
    q=cl(r['name'])
    u='https://photon.komoot.io/api/?'+urllib.parse.urlencode({'q':q+' India','limit':3})
    o=subprocess.run(['curl','-s','-m','15','-A','LibraryIndexIndia/1.0 (academic research map)',u],capture_output=True,text=True).stdout
    try: res=json.loads(o)['features']
    except Exception: print('bad',o[:60]); time.sleep(2); continue
    st=r['state'].lower().replace('&','and').split()[0]
    pick=None
    for f in res:
        p=f['properties']
        if p.get('countrycode')=='IN' and st in (p.get('state','')+' '+p.get('city','')+' '+p.get('county','')).lower().replace('&','and'):
            pick=f; break
    done[r['id']]=dict(q=q,src='photon',hit=(dict(lon=pick['geometry']['coordinates'][0],lat=pick['geometry']['coordinates'][1],name=', '.join(x for x in [pick['properties'].get('name'),pick['properties'].get('city'),pick['properties'].get('state')] if x),cls=pick['properties'].get('osm_key','')+'/'+pick['properties'].get('osm_value','')) if pick else None))
    time.sleep(0.4)
json.dump(done,open('geo_osm_log.json','w'),ensure_ascii=False,indent=0)
print('done',len(done),'hits',sum(1 for v in done.values() if v['hit']))
