"""LIBRA India v3.1 data corrections, applied after build_libra.py. Every change is logged in data_corrections."""
import json,statistics,collections
P='/srv/libra/glpir-site/data/libra.json';d=json.load(open(P))
log=[]
R={r['id']:r for r in d['register']};L={l['key']:l for l in d['libraries']}
# 1 map positions where the UGC PIN lies outside the listed state (checked by point-in-polygon)
fix={'in0258':(17.4931,78.3914,'OpenStreetMap (Photon): Jawaharlal Nehru Technological University, Hyderabad, Telangana'),
     'in0389':(26.3622,73.0565,'OpenStreetMap (Photon): National Law University Jodhpur, Rajasthan'),
     'in0390':(20.4871,85.7919,'OpenStreetMap (Photon): National Law University, Cuttack, Odisha')}
for k,(la,lo,src) in fix.items():
    old=R[k]['geo'];R[k]['geo']={'lat':la,'lon':lo,'geo_src':src};log.append([k,R[k]['name'],'Map position',f"{old['lat']},{old['lon']} ({old.get('geo_src')})",f'{la},{lo} ({src})','UGC PIN lies outside the listed state'])
wb=[r['geo'] for r in d['register'] if r['state']=='West Bengal' and r['id']!='in0359' and not r['geo'].get('state_only')]
la,lo=round(statistics.median(g['lat'] for g in wb),4),round(statistics.median(g['lon'] for g in wb),4)
old=R['in0359']['geo'];R['in0359']['geo']={'lat':la,'lon':lo,'geo_src':'State level only (median of West Bengal institutions); place not found','approx':True,'state_only':True}
log.append(['in0359',R['in0359']['name'],'Map position',f"{old['lat']},{old['lon']} ({old.get('geo_src')})",f'{la},{lo} (state level)','UGC PIN 508254 lies in Telangana; place search found no match'])
for k in list(fix)+['in0359']:
    if k in L: L[k]['geo']=R[k]['geo']
# 2 duplicate institution names: add the state for display
cnt=collections.Counter(r['name'].strip().lower() for r in d['register'])
for r in d['register']:
    if cnt[r['name'].strip().lower()]>1:
        r['name_display']=f"{r['name']} ({r['state']})"
        if r['id'] in L:
            L[r['id']]['short']=f"{L[r['id']]['short'] or r['name']} ({r['state']})"
        log.append([r['id'],r['name'],'Display name','',r['name_display'],'Name shared with another institution on the register'])
# 3 holdings: suppress implausible stated values (holdings are not scored)
for l in d['libraries']:
    h=l.get('holdings') or {}
    for k in list(h):
        v=h[k]['value']
        if (k in ('Books and volumes','Items and documents') and (v<100 or v>5_000_000)) or (k=='e-Books' and v>5_000_000):
            log.append([l['key'],l['name'],'Holdings suppressed',f'{k}: {v:,}','not shown','Implausible value parsed from page text; holdings are reported, never scored'])
            del h[k]
d['data_corrections']=log
d['insights']=json.load(open('/srv/libra/india/insights.json'))
d['framework']['version']='3.1'
d['framework']['descriptor']='Indian Government Library Service Ranking'
d['framework']['descriptor_hi']='भारतीय सरकारी पुस्तकालय सेवा श्रेणीकरण'
d['framework']['nature']='A service-quality measurement based on public evidence of library services'
json.dump(d,open(P,'w'),ensure_ascii=False,separators=(',',':'))
print(len(log),'corrections');print(collections.Counter(x[2] for x in log))

# v3.1 addendum: holdings count after suppression
import json as _j
_p='/srv/libra/glpir-site/data/libra.json'; _d=_j.load(open(_p))
_n=sum(1 for l in _d['libraries'] if l.get('holdings'))
_d['stats']=[[s[0],_n] if s[0].startswith('Library pages stating holdings') else s for s in _d['stats']]
_j.dump(_d,open(_p,'w'),ensure_ascii=False,separators=(',',':'))
print('holdings pages',_n)
