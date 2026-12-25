import asyncio,sys,json
from playwright.async_api import async_playwright
BASE='http://localhost:4173/'
routes=sys.argv[1].split(',');W=int(sys.argv[2]) if len(sys.argv)>2 else 1366;lang=sys.argv[3] if len(sys.argv)>3 else 'en';shot=len(sys.argv)>4
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':W,'height':900})
    errs=[];pg.on('pageerror',lambda e:errs.append(('pageerror',str(e))));pg.on('console',lambda m:m.type=='error' and errs.append(('console',m.text)))
    await pg.goto(BASE);await pg.evaluate(f"localStorage.setItem('libra-lang','{lang}')")
    res={}
    for r in routes:
      await pg.goto(BASE+'#/'+r);await pg.reload();await pg.wait_for_function("document.querySelector('#app h1')",timeout=15000)
      await pg.wait_for_timeout(300)
      info=await pg.evaluate("({h1:document.querySelector('#app h1').textContent.trim(),err:document.title,ow:document.documentElement.scrollWidth>window.innerWidth,charts:document.querySelectorAll('figure.chart').length})")
      res[r]=info
      if shot: await pg.screenshot(path=f"shots/{r.replace('/','_').replace('?','_').replace('=','-').replace('&','_')}_{W}_{lang}.png",full_page=True)
    print(json.dumps(res,ensure_ascii=True,indent=0));print('ERRORS',errs[:10])
    await b.close()
asyncio.run(main())
