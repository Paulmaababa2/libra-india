from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium'); pg=b.new_page(viewport={'width':1280,'height':1000})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:4173/?v=40#/library/in0585?tab=plan'); pg.wait_for_timeout(2500)
    pg.query_selector('.grid.g2').screenshot(path='/srv/libra/verify/v40/iitd_plan_en.png')
    pg.evaluate("setLang('hi')"); pg.wait_for_timeout(800)
    pg.query_selector('.grid.g2').screenshot(path='/srv/libra/verify/v40/iitd_plan_hi.png')
    pg.evaluate("setLang('en')")

    pg.goto('http://localhost:4173/?v=40#/global'); pg.wait_for_timeout(1500)
    pg.screenshot(path='/srv/libra/verify/v40/global.png')
    pg.goto('http://localhost:4173/?v=40#/checks'); pg.wait_for_timeout(1500)
    h=pg.locator("h2:has-text('What changed in release 4.0')"); h.scroll_into_view_if_needed(); pg.screenshot(path='/srv/libra/verify/v40/rel40.png')
    print('errors',errs)
    b.close()
