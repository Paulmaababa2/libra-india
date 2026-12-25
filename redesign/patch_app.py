import re,sys
APP='../site/assets/app.js'
src=open(APP).read().split('\n')
start=re.compile(r'^(?:async\s+)?function\s+([A-Za-z_$][\w$]*)\s*\(|^(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=|^/\*')
blocks=[]  # [name, lines]
for ln in src:
    m=start.match(ln)
    if m or not blocks:
        name=(m.group(1) or m.group(2)) if m and (m.group(1) or m.group(2)) else None
        blocks.append([name,[ln]])
    else: blocks[-1][1].append(ln)
def parse(text):
    out=[];
    for ln in text.split('\n'):
        m=start.match(ln)
        if m or not out:
            out.append([(m.group(1) or m.group(2)) if m and (m.group(1) or m.group(2)) else None,[ln]])
        else: out[-1][1].append(ln)
    return out
new=[]
for f in ['parts1.js','parts2.js','parts3.js','parts4.js']: new+=parse(open(f).read())
names={b[0] for b in blocks if b[0]}
# rename existing viewInsights -> viewInsightsBase
for b in blocks:
    if b[0]=='viewInsights':
        b[1][0]=b[1][0].replace('function viewInsights(','function viewInsightsBase(',1); b[0]='viewInsightsBase'
names={b[0] for b in blocks if b[0]}
repl={b[0]:b for b in new if b[0]}
dup=[b[0] for b in new if b[0]]; assert len(dup)==len(set(dup)),[x for x in dup if dup.count(x)>1]
out=[];inserted=False;replaced=[]
fresh=[b for b in new if b[0] and b[0] not in names]
for b in blocks:
    if b[0]=='ring' and not inserted:
        for f in fresh: out+=f[1]
        inserted=True
    if b[0] in repl:
        out+=repl[b[0]][1]; replaced.append(b[0])
    else: out+=b[1]
open(APP,'w').write('\n'.join(out))
print('replaced',replaced);print('added',[f[0] for f in fresh])
