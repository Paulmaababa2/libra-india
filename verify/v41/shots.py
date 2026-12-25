from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1280,'height':900})
    def shot(route,name,sel=None,lang='en'):
        pg.goto('http://localhost:4173/');pg.evaluate(f"localStorage.setItem('libra-lang','{lang}')");pg.goto('http://localhost:4173/'+route);pg.reload();pg.wait_for_timeout(1500)
        if sel:
            el=pg.query_selector(sel)
            if el: el.scroll_into_view_if_needed();pg.wait_for_timeout(300);el.screenshot(path=f'shots/{name}.png');return
        pg.screenshot(path=f'shots/{name}.png')
    shot('#/library/in0760','unscored_en')
    shot('#/library/in0760','unscored_hi',lang='hi')
    shot('#/method','versions_en','#versions')
    shot('#/method','versions_hi','#versions',lang='hi')
    pg.goto('http://localhost:4173/#/downloads');pg.wait_for_timeout(1200)
    h=pg.evaluate("(()=>{const e=[...document.querySelectorAll('h2,h3')].find(x=>/Record verification/.test(x.textContent));if(!e)return null;const c=e.closest('article,section,.card');c.id='vercard';return true})()")
    if h: pg.query_selector('#vercard').screenshot(path='shots/vercard_en.png')
    m=b.new_page(viewport={'width':375,'height':800},is_mobile=True)
    m.goto('http://localhost:4173/#/library/in0585');m.wait_for_timeout(1500);m.screenshot(path='shots/mobile_in0585.png')
    b.close()
