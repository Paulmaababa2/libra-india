"""Site evaluation: axe-core WCAG 2.1 AA scan, weight/timing, mobile overflow, link check."""
import json, asyncio, collections
from playwright.async_api import async_playwright
BASE='http://localhost:4173/'
AXE=open('/srv/libra/verify/eval/axe.min.js').read()
routes=['#/','#/global','#/library/in0585?tab=plan','#/practice','#/desk','#/desk?tab=track','#/desk?tab=resp','#/desk?tab=plan','#/compare','#/compare?ids=in0585,in0603,in0726,in0723,in0000,in0284','#/compare?ids=in0585,in0001&show=diff','#/improve','#/improve?lib=in0606','#/cite','#/about','#/library/in0597?tab=indicators','#/library/in0597?tab=benchmark','#/library/in0597?tab=feedback','#/library/in0597?tab=report','#/library/in0597?tab=services','#/insights','#/downloads','#/explore?q=IIT','#/library/in0597','#/library/in0585?tab=pages','#/library/in0585?tab=engage','#/library/in0001?tab=planner&add=A7','#/library/in0054?tab=planner','#/library/in0284?tab=engage','#/library/in0100?tab=engage','#/method','#/library/in0585?tab=plan','#/reply','#/rankings','#/parameters','#/library/in0585?tab=params','#/library/in0009?tab=params','#/rankings/technology','#/rankings/state?rb=101-150','#/rankings/medical?band=Developing','#/reply?lib=in0585','#/reply?lib=in0009','#/library/in0001','#/map','#/map?state=Kerala','#/dashboard','#/dashboard?group=State%20universities','#/register','#/item/A1','#/guide','#/check','#/ranking','#/checks','#/measure','#/survey','#/survey?tab=data','#/survey?tab=results','#/survey?tab=libqual','#/survey?tab=method']
out={'axe':{},'perf':{},'mobile':{}}
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    pg=await b.new_page(viewport={'width':1280,'height':900},bypass_csp=True)
    reqs=[]; pg.on('response',lambda r: reqs.append(r))
    await pg.goto(BASE,wait_until='networkidle')
    sizes=[]
    for r in reqs:
      try: body=await r.body(); sizes.append((r.url.split('?')[0][-70:],len(body),r.status))
      except Exception: pass
    t=await pg.evaluate("JSON.stringify(performance.getEntriesByType('navigation')[0])"); t=json.loads(t)
    fcp=await pg.evaluate("(performance.getEntriesByName('first-contentful-paint')[0]||{}).startTime")
    out['perf']={'requests':len(sizes),'total_kb':round(sum(s[1] for s in sizes)/1024,1),'largest':sorted(sizes,key=lambda s:-s[1])[:8],'domContentLoaded_ms':round(t['domContentLoadedEventEnd']),'load_ms':round(t['loadEventEnd']),'fcp_ms':fcp,'bad_status':[s for s in sizes if s[2]>=400]}
    for r in routes:
      await pg.goto(BASE+r); await pg.wait_for_timeout(400)
      await pg.add_script_tag(content=AXE)
      res=await pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}).then(r=>r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,help:v.help,eg:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' | '+(n.any[0]&&n.any[0].message||''))})))")
      out['axe'][r]=res
    m=await b.new_page(viewport={'width':375,'height':780},is_mobile=True,bypass_csp=True)
    for r in routes:
      await m.goto(BASE+r); await m.wait_for_timeout(300)
      ov=await m.evaluate("""()=>{const W=document.documentElement.clientWidth;const bad=[...document.querySelectorAll('body *')].filter(e=>{const b=e.getBoundingClientRect();return b.right>W+2&&b.width>0&&getComputedStyle(e).position!=='fixed'}).slice(0,5).map(e=>e.tagName+'.'+e.className);return {scrollW:document.documentElement.scrollWidth,W,bad,small_tap:[...document.querySelectorAll('a,button,input,select')].filter(e=>{const b=e.getBoundingClientRect();return b.width>0&&(b.height<24)}).length}}""")
      out['mobile'][r]=ov
    await m.goto(BASE); await m.screenshot(path='/srv/libra/verify/eval/mobile_home.png')
    await b.close()
asyncio.run(main())
json.dump(out,open('/srv/libra/verify/eval/site_eval.json','w'),indent=1)
agg=collections.defaultdict(lambda:[0,set(),'',''])
for r,vs in out['axe'].items():
  for v in vs: a=agg[v['id']]; a[0]+=v['n']; a[1].add(r); a[2]=v['impact']; a[3]=v['eg'][0]
for k,v in sorted(agg.items(),key=lambda x:-x[1][0]): print(k,v[2],v[0],len(v[1]),'|',v[3][:180])
print(json.dumps(out['perf'],indent=0)[:1500])
for r,v in out['mobile'].items(): print(r,v)
