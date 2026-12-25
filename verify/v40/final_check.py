import json
from playwright.sync_api import sync_playwright
out={}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium');pg=b.new_page(viewport={'width':1280,'height':900})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    for lang in ['en','hi']:
        pg.goto('http://localhost:4173/');pg.evaluate(f"localStorage.setItem('libra-lang','{lang}')")
        for r in ['#/checks','#/global','#/library/in0585?tab=plan']:
            pg.goto('http://localhost:4173/'+r);pg.reload();pg.wait_for_timeout(1200)
            t=pg.inner_text('body')
            out[lang+r]={'69':('69' in t),'67checks':('67 checks' in t or '67 जाँच' in t),'69checks':('69 checks' in t or '69 जाँच' in t),'caution':('Caution: a match' in t or 'सावधानी' in t),'len':len(t)}
            if r=='#/global': pg.screenshot(path=f'global_final_{lang}.png',full_page=False)
        st=pg.goto('http://localhost:4173/#/checks');pg.reload();pg.wait_for_timeout(1000)
        t=pg.inner_text('body');i=t.find('M9');out[lang+'_m9']=t[i-10:i+30] if i>=0 else None
    out['errs']=errs;b.close()
print(json.dumps(out,ensure_ascii=True,indent=0))
