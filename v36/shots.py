from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium'); pg=b.new_page(viewport={'width':1280,'height':1600})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
    for name,u in [('eng_iitd','#/library/in0585?tab=engage'),('eng_none','#/library/in0100?tab=engage'),('rank_tech','#/rankings/technology'),('method','#/method')]:
        pg.goto('http://localhost:4173/'+u); pg.wait_for_timeout(1800); 
        if name=='method':
            el=pg.locator('text=Engagement, feedback and NIRF context').first; el.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
        pg.screenshot(path=f'/srv/libra/verify/v36_{name}.png',full_page=False)
    pg.goto('http://localhost:4173/#/library/in0585?tab=engage'); pg.wait_for_timeout(800)
    pg.evaluate("()=>{const b=[...document.querySelectorAll('button')].find(x=>/हिन्दी|हिंदी|Hindi/.test(x.textContent));if(b)b.click();}"); pg.wait_for_timeout(1200)
    pg.screenshot(path='/srv/libra/verify/v36_eng_hi.png')
    print('errors',errs[:5])
