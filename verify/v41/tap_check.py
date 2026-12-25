from playwright.sync_api import sync_playwright
import json
JS="""[...document.querySelectorAll('a,button,input,select,textarea,[role=button],[tabindex]')].filter(e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!=='hidden'&&(r.width<24||r.height<24)&&!(e.tagName==='A'&&getComputedStyle(e.parentElement).display!=='flex'&&e.closest('p,li,td'))}).map(e=>{const r=e.getBoundingClientRect();return [e.tagName,(e.className||'').toString().slice(0,30),(e.textContent||e.getAttribute('aria-label')||'').trim().slice(0,25),Math.round(r.width),Math.round(r.height)]})"""
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':375,'height':780},is_mobile=True)
    for r in ['#/','#/global','#/library/in0585?tab=plan','#/ranking','#/explore','#/downloads','#/method']:
        pg.goto('http://localhost:4173/'+r);pg.wait_for_timeout(900);out[r]=pg.evaluate(JS)
    b.close()
json.dump(out,open('tap_check.json','w'),ensure_ascii=True,indent=0)
for k,v in out.items(): print(k,len(v),v[:6])
