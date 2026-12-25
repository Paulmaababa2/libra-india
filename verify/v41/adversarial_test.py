"""Adversarial input, routing, refresh, mobile and keyboard checks for LIBRA India (release 4.0.1).
Writes /srv/libra/verify/v41/adversarial_test.json"""
import json, time
from playwright.sync_api import sync_playwright

BASE = 'http://localhost:4173/'
PAY = ['<img src=x onerror="window.__x=1">', '"><svg onload="window.__x=1">', "';window.__x=1;//", '%3Cscript%3Ewindow.__x=1%3C/script%3E']
ROUTES = ['#/', '#/explore', '#/ranking', '#/map', '#/dashboard', '#/compare', '#/check', '#/improve', '#/guide',
          '#/downloads', '#/method', '#/register', '#/desk', '#/survey', '#/reply', '#/practice', '#/global', '#/data']
BAD = ['#/library/' + PAY[0], '#/library/in9999', '#/item/' + PAY[1], '#/nonexistent', '#/explore?q=' + PAY[0], '#//', '#/library/']
R = {'xss_triggered': [], 'dialogs': [], 'console_errors': [], 'page_errors': [], 'route_results': {}, 'bad_routes': {},
     'inputs_tested': 0, 'overflow': {}, 'keyboard': {}, 'refresh': {}}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width': 1280, 'height': 900})
    pg = ctx.new_page()
    pg.on('dialog', lambda d: (R['dialogs'].append(d.message[:120]), d.dismiss()))
    pg.on('console', lambda m: m.type == 'error' and R['console_errors'].append(m.text[:200]))
    pg.on('pageerror', lambda e: R['page_errors'].append(str(e)[:200]))
    pg.goto(BASE); pg.wait_for_timeout(1500)
    for r in ROUTES:
        pg.evaluate('h=>{location.hash=h}', r); pg.wait_for_timeout(700)
        h1 = pg.evaluate("(document.querySelector('main h1, main h2')||{}).textContent||''").strip()[:60]
        n = 0
        fields = pg.query_selector_all('main input[type=text], main input[type=search], main input[type=url], main input[type=email], main input:not([type]), main textarea')
        for f in fields:
            try:
                if not f.is_visible() or not f.is_enabled():
                    continue
                for pay in PAY[:2]:
                    f.fill(pay); f.press('Enter'); pg.wait_for_timeout(250)
                    n += 1
                f.fill('')
            except Exception as e:
                pass
        # submit empty forms
        for btn in pg.query_selector_all('main form button[type=submit], main form button:not([type])')[:3]:
            try:
                if btn.is_visible():
                    btn.click(); pg.wait_for_timeout(300)
            except Exception:
                pass
        x = pg.evaluate('window.__x||0')
        if x:
            R['xss_triggered'].append(r); pg.evaluate('window.__x=0')
        R['inputs_tested'] += n
        R['route_results'][r] = {'heading': h1, 'inputs': n, 'xss': bool(x)}
    for r in BAD:
        pg.evaluate('h=>{location.hash=h}', r); pg.wait_for_timeout(700)
        txt = pg.evaluate("(document.querySelector('main')||document.body).innerText.slice(0,160)")
        R['bad_routes'][r] = {'text': txt.replace('\n', ' ')[:140], 'xss': bool(pg.evaluate('window.__x||0'))}
        if pg.evaluate('window.__x||0'): R['xss_triggered'].append(r)
    # direct URL + refresh
    for r in ['#/ranking', '#/library/in0585', '#/map', '#/downloads']:
        pg.goto(BASE + r); pg.wait_for_timeout(1200); pg.reload(); pg.wait_for_timeout(1200)
        R['refresh'][r] = pg.evaluate("(document.querySelector('main h1, main h2')||{}).textContent||''").strip()[:60]
    # keyboard: first tab stops
    pg.goto(BASE); pg.wait_for_timeout(1000)
    stops = []
    for i in range(6):
        pg.keyboard.press('Tab')
        stops.append(pg.evaluate("(()=>{const a=document.activeElement;return a.tagName+':'+(a.textContent||a.getAttribute('aria-label')||'').trim().slice(0,30)})()"))
    R['keyboard']['first_tab_stops'] = stops
    R['keyboard']['focus_visible_rule'] = pg.evaluate("[...document.styleSheets].some(s=>{try{return [...s.cssRules].some(r=>r.cssText.includes(':focus-visible'))}catch(e){return false}})")
    # mobile overflow
    for w in [360, 375, 768, 1280]:
        mp = ctx.new_page(); mp.set_viewport_size({'width': w, 'height': 800})
        res = {}
        for r in ['#/', '#/ranking', '#/explore', '#/library/in0585', '#/map', '#/dashboard', '#/downloads', '#/data', '#/desk']:
            mp.goto(BASE + r); mp.wait_for_timeout(900)
            res[r] = mp.evaluate('document.documentElement.scrollWidth - window.innerWidth')
        R['overflow'][w] = res; mp.close()
    b.close()
json.dump(R, open('/srv/libra/verify/v41/adversarial_test.json', 'w'), ensure_ascii=True, indent=1)
print(json.dumps({k: (v if k not in ('route_results', 'bad_routes') else len(v)) for k, v in R.items()}, ensure_ascii=True)[:3000])
