import json,re,collections
REG=json.load(open('registry.json')); L=json.load(open('caps/_log.json')); J=json.load(open('caps/_jlog.json'))
out=[]
for R in REG:
    v=dict(L[R['id']])
    if J.get(R['id'],{}).get('status')=='captured': v=dict(J[R['id']])
    v.update({k:R[k] for k in ('state','funding','module','source')}); v['is_library']=R.get('is_library',False)
    if v['status']=='captured':
        t=open(f"caps/{R['id']}.txt").read(); body=t.split('Markdown Content:',1)[-1]
        v['chars']=len(re.sub(r'\s+',' ',body))
        libword=len(re.findall(r'librar|पुस्तकालय|ग्रंथालय',body,re.I))
        v['library_mentions']=libword
        if v['chars']<1500: v['quality']='thin'
        elif libword<3 and not v['is_library']: v['quality']='not_library_content'
        else: v['quality']='ok'
        from urllib.parse import urlparse
        lu=urlparse(v['library_url']); hf=urlparse(v.get('home_final') or v['website'] or '')
        if not v['is_library'] and lu.netloc.replace('www.','')==hf.netloc.replace('www.','') and lu.path.strip('/') in ('','en','hi','index.php','index.html','home') and not lu.query: v['quality']='homepage_not_library'
    out.append(v)
json.dump(out,open('crawl_merged.json','w'),indent=1,ensure_ascii=False)
c=collections.Counter((v['status'],v.get('quality')) for v in out); print(c)
print(collections.Counter((v['group'],v['status']=='captured' and v.get('quality')=='ok') for v in out))
