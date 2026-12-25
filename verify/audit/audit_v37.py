import json, csv, hashlib, os, random, asyncio, openpyxl
S='/srv/libra/glpir-site/data'; O=S+'/downloads'
D=json.load(open(S+'/libra.json')); P=json.load(open('/srv/libra/india/v37/libra_pre37.json'))
LIB={l['key']:l for l in D['libraries']}
ITEMS=[i['id'] for d in D['core'] for i in d['items']]+[i['id'] for i in D['modules']['Academic']]
res=[]
def T(n,ok,info=''): res.append((n,bool(ok),info)); print(('PASS' if ok else 'FAIL'),n,info)
T('X1 no 3.6 mark removed and same libraries', sorted(LIB)==sorted(l['key'] for l in P['libraries']) and all(LIB[c['key']]['marks'].get(i) for c in P['libraries'] for i,v in c['marks'].items() if v))
T('X2 version 3.7 and changes logged', D['framework']['version'] in ('3.7','3.8','3.9','4.0') and len(D['framework'].get('changes_from_3_6',[]))==6)
M=json.load(open(O+'/manifest.json'))
bad=[f['file'] for f in M['files'] if hashlib.sha256(open(O+'/'+f['file'],'rb').read()).hexdigest()!=f['sha256']]
T('X3 manifest checksums', not bad and M['zip']['file']=='LIBRA_India_v'+(D.get('revision') or {}).get('id',D['framework']['version'])+'_all_files.zip', f"{len(M['files'])} files")
bad=0;n=0
for f in [x for x in os.listdir(O) if x.startswith('libraries_') and x.endswith('.csv') and x!='libraries_scores.csv']:
    for r in csv.DictReader(open(O+'/'+f,encoding='utf-8-sig')):
        l=LIB[r['Library ID']]; n+=1
        if float(r['Score (TSC)'])!=l['TSC'] or int(r['Place in peer group'])!=l['rank'] or r['Band']!=l['band']: bad+=1
        for i in ITEMS:
            k=[c for c in r if c.split(' ')[0]==i][0]
            if int(r[k])!=(1 if l['marks'].get(i) else 0): bad+=1
        for d in D['core']:
            k=[c for c in r if c.startswith(d['id']+' ') and c.endswith('(%)')][0]
            if abs(float(r[k])-l['dims'][d['id']])>1e-9: bad+=1
T('X4 peer-group CSVs equal libra.json', bad==0 and n==len(D['libraries']), f'{n} rows, {bad} mismatches')
wb=openpyxl.load_workbook(O+'/libraries_by_peer_group.xlsx',read_only=True); bad=0;n=0
for g in D['type_order']:
    rows=list(wb[g[:31]].values); h=rows[0]
    for r in rows[1:]:
        l=LIB[r[0]]; n+=1
        if r[h.index('Score (TSC)')]!=l['TSC'] or r[h.index('Place in peer group')]!=l['rank'] or l['type']!=g: bad+=1
T('X5 peer-group workbook equals libra.json', bad==0 and n==len(D['libraries']), f'{n} rows')
bad=0;n=0
for r in csv.DictReader(open(O+'/checks_long.csv',encoding='utf-8-sig')):
    n+=1; l=LIB[r['Library ID']]
    if int(r['Met (1/0)'])!=(1 if l['marks'].get(r['Check']) else 0): bad+=1
