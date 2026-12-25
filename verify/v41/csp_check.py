from playwright.sync_api import sync_playwright
import json
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page()
    errs=[];pg.on('console',lambda m:m.type in('error','warning') and errs.append(m.text[:160]))
    pg.goto('http://localhost:4173/#/compare');pg.wait_for_timeout(2500)
    out['fonts']=pg.evaluate("[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).filter((v,i,a)=>a.indexOf(v)===i)")
    f=pg.query_selector('#cmp-q')
    if f: f.fill('Delhi');f.press('Enter');pg.wait_for_timeout(600)
    out['url_after_enter']=pg.url
    out['jina']=pg.evaluate("fetch('https://r.jina.ai/https://example.com').then(r=>r.status).catch(e=>'ERR '+e.message)")
    out['blocked_test']=pg.evaluate("fetch('https://example.com').then(r=>r.status).catch(e=>'blocked')")
    out['console']=errs[:6];b.close()
print(json.dumps(out,ensure_ascii=True))
