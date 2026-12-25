"""Find and capture the library homepage of each registered institution.
Step 1: fetch the institution's official homepage (from the registry source) and look for a library link.
Step 2: if no link is found, try common library addresses on the same domain.
Step 3: fetch the chosen library page and save it as text with inline links, for the WSEA rules.
Every capture records the URL, final URL, HTTP status, method of discovery and UTC time.
Resumable: institutions already captured are skipped. Usage: python3 crawl.py [time_budget_seconds]"""
import asyncio, json, os, re, sys, time, html, datetime
from urllib.parse import urljoin, urlparse
import httpx, warnings
warnings.filterwarnings('ignore')
BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 95
TO = float(os.environ.get('TO', 18)); CONC = int(os.environ.get('CONC', 48)); RETRY = os.environ.get('RETRY', '')
OUT = '/srv/libra/india/caps'; os.makedirs(OUT, exist_ok=True)
REG = json.load(open('/srv/libra/india/registry.json'))
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36 GLPIR-India-study',
      'Accept-Language': 'en-IN,en;q=0.9,hi;q=0.6'}
LIBRX = re.compile(r'librar|granthalaya|granthalay|पुस्तकालय|ग्रंथालय|knowledge\s*resource|learning\s*resource|\blrc\b|information\s*centre|documentation', re.I)
BAD = re.compile(r'ndl\.iitkgp|ndl\.gov|inflibnet|shodhganga|nptel|swayam|epathshala|facebook|twitter|youtube|instagram|linkedin|\.pdf$|\.jpe?g$|\.png$|digital\s*library\s*of\s*india|e-?pg|mailto:|javascript:|vidwan|onos|one-nation', re.I)
PATTERNS = ['https://{d}/library.php', 'https://www.{d}/library.php', 'https://www.{d}/library.html', 'https://www.{d}/en/library', 'https://www.{d}/facilities/library', 'https://www.{d}/library/', 'https://www.{d}/central-library.php', 'https://www.{d}/index.php/library', 'https://www.{d}/page/library', 'https://www.{d}/pages/library', 'https://library.{d}/', 'http://library.{d}/', 'https://lib.{d}/', 'https://{d}/library', 'https://www.{d}/library', 'https://{d}/central-library', 'https://www.{d}/central-library', 'https://centrallibrary.{d}/']

def to_text(page, base):
    page = re.sub(r'(?is)<(script|style|noscript|svg|template)[^>]*>.*?</\1>', ' ', page)
    page = re.sub(r'(?is)<!--.*?-->', ' ', page)
    def a(m):
        href = html.unescape(m.group(1)).strip(); t = re.sub(r'<[^>]+>', ' ', m.group(2)); t = re.sub(r'\s+', ' ', html.unescape(t)).strip()
        try: href = urljoin(base, href)
        except Exception: pass
        return f' [{t}]({href}) '
    page = re.sub(r'(?is)<a\b[^>]*?href\s*=\s*["\']([^"\']*)["\'][^>]*>(.*?)</a>', a, page)
    page = re.sub(r'(?is)<img\b[^>]*?alt\s*=\s*["\']([^"\']+)["\'][^>]*>', r' \1 ', page)
    page = re.sub(r'(?i)<(br|p|div|li|tr|h[1-6]|section|article|header|footer|nav|ul|ol|table)\b[^>]*>', '\n', page)
    page = re.sub(r'<[^>]+>', ' ', page)
    page = html.unescape(page)
    page = re.sub(r'[ \t\r\f\v]+', ' ', page); page = re.sub(r'\n\s*\n+', '\n', page)
    return page.strip()

def title_of(page):
    m = re.search(r'(?is)<title[^>]*>(.*?)</title>', page); return re.sub(r'\s+', ' ', html.unescape(m.group(1))).strip()[:200] if m else ''

def candidates(page, base):
    host = urlparse(base).netloc.lower().replace('www.', '')
    root = '.'.join(host.split('.')[-3:]) if host.endswith(('.ac.in', '.edu.in', '.gov.in', '.nic.in', '.res.in', '.org.in')) else '.'.join(host.split('.')[-2:])
    out = []
    for m in re.finditer(r'(?is)<a\b[^>]*?href\s*=\s*["\']([^"\'#][^"\']*)["\'][^>]*>(.*?)</a>', page):
        href, txt = html.unescape(m.group(1)).strip(), re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(2)))).strip()
        if not (LIBRX.search(txt) or LIBRX.search(href)) or BAD.search(href) or BAD.search(txt): continue
        try: u = urljoin(base, href)
        except Exception: continue
        h = urlparse(u).netloc.lower().replace('www.', '')
        if not u.startswith('http'): continue
        s = 0
        if re.fullmatch(r'(central\s+)?library|libraries|library\s*(home|website|portal)?|ग्रंथालय|पुस्तकालय|central library|.*\blibrary\b.{0,25}', txt, re.I): s += 3
        if re.search(r'^(library|lib|centrallibrary|clib|libweb)\.', h): s += 4
        if re.search(r'/(library|central-?library|lib)(/|\.php|\.html?|\.aspx)?$', urlparse(u).path, re.I): s += 3
        if root and h.endswith(root): s += 2
        else: s -= 2
        if re.search(r'opac|koha|catalog|webopac|e-?resources|remote|ezproxy|knimbus|digital|dspace|repository|e-?library', u + ' ' + txt, re.I): s -= 2
        if re.search(r'rule|form|tender|notice|circular|committee|staff|recruit', u + ' ' + txt, re.I): s -= 3
        out.append((s, u, txt[:80]))
    seen, res = set(), []
    for s, u, t in sorted(out, key=lambda x: -x[0]):
        if u in seen: continue
        seen.add(u); res.append((s, u, t))
    return res, root or host

