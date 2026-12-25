"""Regenerate the 'Weak areas across India' table and its follow-up sentence in the method note from current data."""
import json,re
D=json.load(open('/srv/libra/glpir-site/data/libra.json')); L=D['libraries']; N=len(L)
its=[(i['id'],i['label']) for d in D['core'] for i in d['items']]+[(i['id'],i['label']) for i in D['modules']['Academic']]
c={i:sum(l['marks'][i] for l in L) for i,_ in its}
low=sorted(its,key=lambda x:(c[x[0]],x[0]))[:8]
tab='| Check | Share of scored libraries to which the check applies |\n|---|---|\n'+''.join(f"| {lab} ({i}) | {100*c[i]/N:.1f}% |\n" for i,lab in low)
p='/srv/libra/india/LIBRA_India_method_and_coverage.md'; m=open(p,encoding='utf-8').read()
m=re.sub(r'\| Check \| Share of scored libraries to which the check applies \|\n\|---\|---\|\n(?:\|[^\n]*\n)+',tab,m,count=1)
m=re.sub(r'The 0% for an open-access policy was confirmed[^\n]*?\(of 423 academic libraries\)\.',
 f"Only {c['RV5']} libraries publish an open-access or repository deposit policy (RV5). In contrast, a plagiarism-checking service (R4) is visible for {c['R4']} and an institutional repository (R1) for {c['R1']} of the {N} academic libraries.",m,count=1)
open(p,'w',encoding='utf-8').write(m); print(tab, c['RV5'],c['R4'],c['R1'])
