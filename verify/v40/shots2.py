from playwright.sync_api import sync_playwright
import json
D=json.load(open('/srv/libra/glpir-site/data/libra.json'))
low=next(l['key'] for l in D['libraries'] if l['type']=='State universities' and 40<l['TSC']<50)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium'); pg=b.new_page(viewport={'width':1280,'height':1400})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('http://localhost:4173/?v=41#/library/'+low+'?tab=plan'); pg.wait_for_timeout(2500)
    pg.screenshot(path='/srv/libra/verify/v40/other_plan_en.png')
    pg.goto('http://localhost:4173/?v=41#/library/in0585?tab=plan'); pg.wait_for_timeout(2000)
    pg.click('[data-recheck]'); pg.wait_for_timeout(60000)
    print(pg.inner_text('#recheck-out')[:1500].encode('ascii','ignore').decode())
    print('errors',errs, low)
    b.close()
