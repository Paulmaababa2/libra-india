from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page()
    pg.goto('http://localhost:4173/#/measure');pg.wait_for_timeout(800)
    print(pg.evaluate("LIBRAMeasure.fetchText.toString().slice(0,80)"))
    t=time.time()
    print(pg.evaluate("Promise.race([LIBRAMeasure.fetchText('https://library.iitd.ac.in/').then(t=>'OK '+t.length).catch(e=>'ERR '+e.message), new Promise(r=>setTimeout(()=>r('outer 60s'),60000))])"), round(time.time()-t,1))
    b.close()
