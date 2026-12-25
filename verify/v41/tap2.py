from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':375,'height':780},is_mobile=True)
    for r in ['#/explore','#/downloads']:
        pg.goto('http://localhost:4173/'+r);pg.wait_for_timeout(900)
        print(r,pg.evaluate("[...document.querySelectorAll('input[type=checkbox],input[type=radio]')].slice(0,40).map(e=>{const l=e.closest('label')||document.querySelector('label[for=\"'+e.id+'\"]');const r=l?l.getBoundingClientRect():null;return l?Math.round(r.height):'NOLABEL'})"))
    b.close()
