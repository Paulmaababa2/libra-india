import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=await b.new_page(viewport={'width':375,'height':800})
    await pg.goto('http://localhost:4173/');await pg.evaluate("localStorage.setItem('libra-lang','hi')")
    await pg.goto('http://localhost:4173/#/checks');await pg.reload();await pg.wait_for_selector('#app h1')
    print(await pg.evaluate("document.documentElement.scrollWidth"), await pg.evaluate("getComputedStyle(document.querySelector('.tblwrap')).overflowX"));print(await pg.evaluate("[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>376&&!e.closest('.tblwrap')).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right)+' '+(e.textContent||'').slice(0,50))"))
    await b.close()
asyncio.run(main())
