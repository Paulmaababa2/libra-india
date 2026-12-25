"""Release 3.5: add the libraries found by discover/discover.py + drender.py to the scored set, and correct the
register statuses that the re-check showed to be wrong. Input/Output: site libra.json (baseline kept in libra_v34_final.json)."""
import json,re,shutil
D=json.load(open('/srv/libra/india/libra_v34_final.json'))
X=json.load(open('/srv/libra/india/discover/index.json'))
src=open('/srv/libra/india/build_libra.py').read()
ns={'re':re,'json':json}; exec(src[src.index('ALIAS='):src.index('def libtitle')].replace("nirf_idx=[","NIRF=json.load(open('/srv/libra/india/nirf2025_lists.json'))\nnirf_idx=["),ns)
exec(src[src.index('def libtitle'):src.index('EXCLUDE=')],ns)
R={r['id']:r for r in D['register']}; urls={re.sub(r'^https?://(www\.)?','',l['url']).rstrip('/').lower():l['key'] for l in D['libraries']}
SOC=re.compile(r"(facebook\.com|//x\.com|twitter\.com|instagram\.com|youtube\.com|linkedin\.com)/[^\s)\"'?#]+",re.I)
added=[];dups=[];blocked=[];rejected=[]
def strict_ok(T):
    t=re.sub(r'\]\([^)]*\)',']',T); t=re.sub(r'https?://\S+',' ',t).lower()
    n=len(re.findall(r'librar|पुस्तकालय|ग्रंथालय|granthalay',t))
    if re.search(r'page not found|\b404\b|not found|error page',t[:250]): return False,'error page (page not found)'
    if n<5: return False,f'not about the library: {n} library mentions in the page text once link addresses are ignored (5 needed)'
    return True,''
BLOCK={'in0055','in0273','in0596','in0653'}
for k,v in sorted(X.items()):
    r=R[k]
    if k in BLOCK:
        r['status_v34']=r['status']; r['status']='Library site refuses access from outside India (checked 24 Dec 2026)'
        r['library_url']=[t['url'] for t in v['tried'] if t['status']==403][0]; blocked.append(k); continue
    f=v['found']
    if not f: continue
    nz=re.sub(r'^https?://(www\.)?','',f['url']).rstrip('/').lower()
    if nz in urls:
        r['status_v34']=r['status']; r['status']=f"Same library page as {urls[nz]} (institution listed twice)"; dups.append(k); continue
    T=open(f'/srv/libra/india/discover/pages/{k}.txt',encoding='utf-8').read()
    ok,why=strict_ok(T)
    if not ok:
        r['status_v34']=r['status']; r['status']='Page found was not about the library' if 'error' not in why else r['status']
        r['recheck_v35']=f"{f['url']}: {why}"; rejected.append((k,why)); continue
    urls[nz]=k
    open(f'/srv/libra/india/caps/{k}.txt','w',encoding='utf-8').write(T)
    title=T.strip().split('\n')[0][:120]
    soc='; '.join(dict.fromkeys(m.group(0).split('//',1)[-1].lower() for m in SOC.finditer(T) if not re.search(r'share|intent|sharer',m.group(0),re.I)))
    l=dict(key=k,name=r['name'],short=r['name'],parent=r['name'],library=(ns['libtitle'](dict(name=r['name'],library_title=title)) if re.search(r'librar|पुस्तकालय|ग्रंथालय',title,re.I) else (r['name'] if 'librar' in r['name'].lower() else r['name']+' Library')),state=r['state'],type=r['type'],
           funding=r.get('funding'),module='Academic',home=r['website'] if r['website'].startswith('http') else 'http://'+r['website'],url=f['url'],
           method=f['how']+' (release 3.5 re-check)',captured=v['utc'],chars=len(T),geo=r.get('geo'),holdings={},social=soc,
           feedback=dict(channel=False,channel_excerpt='',testimonials='',suggestion='',survey_results='',external=None),
           nirf=ns['nirf_for'](r['name']),marks={},evidence={},dims={},TSC=0,CSI=0,TMI=0,band='Emerging',rank=0,n=0,plan={},pages_read=[f['url']],new_v35=True)
    D['libraries'].append(l); r['status_v34']=r['status']; r['status']='Scored'; r['library_url']=f['url']; added.append(k)
for k,r in R.items():
    if r.get('status_v34') is None and r['status'].startswith('Page found was a departmental'): pass
json.dump(D,open('/srv/libra/glpir-site/data/libra.json','w'),ensure_ascii=False,separators=(',',':'))
print('rejected',rejected)
print('added',len(added),'dups',dups,'blocked',blocked)
print([(l['key'],l['library'][:40],[n['list'] for n in l['nirf']]) for l in D['libraries'] if l.get('new_v35')][:40])
