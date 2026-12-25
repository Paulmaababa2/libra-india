import re,glob
css='assets/style.css'; s=open(css,encoding='utf-8').read()
s=s.replace('--navy:#1f3a68;--navy2:#2d4f86;--navy3:#142645;','--navy:#1a4480;--navy2:#2672de;--navy3:#162e51;')
s=s.replace('--line:#e4e8ef;--line2:#d3d9e3;','--line:#dfe7f1;--line2:#c8d5e6;')
s=s.replace('--paper:#f7f9fc;--amber:#d08a2e;--amber2:#8f5a10;','--paper:#f1f6fc;--amber:#2672de;--amber2:#0050d8;--sky:#e8f1fb;--focus:#0050d8;--gold:#d08a2e;')
s=s.replace('--link:#1f5b94;','--link:#005ea2;')
s=s.replace('rgba(31,58,104,','rgba(26,68,128,')
s=s.replace(':focus-visible{outline:3px solid var(--amber)',':focus-visible{outline:3px solid var(--focus)')
s=s.replace('.search:focus-within{outline:3px solid var(--amber)','.search:focus-within{outline:3px solid #a1d3ff')
s=s.replace('.lang button[aria-pressed=true]{background:var(--amber);color:var(--navy3)}','.lang button[aria-pressed=true]{background:#fff;color:var(--navy)}')
s=s.replace('.search button{border:0;background:var(--amber);color:var(--navy3);','.search button{border:0;background:var(--amber);color:#fff;')
s=s.replace('.btn--amb{background:var(--amber);border-color:var(--amber);color:var(--navy3)}','.btn--amb{background:var(--amber);border-color:var(--amber);color:#fff}')
s=s.replace('.tbl tr.top3 .place{background:var(--amber);color:var(--navy3)}','.tbl tr.top3 .place{background:var(--amber);color:#fff}')
s=s.replace('text-transform:uppercase;color:var(--rust)','text-transform:uppercase;color:var(--focus)')
s=s.replace('.hero .kicker{color:var(--amber)','.hero .kicker{color:#a1d3ff')
s=s.replace('linear-gradient(160deg,#1f3a68 0%,#24467a 55%,#2e5288 100%)','linear-gradient(160deg,#162e51 0%,#1a4480 55%,#2a5caa 100%)')
s=s.replace('var(--amber) 0 22%,transparent 22% 24%,var(--rust) 24% 30%','#58b4ff 0 22%,transparent 22% 24%,#a1d3ff 24% 30%')
s=s.replace('.topbar{background:var(--navy3);color:#e6ebf3}','.topbar{background:var(--navy3);color:#e6ebf3}')
open(css,'w',encoding='utf-8').write(s)
r='assets/rankings.css'; t=open(r,encoding='utf-8').read()
t=t.replace('var(--amber) 0 22%,transparent 22% 24%,var(--rust) 24% 30%','#58b4ff 0 22%,transparent 22% 24%,#a1d3ff 24% 30%')
open(r,'w',encoding='utf-8').write(t)
n=0
for f in glob.glob('assets/*.css')+glob.glob('assets/*.js')+glob.glob('assets/img/*.svg')+['index.html']:
  x=open(f,encoding='utf-8').read(); y=x
  for a,b in [('#1f3a68','#1a4480'),('#1F3A68','#1a4480'),('#142645','#162e51'),('#ffd79a','#a1d3ff'),('#24467a','#1d4b8c'),('#2e5288','#2a5caa'),('#2d4f86','#2672de')]:
    y=y.replace(a,b)
  if y!=x: open(f,'w',encoding='utf-8').write(y); n+=1; print(f)
