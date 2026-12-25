import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=await b.new_page(viewport={'width':1200,'height':630})
    await pg.goto('file:///srv/libra/india/v43/og/og.html');await pg.wait_for_timeout(800)
    await pg.screenshot(path='/srv/libra/glpir-site/assets/img/libra_og.png')
    pg2=await b.new_page(viewport={'width':64,'height':64})
    await pg2.set_content('<body style="margin:0;background:transparent"><img src="file:///srv/libra/glpir-site/assets/img/libra_favicon.svg" width=64 height=64></body>');await pg2.wait_for_timeout(300)
    await pg2.screenshot(path='/srv/libra/glpir-site/assets/img/libra_favicon.png',omit_background=True)
    await b.close()
asyncio.run(main())
