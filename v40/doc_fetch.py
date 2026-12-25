import json,os,time,asyncio,httpx,pypdfium2 as pdfium,re
C=json.load(open('docs/cands.json')); IX='docs/index.json'
idx=json.load(open(IX)) if os.path.exists(IX) else {}
T0=time.time(); CAP=160*2**20
jobs=[(k,i,c) for k,v in C.items() for i,c in enumerate(v) if f'{k}_{i}' not in idx]
async def one(cl,k,i,c,sem):
    async with sem:
        if time.time()-T0>95: return
        rec=dict(key=k,url=c['url'],anchor=c['anchor'],used=False)
        try:
            async with cl.stream('GET',c['url']) as r:
                rec['status']=r.status_code; b=bytearray()
                if r.status_code==200:
                    async for ch in r.aiter_bytes():
                        b+=ch
                        if len(b)>CAP: rec['note']='too large'; break
            if rec['status']==200 and b[:5]==b'%PDF-' and len(b)<=CAP:
                d=pdfium.PdfDocument(bytes(b)); n=min(len(d),100)
                t='\n'.join(d[j].get_textpage().get_text_range() for j in range(n))
                t=re.sub(r'[ \t]+',' ',t); rec['pages']=len(d); rec['chars']=len(t)
                if len(t)>300:
                    open(f'docs/pages/{k}_{i}.txt','w').write(t); rec['used']=True
                else: rec['note']='no text layer (scanned)'
            elif rec['status']==200 and 'note' not in rec: rec['note']='not a PDF'
        except Exception as e: rec['note']=type(e).__name__
        idx[f'{k}_{i}']=rec; json.dump(idx,open(IX,'w'),indent=0)
async def main():
    os.makedirs('docs/pages',exist_ok=True); sem=asyncio.Semaphore(10)
    async with httpx.AsyncClient(timeout=httpx.Timeout(30,read=30),follow_redirects=True,verify=False,headers={'User-Agent':'LIBRA-India research reader (public evidence of library services)'}) as cl:
        await asyncio.gather(*[one(cl,k,i,c,sem) for k,i,c in jobs])
async def guard():
    try: await asyncio.wait_for(main(),timeout=95)
    except asyncio.TimeoutError: pass
asyncio.run(guard()); json.dump(idx,open(IX,'w'),indent=0)
print('done',len(idx),'of',sum(len(v) for v in C.values()),'used',sum(1 for r in idx.values() if r['used']))