async def get(c, url):
    try:
        r = await c.get(url, timeout=httpx.Timeout(TO, connect=12))
        ct = r.headers.get('content-type', '')
        body = r.text if ('html' in ct or 'text' in ct or not ct) else ''
        return r.status_code, str(r.url), body[:1_500_000]
    except Exception as e:
        return None, url, type(e).__name__

async def one(c, R):
    rec = dict(id=R['id'], name=R['name'], group=R['group'], website=R['website'], utc=datetime.datetime.utcnow().isoformat(timespec='seconds') + 'Z')
    if not R.get('website'):
        rec.update(status='no_website_in_source'); return rec
    st, fin, body = await get(c, R['website'])
    if RETRY and (not st or st >= 400):
        alt = R['website'].replace('https://', 'http://') if R['website'].startswith('https://') else R['website'].replace('http://', 'https://')
        for a in (alt, re.sub(r'//(?!www\.)', '//www.', alt, 1)):
            st2, fin2, body2 = await get(c, a)
            if st2 and st2 < 400: st, fin, body = st2, fin2, body2; rec['retry_url'] = a; break
    rec.update(home_status=st, home_final=fin, home_title=title_of(body) if st else '')
    if not st or st >= 400 or len(body) < 300:
        if not st or st >= 400:
            rec.update(status='homepage_unreachable', error=body if not st else f'HTTP {st}'); return rec
    lib_url, method, cands = None, None, []
    if R.get('is_library'):
        lib_url, method = fin, 'the official website is the library'
        page = body; lst = st
    else:
        cands, root = candidates(body, fin)
        rec['candidates'] = [dict(score=s, url=u, text=t) for s, u, t in cands[:6]]
        page = None
        for s, u, t in cands[:3]:
            if s < 1: break
            lst, lfin, lb = await get(c, u)
            if lst and lst < 400 and len(lb) > 400:
                lib_url, method, page = lfin, f'linked from homepage as "{t}"', lb; break
        if not page:
            for p in PATTERNS:
                u = p.format(d=root)
                lst, lfin, lb = await get(c, u)
                if lst and lst < 400 and len(lb) > 400 and LIBRX.search(title_of(lb) + ' ' + lb[:20000]) and urlparse(lfin).netloc.lower().replace('www.', '').endswith(root):
                    if re.search(r'librar', title_of(lb) + lfin, re.I):
                        lib_url, method, page = lfin, 'common library address on the institution domain', lb; break
    if not page:
        rec.update(status='library_page_not_found'); return rec
    txt = to_text(page, lib_url)
    rec.update(status='captured', library_url=lib_url, method=method, library_status=lst, library_title=title_of(page), chars=len(txt))
    open(f'{OUT}/{R["id"]}.txt', 'w').write(f'Title: {rec["library_title"]}\n\nURL Source: {lib_url}\n\nMarkdown Content:\n{txt}')
    return rec

async def main():
    t0 = time.time()
    done = {}
    if os.path.exists(f'{OUT}/_log.json'): done = json.load(open(f'{OUT}/_log.json'))
    JL = json.load(open(f'{OUT}/_jlog.json'))
    todo = [R for R in REG if done[R['id']]['status'] in RETRY.split(',') and not done[R['id']].get('retried3') and JL.get(R['id'],{}).get('status')!='captured']
    if os.environ.get('SHARD'): a,b=map(int,os.environ['SHARD'].split('/')); todo=[R for k,R in enumerate(todo) if k%b==a]
    print('todo',len(todo))
    sem = asyncio.Semaphore(CONC)
    async with httpx.AsyncClient(headers=UA, follow_redirects=True, verify=False, http2=False, limits=httpx.Limits(max_connections=96)) as c:
        async def run(R):
            async with sem:
                if time.time() - t0 > BUDGET - 40: return
                new = await one(c, R)
                if new['status']=='captured' or new['status']==done[R['id']]['status'] or done[R['id']]['status']=='no_website_in_source': done[R['id']] = new
                done[R['id']]['retried3'] = True
        tasks = [asyncio.create_task(run(R)) for R in todo]
        await asyncio.wait(tasks, timeout=BUDGET - 3)
    cur=json.load(open(f'{OUT}/_log.json')); [cur.__setitem__(k,v) for k,v in done.items() if v.get('retried3')]; done=cur
    json.dump(done, open(f'{OUT}/_log.json', 'w'), indent=1, ensure_ascii=False)
    import collections
    print('logged', len(done), 'of', len(REG), collections.Counter(v['status'] for v in done.values()))

asyncio.run(main())