T('X6 long checks file', n==len(D['libraries'])*len(ITEMS) and bad==0, f'{n} rows, {bad} mismatches')
# browser checks
from playwright.async_api import async_playwright
async def web():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/chromium'); pg=await b.new_page(viewport={'width':1366,'height':900})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('http://localhost:4173/#/'); await pg.wait_for_timeout(1500)
        lead=await pg.evaluate("[...document.querySelectorAll('.ir-lc h3 a')].map(a=>a.getAttribute('href').split('/').pop())")
        exp=[sorted([l for l in D['libraries'] if l['type']==g],key=lambda l:(l['rank'],-l['TSC']))[0]['key'] for g in D['type_order']]
        nums=await pg.evaluate("[...document.querySelectorAll('.ir-lc')].map(c=>c.querySelector('.ir-lc__facts dd').textContent)")
        okm=all(nums[i].startswith(str(sum(1 for it in ITEMS if LIB[k]['marks'].get(it)))+'/') for i,k in enumerate(exp))
        T('X7 first-place cards are rank 1 of each group', lead==exp and okm, str(lead))
        random.seed(37); bad=0; sets=0
        keys=list(LIB)
        for _ in range(25):
            ids=random.sample(keys,random.randint(2,6))
            await pg.goto('http://localhost:4173/#/compare?ids='+','.join(ids)); await pg.wait_for_timeout(250)
            v=await pg.evaluate("[...document.querySelectorAll('.cmp-tbl')[0].querySelectorAll('tbody tr')].slice(0,5).map(tr=>[...tr.querySelectorAll('td')].map(td=>td.textContent.replace('▲','').trim()))")
            for j,k in enumerate(ids):
                l=LIB[k]; met=sum(1 for it in ITEMS if l['marks'].get(it))
                exp_=[f"{l['TSC']:.1f}",f"{l['CSI']:.1f}",f"{l['TMI']:.1f}",str(met),f"{l['rank']} / {l['n']}"]
                if [x[j] for x in v]!=exp_: bad+=1
            mx=await pg.evaluate("[...document.querySelectorAll('.cmp-mx tbody tr:not(.cmp-mx__dim)')].map(tr=>[...tr.querySelectorAll('.cmp-mx__c')].map(td=>td.querySelector('.cmp-y')?1:0))")
            want=[[1 if LIB[k]['marks'].get(it) else 0 for k in ids] for it in ITEMS]
            if mx!=want: bad+=1
            sets+=1
        T('X8 compare page values equal libra.json', bad==0, f'{sets} random sets')
        bad=0
        for k in random.sample(keys,12):
            await pg.goto('http://localhost:4173/#/improve?lib='+k); await pg.wait_for_timeout(250)
            shown=await pg.evaluate("[...document.querySelectorAll('.imp-it')].map(x=>x.querySelector('a b').textContent)")
            miss=[i for i in ITEMS if not LIB[k]['marks'].get(i)]
            g=await pg.evaluate("(k)=>{const L=LIB[k];return Object.fromEntries([...document.querySelectorAll('.imp-it')].map(x=>[x.querySelector('a b').textContent,+x.querySelector('.imp-gain').textContent]))}",k)
            gp=await pg.evaluate("(k)=>{const L=LIB[k];const o={};[...D.core.flatMap(d=>d.items),...D.modules.Academic].forEach(i=>{if(!L.marks[i.id]){const m=Object.assign({},L.marks,{[i.id]:1});o[i.id]=LIBRAPlan.score(m,L.module).raw-LIBRAPlan.score(L.marks,L.module).raw;}});return o}",k)
            if sorted(shown)!=sorted(miss) or any(abs(g[x]-gp[x])>0.006 for x in miss): bad+=1; print('X9 detail',k,sorted(set(shown)^set(miss)),[(x,g.get(x),gp.get(x)) for x in miss if abs(g.get(x,0)-gp.get(x,0))>0.006][:4])
        T('X9 guidance lists exactly the missing checks with planner gains', bad==0, '12 libraries')
        await pg.goto('http://localhost:4173/#/improve'); await pg.wait_for_timeout(500)
        n=await pg.evaluate("document.querySelectorAll('.imp-it').length")
        T('X10 general guidance covers all 69 checks', n==69)
        await pg.evaluate("setLang('hi')"); await pg.wait_for_timeout(300)
        for r in ['#/compare?ids=in0585,in0001','#/improve?lib=in0606','#/downloads','#/']:
            await pg.goto('http://localhost:4173/'+r); await pg.wait_for_timeout(600)
        lat=await pg.evaluate("(()=>{const t=document.querySelector('#app').innerText;return t.length})()")
        await pg.evaluate("setLang('en')")
        T('X11 no JS errors (EN and HI)', not errs, str(errs[:3]))
        await b.close()
asyncio.run(web())
print(sum(r[1] for r in res),'/',len(res),'pass')
