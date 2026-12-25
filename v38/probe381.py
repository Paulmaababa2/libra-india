import json,re,sys,collections
sys.path.insert(0,'/srv/libra/india/v38'); from texts import *; from rules381 import *
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); EXT=json.load(open('/srv/libra/india/v38/ext/index.json'))
IL3=next(i for x in D['core'] for i in x['items'] if i['id']=='IL3')['rx']+IL3_ADD
cnt=collections.Counter(); ex=collections.defaultdict(list)
for l in D['libraries']:
    T=load(l,EXT)
    for iid,rx in [('IL3',IL3),('E1',E1['rx']),('I6',I6['rx'])]:
        if iid=='IL3' and l['marks'].get('IL3'): continue
        for u,t,_,_ in T:
            c=clean(t); m=re.search(rx,c,re.I)
            if m: cnt[iid]+=1; ex[iid].append((l['key'],l['short'][:28],c[max(0,m.start()-60):m.end()+50])); break
print(cnt)
for k,v in ex.items():
    print('==',k)
    for r in v[:40]: print(' ',r[0],r[1],'|',r[2].replace('\n',' '))
