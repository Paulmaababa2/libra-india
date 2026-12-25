# Candidate official websites for registry rows with no website in the official list; kept only if the live page title/body names the institution.
import httpx, json, re, asyncio
C={'in0006':('https://ctuap.ac.in/','tribal'),'in0007':('https://cuap.ac.in/','central university of andhra'),'in0475':('https://skuast.org/','jammu'),
'in0490':('https://ssju.ac.in/','soban'),'in0492':('https://sgou.ac.in/','open university'),'in0744':('https://razalibrary.gov.in/','raza'),
'in0754':('https://csl.gov.in/','secretariat'),'in0741':('https://crlindia.gov.in/','reference library'),'in0731':('https://www.kalakshetra.in/','kalakshetra'),
'in0483':('https://svsu.ac.in/','vishwakarma'),'in0465':('https://spumandi.ac.in/','sardar patel'),'in0264':('https://jutranchi.ac.in/','jharkhand university of technology'),
'in0226':('https://hnbumu.ac.in/','bahuguna'),'in0446':('https://rvskvv.net/','scindia'),'in0191':('https://dspmu.ac.in/','mukherjee'),'in0254':('https://jwu.ac.in/','women'),
'in0381':('https://murshidabaduniversity.ac.in/','murshidabad'),'in0074':('https://apu.ac.in/','arunachal'),'in0481':('https://skau.ac.in/','ayush')}
async def chk(c,k,u,kw):
    try:
        r=await c.get(u); t=r.text[:200000].lower()
        ok=r.status_code<400 and kw in t; return k,u,r.status_code,ok,str(r.url)
    except Exception as e: return k,u,None,False,type(e).__name__
async def main():
    async with httpx.AsyncClient(timeout=25,follow_redirects=True,verify=False,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) Chrome/124'}) as c:
        res=await asyncio.gather(*[chk(c,k,u,kw) for k,(u,kw) in C.items()])
    good={}
    for k,u,st,ok,fin in res:
        print(k,u,st,ok,fin)
        if ok: good[k]=fin
    json.dump(good,open('filled_sites.json','w'),indent=1)
asyncio.run(main())
