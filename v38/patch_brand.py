import re
p='/srv/libra/glpir-site/'
h=open(p+'index.html',encoding='utf8').read()
old='<span class="brand__txt"><span class="brand__name"><b>LIBRA</b><i>India</i></span><small id="brand-sub">Service Quality Ranking of Government Libraries in India</small></span>'
new='<span class="brand__txt"><span class="brand__name"><b>LIBRA</b><i>India</i></span><small id="brand-sub" class="brand__sub"><span class="brand__s1">Service Quality Ranking</span><span class="brand__s2">of Government Libraries in India</span></small></span>'
assert old in h; h=h.replace(old,new)
h=h.replace('<img src="assets/img/libra_mark.svg" width="46" height="46" alt="">','<span class="brand__mk"><img src="assets/img/libra_mark.svg" width="44" height="44" alt=""></span>')
open(p+'index.html','w',encoding='utf8').write(h)
a=open(p+'assets/app.js',encoding='utf8').read()
old="$('#brand-sub').textContent=tr('Service Quality Ranking of Government Libraries in India','भारत के सरकारी पुस्तकालयों का सेवा-गुणवत्ता श्रेणीकरण');"
new="$('#brand-sub').innerHTML=`<span class=\"brand__s1\">${tr('Service Quality Ranking','सेवा-गुणवत्ता श्रेणीकरण')}</span><span class=\"brand__s2\">${tr('of Government Libraries in India','भारत के सरकारी पुस्तकालयों का')}</span>`;"
assert old in a; a=a.replace(old,new)
open(p+'assets/app.js','w',encoding='utf8').write(a)
c=open(p+'assets/style.css',encoding='utf8').read()
c+='''
/* brand lockup (3.8.1) */
.brand{gap:14px}
.brand__mk{position:relative;display:grid;place-items:center;width:56px;height:56px;border-radius:16px;background:linear-gradient(150deg,#fffdf8 0%,#f3ead8 100%);box-shadow:inset 0 0 0 1px #e6dccb,0 6px 14px -8px rgba(31,58,104,.45);flex:0 0 auto}
.brand__mk:after{content:"";position:absolute;inset:4px;border-radius:12px;border:1px solid rgba(208,138,46,.35);pointer-events:none}
.brand__mk img{width:40px;height:40px}
.brand__txt{padding-left:0;border-left:0;gap:3px}
.brand__name{align-items:baseline;gap:7px;line-height:1}
.brand__txt b{font-family:var(--serif);font-weight:700;font-size:1.7rem;letter-spacing:.11em;color:var(--navy);background:linear-gradient(180deg,#264a85 0%,#16294d 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.brand__txt i{font-family:var(--serif);font-style:italic;font-weight:600;font-size:1.22rem;letter-spacing:.01em;text-transform:none;color:#9a5b14}
.brand__sub{display:flex;flex-direction:column;gap:1px;margin-top:3px;white-space:nowrap}
.brand__s1{display:flex;align-items:center;gap:7px;font-size:.66rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#1f3a68}
.brand__s1:before{content:"";width:18px;height:2px;border-radius:2px;background:linear-gradient(90deg,var(--amber),#e8b86a)}
.brand__s2{font-family:var(--serif);font-style:italic;font-size:.8rem;color:#4f5869;padding-left:25px;letter-spacing:.01em}
html[lang="hi"] .brand__s1{letter-spacing:.02em;text-transform:none;font-size:.78rem}
html[lang="hi"] .brand__s2{font-style:normal;font-family:var(--sans);font-size:.76rem}
.brand:hover .brand__mk{box-shadow:inset 0 0 0 1px #d9c7a5,0 8px 18px -8px rgba(31,58,104,.55)}
@media (min-width:1181px) and (max-width:1320px){.brand__txt b{font-size:1.5rem}.brand__mk{width:50px;height:50px}.brand__mk img{width:36px;height:36px}}
@media (max-width:560px){.brand__sub{display:flex}.brand__s2{display:none}.brand__mk{width:46px;height:46px;border-radius:13px}.brand__mk:after{border-radius:10px}.brand__mk img{width:34px;height:34px}.brand__txt b{font-size:1.36rem}.brand__txt i{font-size:1rem}.brand__s1{font-size:.58rem;letter-spacing:.13em}.brand__s1:before{width:12px}}
'''
open(p+'assets/style.css','w',encoding='utf8').write(c)
print('ok')
