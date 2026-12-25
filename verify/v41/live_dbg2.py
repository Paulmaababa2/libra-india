from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page()
    pe=[];pg.on('pageerror',lambda e:pe.append(str(e)[:200]));pg.on('console',lambda m:pe.append(m.type+': '+m.text[:150]))
    pg.goto('http://localhost:4173/#/measure');pg.wait_for_timeout(800)
    pg.fill('#m-urls','https://library.iitd.ac.in/');pg.click('#m-go')
    for i in range(6):
        pg.wait_for_timeout(4000);print(i, pg.evaluate("location.hash"), (pg.inner_text('#m-progress') if pg.query_selector('#m-progress') else 'NO PROGRESS')[:150].encode('ascii','replace'))
    print(pe[:5]);b.close()
