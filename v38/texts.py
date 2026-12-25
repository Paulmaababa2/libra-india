"""Load every page already read for each library, exactly as the release 3.5 scorer does (v35_update.py)."""
import json,re,collections
from urllib.parse import urlparse
IDX=json.load(open('/srv/libra/india/subcrawl/index.json')); PG='/srv/libra/india/subcrawl/pages'
IDX2=json.load(open('/srv/libra/india/subcrawl2/index.json')); PG2='/srv/libra/india/subcrawl2/pages'
_ns={}; _src=open('/srv/libra/india/subcrawl/subcrawl.py').read()
exec('import re\nfrom urllib.parse import urlparse\n'+_src[_src.index('def host'):_src.index('def pick')], _ns); scope_ok=_ns['scope_ok']; host=_ns['host']
def norm(t): return re.sub(r'\s+',' ',t)
def clean(t):
    t=re.sub(r'!\[[^\]]*\]\([^)]*\)',' ',t); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
    t=re.sub(r'https?://\S+',' ',t); t=re.sub(r'[*#|\\_`>]+',' ',t); t=re.sub(r'[\[\]()]+',' ',t)
    return re.sub(r'\s+',' ',t).strip()
def strict_ok(T):
    t=re.sub(r'\]\([^)]*\)',']',T); t=re.sub(r'https?://\S+',' ',t).lower()
    return len(re.findall(r'librar|पुस्तकालय|ग्रंथालय',t))>=5 and not re.search(r'page not found|\b404\b|not found|error page',t[:250])
def load(l,ext=None):
    k=l['key']; texts=[]
    try: T=norm(open(f'/srv/libra/india/caps/{k}.txt',encoding='utf-8').read()); texts.append((l['url'],T,T.lower(),'main'))
    except FileNotFoundError: pass
    for r in IDX.get(k,[]):
        if r['used'] and (r['final'].rstrip('/')==r['url'].rstrip('/') or scope_ok(r['final'],l,r['anchor'])):
            try: T=norm(open(f"{PG}/{k}_{r['n']:02d}.txt",encoding='utf-8').read()); texts.append((r['final'],T,T.lower(),'v34'))
            except FileNotFoundError: pass
    seen={u.rstrip('/').lower() for u,*_ in texts}
    for r in IDX2.get(k,[]):
        if not r['used']: continue
        u=r['final']
        if u.rstrip('/').lower() in seen: continue
        try: T=open(f"{PG2}/{k}_{r['n']:02d}.txt",encoding='utf-8').read()
        except FileNotFoundError: continue
        if r['kind']=='library_home' and not strict_ok(T): continue
        T=norm(T); seen.add(u.rstrip('/').lower()); texts.append((u,T,T.lower(),r['kind']))
    for r in (ext or {}).get(k,[]):
        if not r.get('used'): continue
        u=r['final']
        if u.rstrip('/').lower() in seen: continue
        try: T=norm(open(f"/srv/libra/india/v38/ext/pages/{k}_{r['n']:02d}.txt",encoding='utf-8').read())
        except FileNotFoundError: continue
        seen.add(u.rstrip('/').lower()); texts.append((u,T,T.lower(),'v381'))
    return texts
