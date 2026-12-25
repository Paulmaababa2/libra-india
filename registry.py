import json,re
reg=[]
def norm(u):
    if not u: return None
    u=u.strip().split()[0]
    if not re.match('https?://',u): u='http://'+u
    return u
def dom(u):
    m=re.match(r'https?://([^/]+)',u or ''); return (m.group(1).lower().replace('www.','') if m else None)
UGC='UGC, Getuniversity_details (https://www.ugc.gov.in/universitydetails/university), accessed 2026-12-23'
for t,grp,gov in ((1,'Central universities','Central Government'),(2,'State universities','State Government')):
    for x in json.load(open(f'ugc_type{t}.json'))['List']:
        reg.append(dict(name=x['uni_name'].strip(),state=(x['state'] or '').strip(),group=grp,funding=gov,module='Academic',website=norm(x['url']),ugc_status=x['status'],source=UGC,ugc_id=x['ID']))
G={'IIT':'Institutes of National Importance: technology and science','NIT':'Institutes of National Importance: technology and science','IIIT':'Institutes of National Importance: technology and science','IISER':'Institutes of National Importance: technology and science',
   'IIM':'Institutes of National Importance: management','AIIMS':'Institutes of National Importance: medicine and health'}
seen={dom(r['website']) for r in reg}
for r in json.load(open('ini_rows.json')):
    if r['section']=='Central Universities': continue
    g=G.get(r.get('Type')) or ('Institutes of National Importance: medicine and health' if 'Medical' in r['section'] else 'Institutes of National Importance: specialised')
    w=norm(r['website'])
    if dom(w) in seen and w: continue
    seen.add(dom(w))
    reg.append(dict(name=r['Institute'].replace(' (IIT','').strip(),state=r.get('State',''),group=g,funding='Central Government',module='Academic',website=w,ini_type=r.get('Type') or r['section'],
      source='Wikipedia, Institutes of National Importance (list follows Ministry of Education notifications); website from Wikidata P856 '+(r['wikidata'] or '')))
NAT=['National Library of India','Khuda Bakhsh Oriental Library','Saraswathi Mahal Library',"Prime Ministers' Museum and Library",'The Asiatic Society','Central Reference Library','Raza Library']
for x in json.load(open('nat_libs.json')):
    nat=x['name'] in NAT
    reg.append(dict(name=x['name'],state={'National Library of India':'West Bengal','The Asiatic Society':'West Bengal','Central Reference Library':'West Bengal','Khuda Bakhsh Oriental Library':'Bihar','Saraswathi Mahal Library':'Tamil Nadu','Raza Library':'Uttar Pradesh'}.get(x['name'],'Delhi'),
      group='National and state library bodies',funding='Central Government (Ministry of Culture)',module='National' if nat else 'Public',website=norm('http://www.dpl.gov.in' if x['name']=='Delhi Public Library' else x['website']),source=x['source']+' '+x['wikidata'],is_library=True))
for n,st,w,q in [('Raja Rammohun Roy Library Foundation','West Bengal','http://rrrlf.gov.in/','URL cited in Wikipedia, Ministry of Culture (India)'),
                 ('Harekrushna Mahtab State Library','Odisha','http://hkmsl.gov.in/','Wikidata Q55613409 P856'),('Connemara Public Library','Tamil Nadu','http://www.connemarapubliclibrarychennai.com/','Wikidata Q5161767 P856'),
                 ('State Central Library, Kerala','Kerala','http://www.statelibrary.kerala.gov.in/','Wikidata Q7603106 P856'),('Goa Central Library','Goa','http://centrallibrary.goa.gov.in/','Wikidata Q16939228 P856'),('Central Secretariat Library','Delhi',None,'Wikipedia, Ministry of Culture (India): listed, no website in source')]:
    reg.append(dict(name=n,state=st,group='National and state library bodies',funding='Central Government (Ministry of Culture)' if n in ('Raja Rammohun Roy Library Foundation','Central Secretariat Library') else 'State Government',module='Public',website=w,source=q,is_library=True))
for i,r in enumerate(reg): r['id']=f'in{i:04d}'
json.dump(reg,open('registry.json','w'),indent=1,ensure_ascii=False)
import collections; print(len(reg)); print(collections.Counter(r['group'] for r in reg)); print('no website',sum(1 for r in reg if not r['website']))
