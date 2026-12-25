import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium');pg=await b.new_page(viewport={'width':1280,'height':900})
    await pg.goto('http://localhost:4173/index.html');await pg.evaluate("localStorage.setItem('libra-lang','hi')")
    await pg.goto('http://localhost:4173/index.html#/library/in0489?tab=people');await pg.reload();await pg.wait_for_selector('#uc-root',timeout=20000)
    t=await pg.inner_text('#uc-root');print(sum('\u0900'<=c<='\u097f' for c in t),len(t))
    lat=[l for l in t.split('\n') if l.strip() and not any('\u0900'<=c<='\u097f' for c in l)];print(len(lat));print('\n'.join(lat[:15]))
    await pg.screenshot(path='/srv/libra/india/v44/test/people_hi.png',full_page=False)
    await b.close()
asyncio.run(main())
