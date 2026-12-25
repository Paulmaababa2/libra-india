"""Re-check every institution whose website was not reachable on the first capture (23 Dec 2026).
Routes tried, in order, for each institution:
  1 the listed address and its variants (http/https, with/without www, .ac.in <-> .edu.in, .nic.in -> .ac.in)
  2 the same addresses through two public readers (r.jina.ai, api.allorigins.win)
Then the library page is located from the homepage that answered (links first, then common library addresses).
Every attempt is logged with URL, route, status and UTC time in recrawl/log4.json."""
import asyncio, json, os, re, sys, time, datetime
from urllib.parse import urlparse, quote
import httpx, warnings; warnings.filterwarnings('ignore')
src=open('/srv/libra/india/crawl3.py').read(); exec(src[src.index('import asyncio'):src.index('async def get(')])
OUT='/srv/libra/india/recrawl'; BUDGET=float(sys.argv[1]) if len(sys.argv)>1 else 105
LOGF=OUT+'/log5.json'; L=json.load(open(LOGF)) if os.path.exists(LOGF) else {}
C=json.load(open('/srv/libra/india/crawl_merged.json')); REGI={r['id']:r for r in REG}
L4=json.load(open(OUT+'/log4.json'));W=json.load(open(OUT+'/wp.json'))
todo=[]
for x in C:
    i=x['id']
    if L4.get(i,{}).get('status')=='still_unreachable' and W.get(i,{}).get('status')=='ok' and i not in L:
        y=dict(x); y['listed_website']=x['website']; y['website']=W[i]['website']; todo.append(y)
if os.environ.get('SHARD'): a,b=map(int,os.environ['SHARD'].split('/')); todo=[x for k,x in enumerate(todo) if k%b==a]
def variants(u):
    p=urlparse(u if '://' in u else 'http://'+u); h=p.netloc.lower(); bare=h[4:] if h.startswith('www.') else h
    hosts=[bare,'www.'+bare]
    for x,y in (('.ac.in','.edu.in'),('.edu.in','.ac.in'),('.nic.in','.ac.in')):
        if bare.endswith(x): b2=bare[:-len(x)]+y; hosts+=[b2,'www.'+b2]
    out=[]
    for hh in hosts:
        for sc in ('https','http'): out.append(f'{sc}://{hh}/')
    return list(dict.fromkeys(out))
BLOCK=re.compile(r'Target URL returned error|403 Forbidden|Access Denied|Just a moment|Attention Required|Your request was blocked|Request Rejected|Web Page Blocked|cloudflare',re.I)
async def direct(c,u):
    try:
        r=await c.get(u,timeout=httpx.Timeout(20,connect=10)); ct=r.headers.get('content-type','')
        return r.status_code,str(r.url),(r.text if ('html' in ct or 'text' in ct or not ct) else '')[:1500000]
    except Exception as e: return None,u,type(e).__name__
async def reader(c,u):
    try:
        r=await c.get('https://r.jina.ai/'+u,timeout=httpx.Timeout(45,connect=12),headers={'X-With-Links-Summary':'true','X-Return-Format':'html'})
        if r.status_code==200 and len(r.text)>600 and not BLOCK.search(r.text[:3000]): return 200,u,r.text
    except Exception: pass
    try:
        r=await c.get('https://api.allorigins.win/raw?url='+quote(u,safe=''),timeout=httpx.Timeout(40,connect=12))
        if r.status_code==200 and len(r.text)>600 and not BLOCK.search(r.text[:3000]): return 200,u,r.text
    except Exception: pass
    return None,u,''
async def fetch(c,u,tries):
    st,fin,b=await direct(c,u); tries.append([u,'direct',st])
    if st and st<400 and len(b)>300 and not BLOCK.search(b[:3000]): return 'direct',st,fin,b
    st,fin,b=await reader(c,u); tries.append([u,'reader',st])
    if st: return 'reader',st,fin,b
    return None,None,u,''
async def one(c,x):
    R=REGI[x['id']]; rec=dict(id=x['id'],name=x['name'],website=x['website'],listed_website=x.get('listed_website'),website_source='Wikipedia infobox (read through r.jina.ai)',utc=datetime.datetime.utcnow().isoformat(timespec='seconds')+'Z',tries=[])
    home=None
    vs=variants(x['website'])
    res=await asyncio.gather(*[direct(c,u) for u in vs])
    for u,(st,fin,b) in zip(vs,res):
        rec['tries'].append([u,'direct',st])
        if not home and st and st<400 and len(b)>300 and not BLOCK.search(b[:3000]): home=('direct',fin,b)
    if not home:
        rv=[vs[0]]+[u for u in vs if not urlparse(u).netloc.endswith(urlparse(vs[0]).netloc.replace('www.',''))][:1]
        res=await asyncio.gather(*[reader(c,u) for u in rv])
        for u,(st,fin,b) in zip(rv,res):
            rec['tries'].append([u,'reader',st])
            if not home and st: home=('reader',fin,b)
    if not home: rec['status']='still_unreachable'; return rec
    route,fin,body=home; rec.update(home=fin,home_route=route,home_title=title_of(body))
    if R.get('is_library'):
        lib,page,how=fin,body,'the official website is the library'
    else:
        cs,root=candidates(body,fin); rec['candidates']=[[s,u,t] for s,u,t in cs[:6]]; lib=page=None
        for s,u,t in cs[:3]:
            if s<1: break
            r2,st2,f2,b2=await fetch(c,u,rec['tries'])
            if r2 and len(b2)>400: lib,page,how=u,b2,f'linked from homepage as "{t}"'+(' (read through a public reader)' if r2=='reader' else ''); break
        if not page:
            for p in PATTERNS[:10]:
                u=p.format(d=root); st2,f2,b2=await direct(c,u); rec['tries'].append([u,'direct',st2])
                if st2 and st2<400 and len(b2)>400 and re.search(r'librar',title_of(b2)+f2,re.I) and urlparse(f2).netloc.lower().replace('www.','').endswith(root):
                    lib,page,how=f2,b2,'common library address on the institution domain'; break
    if not page: rec['status']='library_page_not_found'; return rec
    txt=to_text(page,lib) if '<' in page[:2000] else page
    rec.update(status='captured',library_url=lib,method=how,library_title=title_of(page),chars=len(txt))
    open(f'{OUT}/{x["id"]}.txt','w').write(f'Title: {rec["library_title"]}\n\nURL Source: {lib}\n\nMarkdown Content:\n{txt}')
    return rec
async def main():
    t0=time.time(); sem=asyncio.Semaphore(int(os.environ.get('CONC',30)))
    async with httpx.AsyncClient(headers=UA,follow_redirects=True,verify=False,limits=httpx.Limits(max_connections=80)) as c:
        async def run(x):
            async with sem:
                if time.time()-t0>BUDGET-50: return
                L[x['id']]=await one(c,x)
        await asyncio.wait([asyncio.create_task(run(x)) for x in todo],timeout=BUDGET-3)
    json.dump(L,open(LOGF,'w'),indent=1,ensure_ascii=False)
    import collections; print('done',len(L),'todo was',len(todo),collections.Counter(v['status'] for v in L.values()))
asyncio.run(main())
