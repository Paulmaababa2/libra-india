import json,sys,datetime,re,httpx,warnings;warnings.filterwarnings('ignore')
import sys; _A=sys.argv[1]; sys.argv=sys.argv[:1]
src=open('./crawl3.py').read(); exec(src[src.index('import asyncio'):src.index('async def get(')])
L=json.load(open('./recrawl/log6.json'))
T=json.load(open(_A))
for k,(u,how) in T.items():
    try:
        r=httpx.get(u,headers=UA,follow_redirects=True,verify=False,timeout=30); b=r.text; st=r.status_code; route='direct'
        if st>=400 or len(b)<600: raise Exception(st)
    except Exception as e:
        try: r=httpx.get('https://r.jina.ai/'+u,timeout=45); b=r.text; st=r.status_code; route='reader'
        except Exception as e2: print(k,'fail',e,e2); continue
    txt=to_text(b,u) if '<' in b[:2000] else b
    if st>=400 or len(txt)<400: print(k,'thin/fail',st,len(txt)); continue
    v=L[k]; v['tries'].append([u,route,st]); v.update(status='captured',library_url=u,method=how+(' (read through a public reader)' if route=='reader' else ''),library_title=title_of(b) if '<' in b[:2000] else b.split('\n')[0][7:],chars=len(txt),utc=datetime.datetime.utcnow().isoformat(timespec='seconds')+'Z')
    open(f'./recrawl/{k}.txt','w').write(f'Title: {v["library_title"]}\n\nURL Source: {u}\n\nMarkdown Content:\n{txt}')
    print(k,'captured',route,st,len(txt))
json.dump(L,open('./recrawl/log6.json','w'),indent=1,ensure_ascii=False)
