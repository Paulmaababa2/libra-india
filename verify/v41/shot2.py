from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':900})
    pg.goto('http://localhost:4173/#/downloads');pg.wait_for_timeout(1800)
    loc=pg.get_by_text('Record verification',exact=False).first
    print(loc.count(), loc.evaluate("e=>e.tagName+' '+e.closest('article,section,div.card').tagName"))
    loc.evaluate("e=>e.closest('article,.card,section').id='vercard'")
    pg.query_selector('#vercard').screenshot(path='shots/vercard_en.png')
    pg.goto('http://localhost:4173/#/method');pg.wait_for_timeout(1500);pg.query_selector('#foot').screenshot(path='shots/foot.png')
    b.close()
