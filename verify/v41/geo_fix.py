import json,subprocess,time,urllib.parse,urllib.request
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
ids=[r for r in D['register'] if r['geo'].get('geo_src','').startswith('State')]
alt={'in0371':'Manonmaniam Sundaranar University','in0521':'Indian Institute of Engineering Science and Technology Shibpur','in0489':'SNDT Women\'s University','in0443':'Rajiv Gandhi University of Health Sciences Bengaluru','in0333':'Maharaja Bir Bikram University Agartala','in0733':'Academy of Scientific and Innovative Research Ghaziabad','in0735':'India International Arbitration Centre','in0359':'Mahatma Gandhi University Medinipur'}
res={}
for r in ids:
    q=alt.get(r['id'],r['name'].replace(', ',' '))
    u='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':q,'format':'jsonv2','limit':3,'countrycodes':'in'})
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'LIBRA-India-audit/1.0 (research portal verification)'}),timeout=15))
    except Exception as e: d=[];print('err',r['id'],e)
    st=r['state'].lower()
    ok=[x for x in d if st in x['display_name'].lower() or (st=='delhi' and 'delhi' in x['display_name'].lower())]
    res[r['id']]={'q':q,'hit':(ok[0]['lat'],ok[0]['lon'],ok[0]['display_name'],ok[0].get('category'),ok[0].get('type')) if ok else None}
    print(r['id'],q[:45],'->',(ok[0]['display_name'][:90],ok[0].get('type')) if ok else None)
    time.sleep(1.1)
json.dump(res,open('geo_fix.json','w'),indent=1)
