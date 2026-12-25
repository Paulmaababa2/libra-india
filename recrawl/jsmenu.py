"""Render homepages that hide their menus in JavaScript and collect library links."""
import asyncio,json,re,httpx,sys
L=json.load(open('./recrawl/log6.json'))
ids=[k for k,v in L.items() if v['status']=='library_page_not_found']
LIBW=re.compile(r'librar|knowledge\s*resource|pustakalaya|granthalaya|learning\s*resource|\bkrc\b|\blrc\b|opac',re.I)
out={}
async def go(c,k):
    u=L[k]['home']
    try:
        r=await c.get('https://r.jina.ai/'+u,headers={'X-With-Links-Summary':'true'},timeout=60)
        t=r.text
    except Exception as e: out[k]={'err':type(e).__name__}; return
    links=re.findall(r'\[([^\]]{0,80})\]\((https?://[^)\s]+)\)',t)
    hits=[(a,b) for a,b in links if LIBW.search(a+' '+b) and not re.search(r'\.(pdf|jpg|png)$',b,re.I)]
    out[k]={'home':u,'n':len(links),'hits':list(dict.fromkeys(hits))[:8]}
async def main():
    async with httpx.AsyncClient(follow_redirects=True,verify=False) as c:
        await asyncio.gather(*[go(c,k) for k in ids])
asyncio.run(main())
json.dump(out,open('./recrawl/jsmenu.json','w'),indent=1)
for k,v in out.items(): print(k,v.get('n'),v.get('err',''),v.get('hits',[])[:4])
