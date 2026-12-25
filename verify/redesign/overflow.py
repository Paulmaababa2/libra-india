import asyncio,sys,json
from playwright.async_api import async_playwright
BASE='http://localhost:4173/'
R=["","explore","register","library/in0597","library/in0597?tab=indicators","library/in0597?tab=services","library/in0597?tab=benchmark","library/in0597?tab=feedback","library/in0597?tab=evidence","library/in0597?tab=plan","library/in0597?tab=sources","library/in0597?tab=report","library/in0001","dashboard","dashboard?group=State%20universities","map","insights","guide","item/A1","check","measure","ranking","downloads","checks","cite","about"]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    bad=[];errs=[]
    for W in [375,768,1920]:
     for lang in ['en','hi']:
      pg=await b.new_page(viewport={'width':W,'height':800});pg.on('pageerror',lambda e:errs.append(str(e)))
      await pg.goto(BASE);await pg.evaluate(f"localStorage.setItem('libra-lang','{lang}')")
      for r in R:
        await pg.goto(BASE+'#/'+r);await pg.reload();await pg.wait_for_function("document.querySelector('#app h1')",timeout=15000)
        o=await pg.evaluate("(()=>{const W=document.documentElement.clientWidth;const off=[...document.querySelectorAll('#app *')].filter(e=>{const r=e.getBoundingClientRect();if(r.width===0)return false;let p=e;while(p&&p!==document.body){const s=getComputedStyle(p);if(['auto','scroll','hidden'].includes(s.overflowX)&&p!==e)return false;p=p.parentElement;}return r.right>W+1;}).slice(0,3).map(e=>e.tagName+'.'+e.className+':'+(e.textContent||'').slice(0,40));return {sw:document.documentElement.scrollWidth,W,off};})()")
        if o['sw']>o['W'] or o['off']: bad.append((W,lang,r,o))
      await pg.close()
    print(json.dumps(bad,ensure_ascii=True)[:4000]);print('ERR',errs[:5])
    await b.close()
asyncio.run(main())
