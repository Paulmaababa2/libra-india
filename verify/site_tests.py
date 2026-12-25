"""Playwright test suite for LIBRA India. PART=a|b: route sweep halves; PART=c: integrity and interactions."""
import json, asyncio, os, urllib.parse
from playwright.async_api import async_playwright
BASE='http://localhost:4173/'
data=json.load(open('/srv/libra/glpir-site/data/libra.json'))
PART=os.environ.get('PART','a')
keys=[l['key'] for l in data['libraries']]+[r['id'] for r in data['register'] if r['status']!='Scored'][:40]
half=len(keys)//2
fixed=['#/','#/cite','#/about','#/methodology','#/library/in0597?tab=indicators','#/library/in0597?tab=services','#/library/in0597?tab=benchmark','#/library/in0597?tab=feedback','#/library/in0597?tab=evidence','#/library/in0597?tab=plan','#/library/in0597?tab=sources','#/library/in0597?tab=report','#/library/in0597?tab=holdings','#/dashboard?group=Library%20bodies','#/insights','#/downloads','#/findings','#/data','#/explore','#/explore?q=IIT','#/explore?state=Kerala','#/register','#/map','#/map?state=Assam','#/map?group=Central%20universities',
 *['#/dashboard?group='+urllib.parse.quote(g) for g in data['type_order']],'#/guide','#/check','#/measure','#/ranking','#/checks','#/criteria','#/find',
 *['#/item/'+i['id'] for d in data['core'] for i in d['items']],'#/item/AC1','#/item/nope','#/library/nope']
