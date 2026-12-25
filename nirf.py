import re,json,html
def parse_md(f):
    out=[]
    for line in open(f):
        m=re.match(r'\|\s*(IR-[\w-]+)\s*\|\s*(.*?)<br>.*?\|\s*([^|]*)\|\s*([^|]*)\|\s*([\d.]+)\s*\|\s*(\d+)\s*\|',line)
        if m: out.append(dict(id=m.group(1),name=m.group(2).strip(),score=float(m.group(5)),rank=int(m.group(6))))
    return out
def parse_html(f):
    t=open(f,errors='ignore').read(); out=[]
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',t,re.S):
        td=re.findall(r'<td[^>]*>(.*?)</td>',tr,re.S)
        if len(td)>=6 and td[0].strip().startswith('IR-'):
            nm=html.unescape(re.sub(r'<[^>]+>',' ',td[1].split('<div')[0])).strip(); nm=re.sub(r'\s*More Details.*','',nm).strip()
            try: out.append(dict(id=td[0].strip(),name=nm,score=float(re.sub('<[^>]+>','',td[-2]).strip()),rank=int(re.sub('<[^>]+>','',td[-1]).strip())))
            except: pass
    return out
lists={'Overall':parse_md('/srv/libra/verify/nirf2025_overall.md'),'Engineering':parse_md('/srv/libra/verify/nirf2025_engineering.md'),'Management':parse_md('/srv/libra/verify/nirf2025_management.md'),
       'University':parse_html('nirf2025_University.html'),'Medical':parse_html('nirf2025_Medical.html')}
for k,v in lists.items(): print(k,len(v),v[:1])
json.dump(lists,open('nirf2025_lists.json','w'),indent=1)
