"""Second pass through the r.jina.ai reader (the same reader the portal uses for live measurement).
Used for institutions whose homepage refused direct requests or showed no library link in plain HTML.
Resumable; writes caps/<id>.txt and caps/_jlog.json. Usage: python3 jcrawl.py budget_seconds concurrency"""
import asyncio, json, os, re, sys, time, datetime
from urllib.parse import urlparse
import httpx
BUDGET = float(sys.argv[1]) if len(sys.argv) > 1 else 100; CONC = int(sys.argv[2]) if len(sys.argv) > 2 else 6
OUT = '/srv/libra/india/caps'
REG = {r['id']: r for r in json.load(open('/srv/libra/india/registry.json'))}
LOG = json.load(open(f'{OUT}/_log.json'))
JL = json.load(open(f'{OUT}/_jlog.json')) if os.path.exists(f'{OUT}/_jlog.json') else {}
LIBRX = re.compile(r'librar|granthalaya|पुस्तकालय|ग्रंथालय|knowledge\s*resource|learning\s*resource|\blrc\b', re.I)
BAD = re.compile(r'ndl\.iitkgp|ndl\.gov|inflibnet|shodhganga|nptel|swayam|epathshala|facebook|twitter|youtube|instagram|linkedin|\.pdf|\.jpe?g|\.png|digital\s*library\s*of\s*india|mailto:|vidwan|onos', re.I)

def root_of(u):
    h = urlparse(u).netloc.lower().replace('www.', '')
    return '.'.join(h.split('.')[-3:]) if h.endswith(('.ac.in', '.edu.in', '.gov.in', '.nic.in', '.res.in', '.org.in')) else '.'.join(h.split('.')[-2:])

def cands(md, base):
    root = root_of(base); out = []
    for t, u in re.findall(r'\[([^\]]{0,120})\]\((https?://[^)\s]+)\)', md):
        t = re.sub(r'!\[[^\]]*\]', '', t).strip()
        if not (LIBRX.search(t) or LIBRX.search(u)) or BAD.search(u) or BAD.search(t): continue
        h = urlparse(u).netloc.lower().replace('www.', ''); p = urlparse(u).path
        s = 0
        if re.fullmatch(r'(central\s+)?library|libraries|.*\blibrary\b.{0,25}|पुस्तकालय|ग्रंथालय', t, re.I): s += 3
        if re.search(r'^(library|lib|centrallibrary|clib|libweb)\.', h): s += 4
        if re.search(r'/(library|central-?library|lib)(/|\.php|\.html?|\.aspx)?$', p, re.I): s += 3
        s += 2 if h.endswith(root) else -2
        if re.search(r'opac|koha|catalog|e-?resources|remote|ezproxy|knimbus|digital|dspace|repository|e-?library', u + ' ' + t, re.I): s -= 2
        if re.search(r'rule|form|tender|notice|circular|committee|staff|recruit', u + ' ' + t, re.I): s -= 3
        out.append((s, u, t[:80]))
    seen, res = set(), []
    for x in sorted(out, key=lambda x: -x[0]):
        if x[1] not in seen: seen.add(x[1]); res.append(x)
    return res

async def jget(c, url):
    for k in range(2):
        try:
            r = await c.get('https://r.jina.ai/' + url, timeout=httpx.Timeout(50, connect=15), headers={'X-With-Links-Summary': 'true'})
            if r.status_code == 429: await asyncio.sleep(8); continue
            return r.status_code, r.text
        except Exception as e:
            err = type(e).__name__
    return None, 'error'

def usable(st, t):
    return st == 200 and len(t) > 600 and not re.search(r'Target URL returned error (4|5)\d\d|403 Forbidden|Access Denied|Just a moment|Attention Required', t[:3000])

async def one(c, R, prev):
    rec = dict(id=R['id'], name=R['name'], group=R['group'], website=R['website'], utc=datetime.datetime.utcnow().isoformat(timespec='seconds') + 'Z', reader='r.jina.ai', prev_status=prev['status'])
    st, md = await jget(c, prev.get('home_final') or R['website'])
    if not usable(st, md):
        rec.update(status='homepage_unreachable', error=f'reader {st}'); return rec
    if R.get('is_library'):
        lib, method, page = R['website'], 'the official website is the library (read through the reader)', md
    else:
        cs = cands(md, R['website']); rec['candidates'] = [dict(score=s, url=u, text=t) for s, u, t in cs[:6]]
        lib = page = None
        for s, u, t in cs[:2]:
            if s < 1: break
            st2, p = await jget(c, u)
            if usable(st2, p): lib, method, page = u, f'linked from homepage as "{t}" (read through the reader)', p; break
        if not page:
            rec.update(status='library_page_not_found'); return rec
    m = re.search(r'^Title:\s*(.*)$', page, re.M)
    rec.update(status='captured', library_url=lib, method=method, library_status=200, library_title=(m.group(1).strip() if m else '')[:200], chars=len(page))
    open(f'{OUT}/{R["id"]}.txt', 'w').write(page)
    return rec

async def main():
    t0 = time.time()
    todo = sorted([i for i, v in LOG.items() if v['status'] in ('homepage_unreachable', 'library_page_not_found') and i not in JL], key=lambda i: REG[i]['group'] == 'State universities')
    sem = asyncio.Semaphore(CONC)
    async with httpx.AsyncClient(follow_redirects=True) as c:
        async def run(i):
            async with sem:
                if time.time() - t0 > BUDGET - 55: return
                JL[i] = await one(c, REG[i], LOG[i])
        await asyncio.wait([asyncio.create_task(run(i)) for i in todo], timeout=BUDGET - 2)
    json.dump(JL, open(f'{OUT}/_jlog.json', 'w'), indent=1, ensure_ascii=False)
    import collections
    print('reader pass', len(JL), 'of', len(todo) + len([i for i in JL if i not in todo]), collections.Counter(v['status'] for v in JL.values()))

asyncio.run(main())
