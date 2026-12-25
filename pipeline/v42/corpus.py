import json,os,re,datetime
B='/srv/libra/india'
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
def mt(p): return datetime.datetime.utcfromtimestamp(os.path.getmtime(p)).strftime('%Y-%m-%dT%H:%M:%SZ')
def body(t):
    i=t.find('Markdown Content:'); return t[i+17:] if i>=0 else t
def norm(u): return re.sub(r'/+$','',re.sub(r'^https?://(www\.)?','',(u or '').strip())).lower()
pages={}
def add(k,url,utc,path,kind):
    if not os.path.exists(path): return
    t=open(path,errors='ignore').read()
    if len(t)<200: return
    pages.setdefault(k,[]).append({'url':url,'utc':utc,'kind':kind,'path':path,'text':body(t)})
for L in D['libraries']:
    k=L['key']; p=f'{B}/caps/{k}.txt'
    if os.path.exists(p):
        t=open(p,errors='ignore').read(); m=re.search(r'URL Source:\s*(\S+)',t)
        add(k,m.group(1) if m else L['url'],L['captured'],p,'library page')
for d in ['subcrawl','subcrawl2','v38/ext']:
    idx=json.load(open(f'{B}/{d}/index.json'))
    for k,lst in idx.items():
        for e in lst:
            if not e.get('used'): continue
            add(k,e.get('final') or e['url'],e.get('utc',''),f"{B}/{d}/pages/{k}_{e['n']:02d}.txt",'linked page')
idx=json.load(open(f'{B}/v40/docs/index.json'))
for fid,e in idx.items():
    if not e.get('used'): continue
    p=f'{B}/v40/docs/pages/{fid}.txt'
    if os.path.exists(p): add(e['key'],e['url'],e.get('utc') or mt(p),p,'library document (PDF)')
# dedupe by url
for k,lst in pages.items():
    seen=set();out=[]
    for x in lst:
        n=norm(x['url'])
        if n in seen: continue
        seen.add(n); out.append(x)
    pages[k]=out
if __name__=='__main__':
    tot=sum(len(v) for v in pages.values()); pr=sum(len(L.get('pages_read') or [L['url']]) for L in D['libraries'])
    print('libs with pages',len(pages),'pages',tot,'pages_read total',pr)
    miss=0;extra=0
    for L in D['libraries']:
        a={norm(u) for u in (L.get('pages_read') or [L['url']])}; b={norm(x['url']) for x in pages.get(L['key'],[])}
        miss+=len(a-b); extra+=len(b-a)
    print('in pages_read but no text',miss,'text not in pages_read',extra)
    print('no utc',sum(1 for v in pages.values() for x in v if not x['utc']))
