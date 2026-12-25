"""For institutions still unreachable, read the 'Website' field of the institution's Wikipedia infobox (through r.jina.ai)
to find the current official address. The article title must share most name words with the registered name."""
import asyncio,json,os,re,sys,time
from urllib.parse import quote
import httpx
B=float(sys.argv[1]) if len(sys.argv)>1 else 105
L=json.load(open('./recrawl/log4.json')); OF='./recrawl/wp.json'
W=json.load(open(OF)) if os.path.exists(OF) else {}
todo=[i for i,v in L.items() if v['status']=='still_unreachable' and (i not in W or not W[i].get('title'))]
STOP={'of','the','and','university','institute','india','indian','national','state','for','in','&'}
def toks(s): return {w for w in re.findall(r'[a-z]+',s.lower()) if w not in STOP and len(w)>2}
async def one(c,i):
    nm=re.sub(r'\[.*?\]','',L[i]['name']).strip()
    async def g(u):
        for k in range(3):
            try:
                r=await c.get('https://r.jina.ai/'+u,timeout=httpx.Timeout(50,connect=15))
                if r.status_code==429: await asyncio.sleep(10); continue
                return r.text
            except Exception: await asyncio.sleep(3)
        return ''
    t=await g('https://en.wikipedia.org/wiki/Special:Search?search='+quote(nm)+'&go=Go')
    if not t: return dict(status='error')
    if 'Search results' in t[:300]:
        m=re.search(r'\]\((https://en\.wikipedia\.org/wiki/(?!Special:|Help:|Wikipedia:)[^)\s"]+)',t[t.find('Search results'):][600:] if False else t.split('results',2)[-1])
        if m: t=await g(m.group(1))
    m=re.search(r'^Title:\s*(.*)$',t,re.M); title=(m.group(1) if m else '').replace(' - Wikipedia','')
    a,b=toks(nm),toks(title); ov=len(a&b)/max(1,len(a))
    w=re.search(r'Website\s*\|?\s*\[([^\]]+)\]\((https?://[^)\s]+)\)',t) or re.search(r'\[Official website\]\((https?://[^)\s]+)\)',t)
    return dict(status='ok' if w and ov>=0.6 else 'no_match',title=title,overlap=round(ov,2),website=(w.group(w.lastindex)) if w else None)
async def main():
    t0=time.time();sem=asyncio.Semaphore(int(os.environ.get('C',3)))
    async with httpx.AsyncClient(follow_redirects=True) as c:
        async def run(i):
            async with sem:
                if time.time()-t0>B-55: return
                W[i]=await one(c,i)
        await asyncio.wait([asyncio.create_task(run(i)) for i in todo],timeout=B-2)
    json.dump(W,open(OF,'w'),indent=1,ensure_ascii=False)
    import collections;print(len(W),'of',len(todo)+len([i for i in W if i not in todo]),collections.Counter(v['status'] for v in W.values()))
asyncio.run(main())
