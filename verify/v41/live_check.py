from playwright.sync_api import sync_playwright
import json,time
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page()
    errs=[];pg.on('console',lambda m:m.type=='error' and errs.append(m.text[:150]))
    for u in ['https://library.iitd.ac.in/','not a url <script>']:
        pg.goto('http://localhost:4173/#/measure');pg.wait_for_timeout(800);pg.fill('#m-urls',u);t=time.time();pg.click('#m-go')
        try:
            pg.wait_for_function("document.querySelector('#m-progress')?.textContent.match(/open record|could not|not a valid|invalid|No valid|\\u0905\\u092e\\u093e\\u0928\\u094d\\u092f/i)",timeout=65000)
            out[u]=[round(time.time()-t,1),pg.inner_text('#m-progress')[:200]]
        except Exception: out[u]=['timeout',pg.inner_text('#m-progress')[:200] if pg.query_selector('#m-progress') else '']
    out['console']=errs[:5];b.close()
print(json.dumps(out,ensure_ascii=True))
json.dump(out,open('live_check.json','w'),ensure_ascii=True)