async def sweep(pg,routes):
    res=[];errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    for r in routes:
        n0=len(errs);await pg.goto(BASE+r);await pg.wait_for_timeout(60)
        h1=await pg.evaluate("document.querySelector('#app h1')?.textContent||''")
        res.append(dict(route=r,h1=h1[:60],errors=errs[n0:]))
    return res
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':1280,'height':900})
        await pg.goto(BASE+'#/');await pg.wait_for_function("window.D!==undefined||document.querySelector('#app h1')")
        if PART in 'ab':
            routes=(fixed if PART=='a' else [])+['#/library/'+k for k in (keys[:half] if PART=='a' else keys[half:])]
            res=await sweep(pg,routes)
            out=dict(part=PART,routes_tested=len(res),routes_with_errors=[r for r in res if r['errors']],empty_h1=[r['route'] for r in res if not r['h1'].strip()])
        else:
            out={}
            # 1 score integrity: recompute every published score from its marks
            out['recompute']=await pg.evaluate("""(()=>{let bad=[];D.libraries.forEach(l=>{const r=scoreMarks(l.marks,l.module);if(Math.abs(r.TSC-l.TSC)>0.11)bad.push([l.key,l.TSC,+r.TSC.toFixed(2)]);});return {n:D.libraries.length,mismatch:bad.slice(0,10),n_bad:bad.length};})()""")
            # 2 ranks: within group, competition ranks consistent with scores
            out['ranks']=await pg.evaluate("""(()=>{let bad=0;D.type_order.forEach(g=>{const P=D.libraries.filter(l=>l.type===g);P.forEach(l=>{const exp=1+P.filter(x=>x.TSC>l.TSC+1e-9).length;if(exp!==l.rank)bad++;});});return {bad};})()""")
            # 3 register completeness against UGC counts
            out['register']=await pg.evaluate("""(()=>{const c={};D.register.forEach(r=>c[r.type]=(c[r.type]||0)+1);return {total:D.register.length,central:c['Central universities'],state:c['State universities'],no_geo:D.register.filter(r=>!r.geo||!Number.isFinite(r.geo.lat)).length,unscored_with_zero:D.register.filter(r=>r.status!=='Scored'&&LIB[r.id]).length};})()""")
            out['weights_sum']=await pg.evaluate("D.core.reduce((a,d)=>a+d.weight,0)")
            # 4 map: dots drawn equal register
            await pg.goto(BASE+'#/map');await pg.wait_for_selector('#map-big circle')
            out['map_dots']=await pg.evaluate("document.querySelectorAll('#map-big circle').length")
            await pg.click('.statelist [data-st="Kerala"]');await pg.wait_for_timeout(200)
            out['map_state_list']=await pg.evaluate("document.querySelectorAll('.res li').length")
            await pg.click('#map-big [data-mode=band]');await pg.wait_for_timeout(100)
            out['map_band_toggle']=await pg.evaluate("document.querySelector('#map-big [data-mode=band]').getAttribute('aria-pressed')")
            # 5 search
            await pg.goto(BASE+'#/');await pg.fill('#search-main-q','Tezpur');await pg.press('#search-main-q','Enter');await pg.wait_for_timeout(250)
            out['search_tezpur']=await pg.evaluate("[...document.querySelectorAll('.res h3')].map(x=>x.textContent).slice(0,3)")
            # 6 dashboard re-weighting
            await pg.goto(BASE+'#/dashboard?group=Management%20institutes');await pg.wait_for_selector('#rank-body tr')
            before=await pg.evaluate("[...document.querySelectorAll('#rank-body tr td:nth-child(2)')].map(x=>x.textContent)")
            await pg.evaluate("""(()=>{const s=document.querySelector('[data-w=D5]');s.value=30;s.dispatchEvent(new Event('input'));const t=document.querySelector('[data-w=D1]');t.value=0;t.dispatchEvent(new Event('input'));})()""")
            after=await pg.evaluate("[...document.querySelectorAll('#rank-body tr td:nth-child(2)')].map(x=>x.textContent)")
            out['reweight_changes_order']=before!=after;out['reweight_sum_text']=await pg.inner_text('#w-sum')
            await pg.click('#w-reset');out['reset_restores']=before==await pg.evaluate("[...document.querySelectorAll('#rank-body tr td:nth-child(2)')].map(x=>x.textContent)")
            # 7 checklist
            await pg.goto(BASE+'#/check');await pg.wait_for_selector('[data-ck]');await pg.evaluate("localStorage.removeItem('libra-check-v1')");await pg.reload();await pg.wait_for_selector('[data-ck]')
            for i in ['A1','A6','R1','R4','IL1']: await pg.check('#ck-'+i)
            out['check_score']=await pg.evaluate("(document.querySelector('#meter').textContent.match(/\d+\.\d/)||[''])[0]")
            exp=await pg.evaluate("scoreMarks({A1:1,A6:1,R1:1,R4:1,IL1:1},'Academic').TSC.toFixed(1)");out['check_expected']=exp
            await pg.goto(BASE+'#/check?from=in0597');await pg.wait_for_timeout(200);out['check_prefill_matches_profile']=await pg.evaluate("(document.querySelector('#meter').textContent.match(/\d+\.\d/)||[''])[0]")
            # 8 language
            await pg.click('[data-lang=hi]');await pg.wait_for_timeout(200)
            out['hi']=dict(lang=await pg.evaluate("document.documentElement.lang"),nav=await pg.inner_text('#nav'))
            await pg.click('[data-lang=en]');await pg.wait_for_timeout(100)
            out['lang_buttons']=await pg.evaluate("[...document.querySelectorAll('[data-lang]')].map(b=>b.textContent)")
            # 9 live measurement (needs a public reader service)
            await pg.goto(BASE+'#/measure');await pg.fill('#m-urls','https://www.iitrpr.ac.in/library/');await pg.click('#m-go')
            try:
                await pg.wait_for_function("document.querySelector('#m-progress')?.textContent.match(/open record|could not/)",timeout=45000)
                out['live']=await pg.inner_text('#m-progress')
            except Exception as e: out['live']='timeout'
        print(json.dumps(out,ensure_ascii=True)[:2500]);json.dump(out,open(f'/srv/libra/verify/site_tests_{PART}.json','w'),indent=1)
        await b.close()
asyncio.run(main())
