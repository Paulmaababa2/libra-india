import json, re, subprocess, urllib.parse, time, sys, os
reg=json.load(open('registry.json')); g=json.load(open('geo.json'))
done=json.load(open('geo_osm_log.json')) if os.path.exists('geo_osm_log.json') else {}
cl=lambda s: re.sub(r'\s+',' ',re.sub(r'\[[^\]]*\]|\(formerly[^)]*\)','',s).replace(',',' ')).strip()
UGC=('State universities','Central universities')
pri=lambda r: 0 if r['id'] not in g else 1 if r['group'] not in UGC else 2
target=sorted([r for r in reg if r['id'] not in done and (r['id'] not in g or r['group'] not in UGC or g[r['id']].get('approx'))],key=pri)
print('target',len(target)); t0=time.time()
for r in target:
    if time.time()-t0>100: break
    q=cl(r['name'])
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':q,'countrycodes':'in','format':'json','limit':3})
    o=subprocess.run(['curl','-s','-m','15','-A','LibraryIndexIndia/1.0 (academic research map)',u],capture_output=True,text=True).stdout
    try: res=json.loads(o)
    except Exception: print('bad',o[:80]); time.sleep(2); continue
    st=r['state'].lower().replace('&','and')
    alias={'odisha':'odisha','delhi':'delhi','jammu and kashmir':'jammu and kashmir','puducherry':'puducherry'}
    pick=None
    for x in res:
        dn=x['display_name'].lower().replace('&','and')
        if st.split()[0] in dn: pick=x; break
    done[r['id']]=dict(q=q,hit=(dict(lat=float(pick['lat']),lon=float(pick['lon']),name=pick['display_name'],cls=pick['class']+'/'+pick['type']) if pick else None))
    time.sleep(1.05)
json.dump(done,open('geo_osm_log.json','w'),ensure_ascii=False,indent=0)
print('done',len(done),'hits',sum(1 for v in done.values() if v['hit']))
