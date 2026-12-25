"""Identity and content check for every re-crawl capture before it is merged."""
import json,re,os
from urllib.parse import urlparse
D='./recrawl'
R={r['id']:r for r in json.load(open('./registry.json'))}
STOP=set('of the and for in at university institute national indian india vishwavidyalaya vidyalaya college sciences science technology state central'.split())
def toks(s): return [w for w in re.findall(r'[a-z]+',s.lower()) if len(w)>2]
def acr(name): return ''.join(w[0] for w in re.findall(r'[A-Za-z]+',name) if w.lower() not in ('of','the','and','for','in','at'))
out={}
for n in (4,5,6):
  L=json.load(open(f'{D}/log{n}.json'))
  for k,v in L.items():
    if v['status']!='captured': continue
    if k in out and out[k]['ok']: continue
    t=open(f'{D}/{k}.txt').read() if os.path.exists(f'{D}/{k}.txt') else ''
    body=t.split('Markdown Content:',1)[-1]
    name=re.sub(r'\(.*?\)','',R[k]['name']); full=R[k]['name']
    key=[w for w in toks(full) if w not in STOP]
    hay=((v.get('home_title') or '')+' '+(v.get('library_title') or '')+' '+body[:6000]).lower()
    hit=sum(1 for w in set(key) if w in hay); need=max(1,min(2,len(set(key))))
    a=acr(name).lower(); ahit=len(a)>=3 and a in urlparse(v['library_url']).netloc.lower()
    lib=bool(re.search(r'librar|knowledge resource|pustakalaya|opac',hay))
    reasons=[]
    if len(body.strip())<500: reasons.append('page text under 500 characters')
    if hit<need and not ahit: reasons.append(f'institution name not found on page ({hit}/{need} name words)')
    if not lib: reasons.append('no library wording on page')
    def dom(u):
        h=urlparse(u if '://' in u else 'http://'+u).netloc.lower().split(':')[0]
        h=h[4:] if h.startswith('www.') else h
        return h
    lhost=dom(v['library_url']); allowed={dom(R[k].get('website') or '').rstrip(','), dom(v.get('website') or '')}
    redirected=any(t[0].rstrip('/').split('//')[-1].replace('www.','').split('/')[0]==dom(R[k].get('website') or '').rstrip(',') and t[2] and t[2]<400 for t in v['tries']) and dom(v.get('home') or '')==lhost.split('/')[0]
    same=any(lhost==d or lhost.endswith('.'+d) for d in allowed if d)
    if not same:
        ht=(v.get('home_title') or '').lower()
        if sum(1 for w in set(key) if w in ht)<need and not redirected: reasons.append('address variant leads to a different site (home title does not name the institution)')
    if 'lis.' in v['library_url'] : reasons.append('department of library science, not the library')
    out[k]=dict(ok=not reasons,reasons=reasons,log=n,name=R[k]['name'],url=v['library_url'],chars=len(body))
json.dump(out,open(f'{D}/validated.json','w'),indent=1)
print(sum(o['ok'] for o in out.values()),'pass of',len(out))
for k,o in out.items():
  if not o['ok']: print(k,o['name'][:45],'|',o['url'][:50],'|',o['reasons'])
# Hand review of the automatic result (each page opened and read)
MANUAL={'in0242':(False,'the Wikipedia match was IIIT Hyderabad, a different institution from IIIT Bhubaneswar; not used'),
 'in0713':(True,'listed iifpt.edu.in redirects to niftem-t.ac.in (institute renamed NIFTEM-Thanjavur); library page confirmed by reading'),
 'in0739':(True,'IRMA is now Tribhuvan Sahkari University; homepage links tsu.ac.in; library page under About IRMA > Infrastructure and services'),
 'in0273':(False,'address answers with a server test page, not a library page'),
 'in0263':(False,'E-Library menu item points back to a placeholder page'),
 'in0690':(False,'page found is a purchase notice about the library, not the library page')}
for k,(ok,why) in MANUAL.items():
    if k in out: out[k]['ok']=ok; out[k]['reasons']=[] if ok else [why]; out[k]['hand_review']=why
json.dump(out,open(f'{D}/validated.json','w'),indent=1)
print('after hand review',sum(o['ok'] for o in out.values()),'pass of',len(out))
