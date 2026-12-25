# Second rule: where an institution runs a dedicated library website (library.<domain> or lib.<domain>),
# that site is the library homepage and is preferred to a page inside the institution site.
import asyncio, json, os, re, shutil, httpx, datetime
from urllib.parse import urlparse
import types, sys as _s
C=types.ModuleType('C'); _s.argv=['x']; exec(open('crawl.py').read().split('async def main')[0], C.__dict__)
M=json.load(open('crawl_merged.json')); os.makedirs('caps_prev',exist_ok=True)
def root(u):
    h=urlparse(u).netloc.lower().split(':')[0]
    return h[4:] if h.startswith('www.') else h
async def probe(c,R,sem):
    if not R.get('website'): return None
    lu=R.get('library_url') or ''
    if re.match(r'https?://(library|lib|centrallibrary)\.',lu): return None
    d=root(R.get('home_final') or R['website'])
    async with sem:
        for p in ('https://library.{d}/','https://lib.{d}/','http://library.{d}/'):
            u=p.format(d=d); st,fin,body=await C.get(c,u)
            if st and st<400 and len(body)>400 and root(fin).endswith(d) and re.search(r'librar|granthalay',C.title_of(body)+' '+body[:20000],re.I):
                txt=C.to_text(body,fin)
                if len(txt)>=1500: return R['id'],fin,C.title_of(body),txt,st
    return None
async def main():
    sem=asyncio.Semaphore(60)
    async with httpx.AsyncClient(headers=C.UA,follow_redirects=True,verify=False,timeout=10) as c:
        res=await asyncio.wait_for(asyncio.gather(*[probe(c,R,sem) for R in M]),110)
    n=0; now=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    for r in res:
        if not r: continue
        i,fin,t,txt,st=r; R=next(x for x in M if x['id']==i)
        if os.path.exists(f'caps/{i}.txt'): shutil.copy(f'caps/{i}.txt',f'caps_prev/{i}.txt')
        R.update(prev_library_url=R.get('library_url'),status='captured',quality='ok',library_url=fin,library_title=t,library_status=str(st),chars=str(len(txt)),
                 method='dedicated library website on the institution domain',utc=now)
        open(f'caps/{i}.txt','w').write(f'Title: {t}\n\nURL Source: {fin}\n\nMarkdown Content:\n{txt}'); n+=1
        print(i,R['name'],fin,len(txt))
    json.dump(M,open('crawl_merged.json','w')); print('updated',n)
asyncio.run(main())
