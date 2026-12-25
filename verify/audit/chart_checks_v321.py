"""Rendered-page checks: compares what the browser draws with libra.json and insights."""
import json, asyncio, random, re, statistics as st, sys
from playwright.async_api import async_playwright
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:4173/'
D=json.load(open(sys.argv[2] if len(sys.argv)>2 else '/srv/libra/glpir-site/data/libra.json'))
def r1(x): # portal rounding (half up)
    import decimal; return str(decimal.Decimal(str(x)).quantize(decimal.Decimal('0.1'),rounding=decimal.ROUND_HALF_UP))
async def main():
    out={};fails=[]
    async with async_playwright() as p:
        import os; _ex=os.environ.get('CHROMIUM'); b=await p.chromium.launch(**({'executable_path':_ex} if _ex else {}),args=['--no-sandbox']);pg=await b.new_page(viewport={'width':1280,'height':900})
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(BASE+'#/');await pg.wait_for_function("document.querySelector('#app h1')")
        random.seed(2026);libs=random.sample(D['libraries'],40)
        # include every group's first place
        for g in D['type_order']:
            P=[l for l in D['libraries'] if l['type']==g];libs.append(min(P,key=lambda l:l['rank']))
        n=0
        for L in libs:
            await pg.goto(BASE+'#/library/'+L['key']);await pg.wait_for_selector('.rankbox')
            ring=await pg.evaluate("document.querySelector('.prof svg text').textContent")
            rank=await pg.evaluate("document.querySelector('.rankbox b').textContent.replace(/\\s+/g,' ').trim()")
            bars=await pg.evaluate("[...document.querySelectorAll('#profile-panel ul.bars li')].map(li=>[li.querySelector('b').textContent.trim(),li.querySelector('i')?.style.width||''])")
            arcs=await pg.evaluate("document.querySelectorAll('.prof svg path').length")
            dims=[L['dims'][d['id']] for d in D['framework']['core']] if 'framework' in D and 'core' in D['framework'] else [L['dims'][d['id']] for d in D['core']]
            exp_bars=[('N/A' if v is None else str(int(float(r1(v)) if False else round(v+1e-9)) )) for v in dims]
            ok=True
            if abs(float(ring)-L['TSC'])>0.051: fails.append(['ring',L['key'],ring,L['TSC']]);ok=False
            if rank!=f"#{L['rank']} of {L['n']}": fails.append(['rank',L['key'],rank,L['rank'],L['n']]);ok=False
            for (t,w),v in zip(bars,dims):
                if v is None:
                    if t!='N/A': fails.append(['bar NA',L['key'],t]);ok=False
                else:
                    if abs(float(t)-v)>0.51 or (w and abs(float(w.rstrip('%'))-v)>0.01): fails.append(['bar',L['key'],t,w,v]);ok=False
            if len(bars)!=len(dims): fails.append(['nbars',L['key'],len(bars)]);ok=False
            n+=ok
        out['library_pages']=dict(checked=len(libs),passed=n)
        # dashboards
        dash=[]
        for g in D['type_order']:
            import urllib.parse
            await pg.goto(BASE+'#/dashboard?group='+urllib.parse.quote(g));await pg.wait_for_timeout(150)
            info=await pg.evaluate("({stats:[...document.querySelectorAll('.stats .stat b')].map(b=>b.textContent.trim()),order:window._dash.P.map(l=>[l.key,l.rank,l.TSC])})")
            P=[l for l in D['libraries'] if l['type']==g]
            sc=[l['TSC'] for l in P]
            ts=next(t for t in D['type_summary'] if t['type']==g)
            exp=[str(ts['listed']),str(len(P)),r1(st.mean(sc)),r1(st.median(sc)),r1(max(sc))]
            got=info['stats'][:5]
            okorder=all(info['order'][i][2]>=info['order'][i+1][2]-1e-9 for i in range(len(info['order'])-1))
            okrank=all(r==1+sum(1 for x in sc if x>t+1e-9) for _,r,t in info['order'])
            good=(okorder and okrank and all(abs(float(a)-float(b))<=0.051 for a,b in zip(got,exp)))
            if not good: fails.append(['dash',g,got,exp,okorder,okrank])
            dash.append(dict(group=g,stats=got,expected=exp,order_ok=okorder,ranks_ok=okrank))
        out['dashboards']=dash
        # explorer: result count and rank text
        await pg.goto(BASE+'#/explore?q=IIT');await pg.wait_for_timeout(200)
        out['explore_iit_rows']=await pg.evaluate("document.querySelectorAll('#app li .right b').length")
        await pg.goto(BASE+'#/register');await pg.wait_for_timeout(200)
        out['register_h1']=await pg.evaluate("document.querySelector('#app h1').textContent")
        out['howread_cards']=await pg.evaluate("document.querySelectorAll('.howread li').length")
        # findings
        await pg.goto(BASE+'#/findings');await pg.wait_for_timeout(300)
        txt=await pg.evaluate("document.querySelector('#app').innerText")
        I=D.get('insights') or {}
        cv=I['central_vs_state']
        need=[r1(cv['mean_central_funded']),r1(cv['mean_state']),r1(cv['diff']),r1(cv['ci95'][0]),r1(cv['ci95'][1])]
        out['findings_numbers_present']={k:(k in txt) for k in need}
        out['findings_gap_rows']=await pg.evaluate("[...document.querySelectorAll('#app article')][1]?.querySelectorAll('ul.bars li').length")
        out['least_visible_rows']=len(I['least_visible'])
        for k,v in out['findings_numbers_present'].items():
            if not v: fails.append(['finding num missing',k])
        # map
        await pg.goto(BASE+'#/map');await pg.wait_for_selector('#map-big circle')
        out['map_dots']=await pg.evaluate("document.querySelectorAll('#map-big circle').length")
        if out['map_dots']!=len(D['register']): fails.append(['map',out['map_dots']])
        # Hindi toggle
        await pg.goto(BASE+'#/explore');await pg.wait_for_timeout(150)
        await pg.click('[data-lang="hi"]');await pg.wait_for_timeout(250)
        out['hindi_h1']=await pg.evaluate("document.querySelector('#app h1').textContent")
        out['hindi_lang_attr']=await pg.evaluate("document.documentElement.lang")
        await pg.click('[data-lang="en"]')
        out['page_errors']=errs;out['fails']=fails
        await b.close()
    print(json.dumps(out,ensure_ascii=True,indent=1))
asyncio.run(main())
