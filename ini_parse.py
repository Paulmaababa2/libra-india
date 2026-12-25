import json,re,html,urllib.parse,urllib.request,time
t=json.load(open('wp_ini.json'))['parse']['text']
rows=[]
for m in re.finditer(r'<table class="wikitable.*?</table>',t,re.S):
    before=t[:m.start()]; hs=re.findall(r'<h[23][^>]*>(.*?)</h[23]>',before,re.S)
    sec=html.unescape(re.sub('<[^>]+>','',hs[-1])).strip() if hs else ''
    tb=m.group(0); hdr=[re.sub('<[^>]+>','',h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>',tb.split('</tr>')[0],re.S)]
    for tr in tb.split('<tr')[2:]:
        cells=re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>',tr,re.S)
        if not cells: continue
        a=re.search(r'<a href="/wiki/([^"#]+)"[^>]*>(.*?)</a>',cells[0])
        txt=[html.unescape(re.sub('<[^>]+>','',c)).strip() for c in cells]
        rec=dict(zip(hdr,txt)); rec['section']=sec; rec['wp']=urllib.parse.unquote(a.group(1)) if a else None
        rows.append(rec)
print(len(rows)); import collections; print(collections.Counter(r['section'] for r in rows)); print(collections.Counter(r.get('Type') for r in rows))
# wikidata official websites
titles=[r['wp'] for r in rows if r['wp']]
site={}
for i in range(0,len(titles),45):
    q='|'.join(titles[i:i+45])
    u='https://www.wikidata.org/w/api.php?action=wbgetentities&sites=enwiki&props=claims|sitelinks&sitefilter=enwiki&format=json&titles='+urllib.parse.quote(q)
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'GLPIR-research/1.0'}),timeout=60))
    for qid,e in d.get('entities',{}).items():
        tl=e.get('sitelinks',{}).get('enwiki',{}).get('title','').replace(' ','_')
        w=[c['mainsnak'].get('datavalue',{}).get('value') for c in e.get('claims',{}).get('P856',[])]
        site[tl]=(qid,[x for x in w if x])
    time.sleep(1)
for r in rows:
    k=(r['wp'] or '').replace(' ','_'); q,w=site.get(k,(None,[]))
    r['wikidata']=q; r['website']=w[0] if w else None
json.dump(rows,open('ini_rows.json','w'),indent=1,ensure_ascii=False)
print('with site',sum(1 for r in rows if r['website']))
for r in rows[:3]+[r for r in rows if not r['website']][:15]: print(r['section'],'|',r.get('Institute'),'|',r.get('Type'),'|',r['website'])
