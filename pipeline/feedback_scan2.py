"""Release 3.6 feedback scan: every page read in release 3.5 (main + v3.4 linked + subcrawl2 pages)."""
import json,re,collections
exec(open('/srv/libra/india/feedback_scan.py').read().split('out={}')[0])  # D, PAT
IDX=json.load(open('subcrawl/index.json')); IDX2=json.load(open('subcrawl2/index.json'))
out={};cnt=collections.Counter()
for L in D['libraries']:
    k=L['key']; pr={u.rstrip('/').lower() for u in L['pages_read']}; pages=[]
    try: pages.append((L['url'],open(f'caps/{k}.txt',encoding='utf-8',errors='ignore').read()))
    except FileNotFoundError: pass
    for idx,pg in ((IDX,'subcrawl/pages'),(IDX2,'subcrawl2/pages')):
        for r in idx.get(k,[]):
            if r.get('used') and r['final'].rstrip('/').lower() in pr:
                try: pages.append((r['final'],open(f"{pg}/{k}_{r['n']:02d}.txt",encoding='utf-8',errors='ignore').read()))
                except FileNotFoundError: pass
    rec={'pages_scanned':len(pages)}
    for kk,p in PAT.items():
        for u,t in pages:
            m=re.search(p,t,re.I)
            if m:
                s=max(0,m.start()-90);rec[kk]=re.sub(r'\s+',' ',t[s:m.end()+90]).strip();rec[kk+'_url']=u;cnt[kk]+=1;break
    out[k]=rec
json.dump(out,open('feedback_scan2.json','w'),ensure_ascii=False,indent=0)
print(len(out),dict(cnt),'pages',sum(r['pages_scanned'] for r in out.values()))
