import json,re,sys,asyncio,httpx,os,time
src=open('/srv/libra/india/crawl.py').read()
ns={}; exec(src.split('def to_text')[0].split('BUDGET =')[0]+'\ndef to_text'+src.split('def to_text')[1].split('\nasync def main')[0], ns); to_text=ns['to_text']
from urllib.parse import urljoin,urldefrag,urlparse
REFS=[('MIT Libraries','Massachusetts Institute of Technology','United States','https://libraries.mit.edu/'),
      ('Cambridge University Libraries','University of Cambridge','United Kingdom','https://www.libraries.cam.ac.uk/'),
      ('University of Toronto Libraries','University of Toronto','Canada','https://library.utoronto.ca/'),
      ('UCLA Library','University of California, Los Angeles','United States','https://www.library.ucla.edu/'),
      ('HKU Libraries','The University of Hong Kong','Hong Kong SAR, China','https://www.lib.hku.hk/')]
KW=re.compile(r'about|service|polic|open access|open scholarship|repositor|accessib|disabilit|staff|people|directory|annual report|strateg|feedback|ask|chat|contact|event|exhibit|workshop|training|instruction|teaching|book a|booking|room|space|statistic|assessment|facts|research support|data|copyright|scholarly|publishing|thes[ie]s|digital|makerspace|studio|lab\b|hours|visit|borrow|interlibrary|guide|faq|help|news|newsletter|mission|vision|orientation|new arrivals|new books|mobile app|technology|ai\b|artificial',re.I)
LINK=re.compile(r'\[([^\]]{2,90})\]\((https?://[^)\s]+)\)')
BAD=re.compile(r'\.(pdf|jpe?g|png|gif|docx?|xlsx?|pptx?|zip|mp4)(\?|$)|facebook|twitter|x\.com|instagram|youtube|linkedin|mailto:|javascript:|login|signin|shib|calendar\.|/search\?',re.I)
H={'User-Agent':'LIBRA-India research reader (public evidence of library services)'}
async def get(cl,u):
    p=await asyncio.create_subprocess_exec('curl','-sL','-m','25','-A','LIBRA-India research reader','-w','\n%{http_code} %{content_type} %{url_effective}',u,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.DEVNULL)
    o,_=await p.communicate(); o=o.decode('utf-8','replace'); body,_,tail=o.rpartition('\n')
    parts=tail.split(' ')
    if len(parts)>=3 and parts[0]=='200' and 'html' in parts[1]: return parts[-1],to_text(body,parts[-1])
    return None,None
async def main():
    out=[]
    async with httpx.AsyncClient(timeout=25,follow_redirects=True,headers=H) as cl:
        for name,inst,ctry,home in REFS:
            fu,T=await get(cl,home); pages=[(fu,T)] if T else []
            host=urlparse(home).netloc.replace('www.','')
            cand=[]; seen={home.rstrip('/')}
            for a,h in LINK.findall(T or ''):
                h=urldefrag(h)[0]
                if host not in urlparse(h).netloc or BAD.search(h) or h.rstrip('/') in seen or not KW.search(a+' '+h): continue
                seen.add(h.rstrip('/')); cand.append(h)
            res=await asyncio.gather(*[get(cl,h) for h in cand[:30]])
            pages+=[(u,t) for u,t in res if t]
            for i,(u,t) in enumerate(pages): open(f'global/pages/{host}_{i:02d}.txt','w').write(t)
            out.append(dict(name=name,institution=inst,country=ctry,url=home,host=host,pages=[u for u,_ in pages],candidates=len(cand)))
            print(name,len(pages),'of',1+min(30,len(cand)))
    json.dump(out,open('global/index.json','w'),indent=1)
asyncio.run(main())
