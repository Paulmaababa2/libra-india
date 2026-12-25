"""Set the public address of the portal and, optionally, the contact address for replies.

Usage, from the repository root:
    python3 tools/set_site_url.py https://<user>.github.io/<repository>
    python3 tools/set_site_url.py https://<user>.github.io/<repository> --contact library.rankings@example.org

The address is written into the canonical, og:url and og:image tags, sitemap.xml, robots.txt,
CITATION.cff and the documents. The contact address is shown on the right-of-reply page; until it is
set, that page asks libraries to keep the downloaded request file.
"""
import pathlib, re, sys

PLACEHOLDER = 'https://YOUR-USERNAME.github.io/libra-india'
args = sys.argv[1:]
contact = None
if '--contact' in args:
    i = args.index('--contact'); contact = args[i + 1] if i + 1 < len(args) else ''; del args[i:i + 2]
    if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', contact or ''):
        sys.exit('Give a valid e-mail address after --contact')
if len(args) != 1 or not args[0].startswith('https://'):
    sys.exit(__doc__)
new = args[0].rstrip('/')
root = pathlib.Path(__file__).resolve().parents[1]
n = 0
for p in root.rglob('*'):
    if p.is_file() and p.suffix in {'.html', '.txt', '.xml', '.md', '.cff', '.py', '.js'} and p.name != 'set_site_url.py':
        try:
            t = p.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            continue
        if PLACEHOLDER in t:
            p.write_text(t.replace(PLACEHOLDER, new), encoding='utf-8'); n += 1

def refresh_checksums(root):
    """Recompute SHA256SUMS.txt in site/data/downloads after any text in a download has changed."""
    import hashlib
    dl = root / 'site' / 'data' / 'downloads'; sf = dl / 'SHA256SUMS.txt'
    if not sf.exists(): return 0
    out, n = [], 0
    for line in sf.read_text(encoding='utf-8').splitlines():
        if not line.strip(): continue
        h, name = line.split(None, 1); name = name.strip().lstrip('*')
        f = dl / name
        if f.exists():
            nh = hashlib.sha256(f.read_bytes()).hexdigest()
            if nh != h: n += 1
            h = nh
        out.append(f'{h}  {name}')
    sf.write_text('\n'.join(out) + '\n', encoding='utf-8')
    return n

print(f'{n} files updated to {new}; {refresh_checksums(root)} download checksums refreshed')
if contact:
    rp = root / 'site' / 'assets' / 'reply.js'
    t = rp.read_text(encoding='utf-8')
    t2 = re.sub(r"const REPLY_TO = '[^']*';", f"const REPLY_TO = '{contact}';", t, count=1)
    rp.write_text(t2, encoding='utf-8')
    print('reply contact set to', contact if t2 != t else '(unchanged)')
