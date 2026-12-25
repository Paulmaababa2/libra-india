import asyncio,json
from playwright.async_api import async_playwright
B='http://localhost:4173/index.html'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium')
    out={}
    for w in (1280,360):
      pg=await b.new_page(viewport={'width':w,'height':900},bypass_csp=True)
      errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
      await pg.goto(B+'#/library/in0585?tab=people');await pg.wait_for_selector('#uc-root',timeout=20000)
      n=await pg.locator('[data-uc-dec]').count()
      done=await pg.locator('.uc-ck.is-done').count()
      await pg.locator('[data-uc-dec]').first.click();await pg.wait_for_timeout(200)
      dec=await pg.locator('.uc-st--dec').count()
      st=await pg.evaluate("localStorage.getItem('libra-reply-v1')")
      ov=await pg.evaluate("document.documentElement.scrollWidth>innerWidth")
      await pg.screenshot(path=f'/srv/libra/india/v44/test/people_{w}.png',full_page=True)
      await pg.goto(B+'#/improve?lib=in0585');await pg.wait_for_selector('.imp-lib',timeout=20000)
      txt=await pg.inner_text('.imp-lib')
      s3='S3 ' in txt; nb=await pg.locator('[data-imp-dec]').count()
      await pg.locator('[data-imp-dec]').first.click();await pg.wait_for_timeout(300)
      d2=await pg.locator('.imp-lib .uc-st--dec').count()
      ov2=await pg.evaluate("document.documentElement.scrollWidth>innerWidth")
      await pg.goto(B+'#/improve');await pg.wait_for_timeout(1500)
      gen=await pg.locator('.uc-chain').count()
      await pg.goto(B+'#/library/in0585?tab=plan');await pg.wait_for_timeout(1500)
      pt=await pg.inner_text('main'); s3p=('Professional qualifications of staff' in pt)
      await pg.evaluate("localStorage.setItem('libra-lang','hi')");await pg.goto(B+'#/library/in0489?tab=people');await pg.wait_for_timeout(2500)
      hi=await pg.inner_text('#uc-root') if await pg.locator('#uc-root').count() else ''
      axe=open('/srv/libra/verify/eval/axe.min.js').read();await pg.add_script_tag(content=axe)
      v=await pg.evaluate("axe.run(document,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']}).then(r=>r.violations.map(x=>x.id+':'+x.nodes.length))")
      await pg.evaluate("localStorage.clear()")
      out[w]=dict(btn=n,done=done,dec=dec,store=st[:120] if st else None,overflow=ov,improveS3=s3,impbtn=nb,impdec=d2,ov2=ov2,general=gen,planS3=s3p,hi_len=len(hi),hi_has_dev=any('\u0900'<=c<='\u097f' for c in hi),axe=v,errs=errs[:5])
      await pg.close()
    print(json.dumps(out,indent=1))
    await b.close()
asyncio.run(main())
