import json,re,sys
sys.argv=['x']
exec(open('innov_extract.py').read().split("SUM = {")[0])   # lexicon + helpers only
out={}
for k in ['in0585','in0590','in0489','in0605','in0681','in0284','in0018','in0597','in0009','in0155','in0337','in0476']:
    pl=[p for p in pages.get(k,[]) if p['kind']=='library page'][:1]
    if not pl: continue
    p=pl[0]; t=clean(p['text']); res={}
    for sid,area,en,hi,rx,chk in S:
        for m in re.finditer(rx,t,re.I):
            sen=sentence(t,m.start(),m.end())
            if re.search(NEG,sen,re.I): continue
            if sid in EXCL and re.search(EXCL[sid],sen,re.I): continue
            if re.search(CITE,sen,re.I): continue
            if sid in ('ai','maker','media') and not re.search(LIBCTX,sen,re.I): continue
            if sid in ('repo','rfid','app','discovery','digitise') and re.search(TRAIN,sen,re.I): continue
            if sid not in NATIONAL and re.search(EXTDESC,sen,re.I): continue
            near=t[max(0,m.start()-170):m.end()+170]
            if not (re.search(LIBCTX,sen,re.I) or (is_prose(sen) and re.search(LIBURL,p['url'],re.I)) or re.search(LIBCTX,near,re.I) and re.search(LIBURL,p['url'],re.I)): continue
            st=stage_of(sen)
            if sid not in res or ORD[st]>ORD[res[sid]]: res[sid]=st
    out[k]={'url':p['url'],'raw':p['text'],'py':res}
json.dump(out,open('/tmp/parity.json','w'))
print(len(out))
