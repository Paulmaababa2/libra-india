"""Merge the re-check of the 179 institutions whose website was not reachable on the first capture.
Accepted pages = automatic identity/content check + hand review (recrawl/validated.json)."""
import json,re,os,shutil,collections
from urllib.parse import urlparse
D='/srv/libra/india'; RC=D+'/recrawl'
if not os.path.exists(D+'/crawl_merged_v31.json'): shutil.copy(D+'/crawl_merged.json',D+'/crawl_merged_v31.json')
C=json.load(open(D+'/crawl_merged_v31.json'))
L4,L5,L6=[json.load(open(f'{RC}/log{n}.json')) for n in (4,5,6)]
V=json.load(open(f'{RC}/validated.json'))
V['in0506']['ok']=False; V['in0506']['reasons']=['only a sub-centre library page was found, not the university library']
WRONG={k for k,o in V.items() if any('different site' in r or 'different institution' in r for r in o['reasons'])}
NOTHOME=re.compile(r'one moment, please|parking page|error: the request could not be satisfied|server test page',re.I)
def host(u):
    h=urlparse(u if '://' in u else 'http://'+u).netloc.lower(); return h[4:] if h.startswith('www.') else h
def changed(a,b): return host(a.rstrip(','))!=host(b)
out=[];log=[]
for v in C:
    if v['status']!='homepage_unreachable': out.append(v); continue
    i=v['id']; logs=[(n,L[i]) for n,L in ((6,L6),(5,L5),(4,L4)) if i in L]
    v=dict(v); v['first_capture_utc']=v.get('utc'); v['rechecks']=[dict(pass_=n,utc=r['utc'],status=r['status'],website=r.get('website'),attempts=len(r.get('tries',[]))) for n,r in logs]
    if V.get(i,{}).get('ok'):
        n=V[i]['log']; r={4:L4,5:L5,6:L6}[n][i]
        shutil.copy(f'{RC}/{i}.txt',f'{D}/caps/{i}.txt')
        if r.get('website') and changed(v['website'],r['website']):
            v['listed_website']=v['website']; v['website']=r['website']; v['website_source']=r.get('website_source')
        v.update(status='captured',utc=r['utc'],home_final=r.get('home'),home_title=r.get('home_title'),library_url=r['library_url'],
                 method=r['method']+' (re-check)',library_title=r.get('library_title'),recheck_route=r.get('home_route'),recheck_note=V[i].get('hand_review',''))
        v.pop('error',None)
        body=open(f'{D}/caps/{i}.txt').read().split('Markdown Content:',1)[-1]
        v['chars']=len(re.sub(r'\s+',' ',body)); libword=len(re.findall(r'librar|पुस्तकालय|ग्रंथालय',body,re.I)); v['library_mentions']=libword
        v['quality']='thin' if v['chars']<1500 else 'not_library_content' if (libword<3 and not v['is_library']) else 'ok'
    else:
        reached=[r for n,r in logs if r['status'] in ('library_page_not_found','captured') and i not in WRONG and not NOTHOME.search(r.get('home_title') or '')]
        if not reached and any(NOTHOME.search(r.get('home_title') or '') for n,r in logs): v['recheck_note']='the address answered only with a parking, bot-check or error page'
        if reached:
            r=reached[0]; v.update(status='library_page_not_found',utc=r['utc'],home_final=r.get('home'),home_title=r.get('home_title'))
            if r.get('website') and changed(v['website'],r['website']): v['listed_website']=v['website']; v['website']=r['website']; v['website_source']=r.get('website_source')
            if i in V: v['recheck_note']='; '.join(V[i]['reasons'])
        else:
            v['utc']=max(r['utc'] for n,r in logs) if logs else v['utc']
            if i in WRONG or i in V and not V[i]['ok'] and any('different institution' in x for x in V[i]['reasons']): v['recheck_note']=('; '.join(V[i]['reasons']) if i in V and V[i]['reasons'] else 'an address variant answered, but it belongs to a different institution; not used')
    log.append(dict(id=i,name=v['name'],group=v['group'],first=v['first_capture_utc'],recheck=v['utc'],result=v['status'],quality=v.get('quality'),
                    listed_website=v.get('listed_website') or v['website'],website_used=v['website'],website_source=v.get('website_source',''),library_url=v.get('library_url',''),note=v.get('recheck_note','')))
    out.append(v)
json.dump(out,open(D+'/crawl_merged.json','w'),indent=1,ensure_ascii=False)
json.dump(log,open(RC+'/recheck_register.json','w'),indent=1,ensure_ascii=False)
print(collections.Counter((x['result'],x['quality']) for x in log))
print(collections.Counter(x['group'] for x in log if x['result']=='homepage_unreachable'))
print(collections.Counter(x['status'] for x in out))
