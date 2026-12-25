import json,time,urllib.parse,urllib.request
D=json.load(open('/srv/libra/glpir-site/data/libra.json'));R={r['id']:r for r in D['register']}
INI={r['Institute'].split('[')[0].strip():r for r in json.load(open('/srv/libra/india/ini_rows.json'))}
def q(s,st):
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':s,'format':'jsonv2','limit':3,'countrycodes':'in'})
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'LIBRA-India-audit/1.0 (research portal verification)'}),timeout=15));time.sleep(1.1)
    st=st.lower().replace('delhi','delhi')
    ok=[x for x in d if st in x['display_name'].lower()]
    return (float(ok[0]['lat']),float(ok[0]['lon']),ok[0]['display_name']) if ok else None
jobs={'in0176':('KD Paliwal Park Agra','Uttar Pradesh','OpenStreetMap: university main campus at Paliwal Park, Agra'),
 'in0150':('Balurghat','West Bengal','Town-level: Balurghat (OpenStreetMap); town per UGC PIN 733101'),
 'in0432':('Raiganj University','West Bengal','OpenStreetMap'),
 'in0692':('National Institute of Technology Delhi Narela','Delhi','OpenStreetMap'),
 'in0638':('IIIT Lucknow','Uttar Pradesh','OpenStreetMap'),
 'in0647':('Tiruchirappalli','Tamil Nadu','Town-level: Tiruchirappalli (OpenStreetMap); city in institution name'),
 'in0371':('Manonmaniam Sundaranar University','Tamil Nadu','OpenStreetMap'),
 'in0443':('Rajiv Gandhi University of Health Sciences Bengaluru','Karnataka','OpenStreetMap'),
 'in0489':("SNDT Women's University Churchgate Mumbai",'Maharashtra','OpenStreetMap'),
 'in0521':None,
 'NEW_AIIMSJ':('All India Institute of Medical Sciences Jodhpur','Rajasthan','OpenStreetMap'),
 'NEW_ITRA':('Institute of Teaching and Research in Ayurveda Jamnagar','Gujarat','OpenStreetMap')}
for i,r in R.items():
    if r['geo'].get('geo_src','').startswith('State') and not r['source'].startswith('UGC') and r['name'] in INI and i not in jobs:
        c=INI[r['name']]['City'];jobs[i]=(c,r['state'],f'Town-level: {c} (OpenStreetMap); city from the Wikipedia list of Institutes of National Importance')
out={}
for i,j in jobs.items():
    if not j: continue
    try: h=q(j[0],j[1])
    except Exception as e: h=None;print('err',i,e)
    if not h and j[2]=='OpenStreetMap' and i=='NEW_ITRA': h=q('Jamnagar','Gujarat');j=(j[0],j[1],'Town-level: Jamnagar (OpenStreetMap)')
    if not h and i=='NEW_AIIMSJ': h=q('AIIMS Jodhpur','Rajasthan')
    if not h and i=='in0489': h=q("SNDT Women's University",'Maharashtra')
    out[i]={'q':j[0],'src':j[2],'hit':h};print(i,j[0][:40],'->',(h[0],h[1],h[2][:70]) if h else None)
json.dump(out,open('geo2.json','w'),indent=1)
