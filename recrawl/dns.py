import json,socket,concurrent.futures as cf
from urllib.parse import urlparse
L=json.load(open('./recrawl/log4.json'))
ids=[i for i,v in L.items() if v['status']=='still_unreachable']
def chk(i):
    h=urlparse(L[i]['website'] if '://' in L[i]['website'] else 'http://'+L[i]['website']).netloc
    try: socket.getaddrinfo(h,80); return i,h,'resolves'
    except Exception as e: return i,h,'no DNS'
with cf.ThreadPoolExecutor(40) as ex: R=list(ex.map(chk,ids))
import collections;print(collections.Counter(r[2] for r in R))
json.dump(R,open('./recrawl/dns.json','w'))
