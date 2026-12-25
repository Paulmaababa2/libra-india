import asyncio,os
from playwright.async_api import async_playwright
JOBS=[('libra_mark.svg',512),('libra_mark_white.svg',512),('libra_mark_mono.svg',512),('libra_favicon.svg',180),('libra_logo_horizontal.svg',1600),('libra_logo_horizontal_white.svg',1600),('libra_logo_horizontal_mono.svg',1600),('libra_logo_compact.svg',600),('libra_logo_compact_mono.svg',600)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=await b.new_page()
        for f,w in JOBS:
            s=open(f).read();import re
            vw,vh=map(float,re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s).groups());h=round(w*vh/vw)
            s2=re.sub(r'width="[\d.]+" height="[\d.]+"',f'width="{w}" height="{h}"',s,1)
            await pg.set_viewport_size({'width':w,'height':h});await pg.set_content(f'<html><body style="margin:0;background:transparent">{s2}</body></html>')
            await pg.screenshot(path=f.replace('.svg','.png'),omit_background=True,clip={'x':0,'y':0,'width':w,'height':h})
        # preview sheet
        html='<html><body style="margin:0;font-family:sans-serif;background:#F6F7F8"><div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:24px">'
        for f in ['libra_logo_horizontal.svg','libra_logo_compact.svg','libra_logo_horizontal_mono.svg','libra_mark.svg']:
            html+=f'<div style="background:#fff;border:1px solid #d9dee2;padding:24px">{open(f).read()}</div>'
        html+=f'<div style="background:#142D40;padding:24px">{open("libra_logo_horizontal_white.svg").read()}</div><div style="background:#fff;border:1px solid #d9dee2;padding:24px;display:flex;gap:18px;align-items:center">'
        for s in (16,24,32,48): html+=open('libra_favicon.svg').read().replace('width="32" height="32"',f'width="{s}" height="{s}"',1)
        html+='</div></div></body></html>'
        await pg.set_viewport_size({'width':1100,'height':520});await pg.set_content(html);await pg.screenshot(path='preview4.png',full_page=True)
        await b.close()
asyncio.run(main())
