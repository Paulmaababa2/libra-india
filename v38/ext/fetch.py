"""Release 3.8.1 evidence-page extension: for every library, up to 6 further linked pages whose link text names a
service (open access, e-resources, events, training, policies, feedback ...) on the library's own site. Same reader
(to_text from crawl.py) and same user agent as the 3.4/3.5 rounds. Resumable; one budget per run."""
import asyncio,json,os,re,sys,time,datetime
sys.path.insert(0,'/srv/libra/india')
src=open('/srv/libra/india/crawl.py').read().split('def title_of')[0]
ns={}; exec(src.split('def to_text')[0].split('BUDGET =')[0]+'\ndef to_text'+src.split('def to_text')[1], ns); to_text=ns['to_text']
import httpx,warnings; warnings.filterwarnings('ignore')
B=float(sys.argv[1]) if len(sys.argv)>1 else 95
OUT='/srv/libra/india/v38/ext/pages'; os.makedirs(OUT,exist_ok=True); IDX='/srv/libra/india/v38/ext/index.json'
C=json.load(open('/srv/libra/india/v38/ext/cands.json'))
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36 LIBRA-India-study','Accept-Language':'en-IN,en;q=0.9,hi;q=0.6'}
async def one(c,k,rows_in,sem,idx):
    async with sem:
        rows=[]
        for n,r in enumerate(rows_in):
            try:
                x=await c.get(r['url'],timeout=15); st=x.status_code; fin=str(x.url); ct=x.headers.get('content-type','')
                page=x.text if ('html' in ct or 'text' in ct) else ''
            except Exception as e: st,fin,page='error:'+type(e).__name__,r['url'],''
            txt=to_text(page,fin) if page else ''
            ok=st==200 and len(txt)>=300
            if ok: open(f"{OUT}/{k}_{n:02d}.txt",'w',encoding='utf-8').write(txt)
            rows.append(dict(n=n,url=r['url'],final=fin,anchor=r['anchor'],status=st,chars=len(txt),used=ok,utc=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')))
        idx[k]=rows
async def main():
    idx=json.load(open(IDX)) if os.path.exists(IDX) else {}
    todo=[(k,v) for k,v in C.items() if v and k not in idx]; t0=time.time(); sem=asyncio.Semaphore(40)
    async with httpx.AsyncClient(headers=UA,follow_redirects=True,verify=False,limits=httpx.Limits(max_connections=80)) as c:
        ts=[asyncio.create_task(one(c,k,v,sem,idx)) for k,v in todo]
        done,pend=await asyncio.wait(ts,timeout=B)
        for p in pend: p.cancel()
    json.dump(idx,open(IDX,'w'),indent=0)
    print('done',len(idx),'of',sum(1 for v in C.values() if v),round(time.time()-t0))
asyncio.run(main())
