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
            await pg.goto(BASE+'#/library/'+L['key']+'?tab=indicators');await pg.wait_for_selector('#profile-panel svg rect.hb',state='attached')
            info=await pg.evaluate("""(()=>{const rb=document.querySelector('.rankbox');return {score:rb.querySelector('.score b').textContent.trim(),place:rb.querySelector('.place b').textContent.trim(),of:rb.querySelector('.place .small').textContent.replace(/\\s+/g,' ').trim(),
              bars:[...document.querySelectorAll('#profile-panel svg rect.hb')].map(r=>[r.dataset.id,+r.dataset.v,+r.getAttribute('width')]),marks:[...document.querySelectorAll('#profile-panel svg line.hm')].map(l=>+l.getAttribute('x1'))}})()""")
            core=D['core'];dims=[L['dims'][d['id']] for d in core]
            P=[x for x in D['libraries'] if x['type']==L['type']]
            ok=True
            if abs(float(info['score'])-L['TSC'])>0.051: fails.append(['score',L['key'],info['score'],L['TSC']]);ok=False
            tie=L['rank_hi']>L['rank_lo']
            if info['place']!=('=' if tie else '#')+str(L['rank']) or not info['of'].startswith(f"of {L['n']}"): fails.append(['place',L['key'],info['place'],info['of'],L['rank'],L['n']]);ok=False
            bars={b[0]:b for b in info['bars']}
            pw=720-220-70
            for d,v in zip(core,dims):
                bb=bars.get(d['id'])
                if v is None:
                    if bb: fails.append(['bar should be N/A',L['key'],d['id']]);ok=False
                else:
                    if not bb or abs(bb[1]-v)>1e-6 or abs(bb[2]-pw*v/100)>0.02: fails.append(['bar',L['key'],d['id'],bb,v]);ok=False
            mb=bars.get('module')
            if not mb or abs(mb[1]-L['TMI'])>1e-6: fails.append(['module bar',L['key'],mb,L['TMI']]);ok=False
            # peer-mean markers: one per dimension with peer data plus module
            exp_m=[]
            for d in core:
                a=[x['dims'][d['id']] for x in P if x['dims'][d['id']] is not None]
                if a: exp_m.append(220+pw*st.mean(a)/100)
            exp_m.append(220+pw*st.mean([x['TMI'] for x in P])/100)
            if len(exp_m)!=len(info['marks']) or any(abs(a-b)>0.02 for a,b in zip(exp_m,info['marks'])): fails.append(['peer markers',L['key'],len(exp_m),len(info['marks'])]);ok=False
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
        # dimension place and sorting on the ranking table
        await pg.goto(BASE+'#/dashboard?group=Central%20universities');await pg.wait_for_selector('#rank-body tr')
        await pg.select_option('#rank-by','D4');await pg.wait_for_timeout(100)
        got=await pg.evaluate("[...document.querySelectorAll('#rank-body tr')].map(t=>[t.cells[0].textContent.replace('=','').trim(),t.cells[3].textContent.trim(),t.cells[1].querySelector('a').getAttribute('href').split('/').pop()])")
        P=[l for l in D['libraries'] if l['type']=='Central universities' and l['dims']['D4'] is not None]
        okd=len(got)==len(P) and all(int(pl)==1+sum(1 for x in P if x['dims']['D4']>next(l for l in P if l['key']==k)['dims']['D4']+1e-9) for pl,_,k in got)
        if not okd: fails.append(['dimension place D4',len(got),len(P)])
        await pg.select_option('#rank-by','');await pg.click('#rank-tbl th[data-k="name"] button');await pg.wait_for_timeout(80)
        names=await pg.evaluate("[...document.querySelectorAll('#rank-body tr td:nth-child(2)')].map(x=>x.textContent.trim().toLowerCase())")
        srt=await pg.evaluate("document.querySelector('#rank-tbl th[data-k=\"name\"]').getAttribute('aria-sort')")
        oks=names==sorted(names) and srt=='ascending'
        if not oks: fails.append(['sort by name',srt])
        out['dimension_place_ok']=okd;out['sort_ok']=oks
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
        fm=D['feedback_meta'];fc=fm['counts']
        out['feedback_text_ok']=all(s in txt for s in [f"{fc['channel']} of {fm['n']}",f"{fc['testimonials']} publish",f"{fc['suggestion']} offer"])
        if not out['feedback_text_ok']: fails.append(['feedback text'])
        out['feedback_chart_bars']=await pg.evaluate("document.querySelector('#user-feedback svg').querySelectorAll('rect').length-1")
        if out['feedback_chart_bars']!=3*len(D['type_order']): fails.append(['feedback bars',out['feedback_chart_bars']])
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
