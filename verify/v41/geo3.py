import json,time,urllib.parse,urllib.request
def q(s,st):
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':s,'format':'jsonv2','limit':3,'countrycodes':'in'})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'LIBRA-India-audit/1.0 (research portal verification)'}),timeout=15));time.sleep(1.1)
    ok=[x for x in d if st.lower() in x['display_name'].lower()]
    return (float(ok[0]['lat']),float(ok[0]['lon']),ok[0]['display_name']) if ok else None
o=json.load(open('geo2.json'))
for i,s,st,src in [('in0721','School of Planning and Architecture Bhopal','Madhya Pradesh','OpenStreetMap'),('in0721b','Bhopal','Madhya Pradesh','Town-level: Bhopal (OpenStreetMap); city from the institution website spabhopal.ac.in'),('in0727','JIPMER','Puducherry','OpenStreetMap'),('in0727b','Jawaharlal Institute of Postgraduate Medical Education and Research','Puducherry','OpenStreetMap'),('in0489','SNDT Women\'s University Juhu','Maharashtra','OpenStreetMap'),('in0489b','Shreemati Nathibai Damodar Thackersey Women\'s University Mumbai','Maharashtra','OpenStreetMap')]:
    k=i.rstrip('b')
    if k in o and o[k].get('hit') and i.endswith('b') and o[k].get('ok'): continue
    h=q(s,st);print(i,s,'->',h and (h[0],h[1],h[2][:80]))
    if h and (k not in o or not o[k].get('ok')): o[k]={'q':s,'src':src,'hit':list(h),'ok':True}
for k in ['in0489']:
    if not o[k].get('ok'): o[k]['src']='OpenStreetMap (Pune campus; the university also has campuses in Mumbai)'
json.dump(o,open('geo2.json','w'),indent=1)
