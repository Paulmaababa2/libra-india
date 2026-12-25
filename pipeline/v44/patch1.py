import re
p='/srv/libra/glpir-site/'
h=open(p+'index.html').read()
h=h.replace('<script src="assets/share.js?v=4.2" defer></script>','<script src="assets/share.js?v=4.2" defer></script>\n<script src="assets/usercentric.js?v=4.2" defer></script>')
h=h.replace('?v=4.2','?v=4.3'); open(p+'index.html','w').write(h)
a=open(p+'assets/app.js').read()
o="['overview',tr('Overview','अवलोकन')],"
assert o in a; a=a.replace(o,o+"['people',tr('Staff and users','कर्मी और उपयोगकर्ता')],",1)
o="else if(tab==='innov')"
a=a.replace(o,"else if(tab==='people')content=window.LIBRAUC?window.LIBRAUC.panel(L):'';\n "+o,1)
o="if(window.LIBRAShare)window.LIBRAShare.wire(L);"
assert o in a; a=a.replace(o,o+"if(window.LIBRAUC&&$('#uc-root'))window.LIBRAUC.wire(L);",1)
o="${L.plan.missing.slice(0,4).map("
assert o in a; a=a.replace(o,"${L.plan.missing.filter(x=>!(window.LIBRAUC&&LIBRAUC.notSuggested(L,x[0]))).slice(0,4).map(",1)
open(p+'assets/app.js','w').write(a)
r=open(p+'assets/recheck.js').read()
o="unseen = items(L).filter(x => !L.marks[x.i.id])"
assert o in r; r=r.replace(o,"unseen = items(L).filter(x => !L.marks[x.i.id] && !(window.LIBRAUC && LIBRAUC.notSuggested(L, x.i.id)))",1)
open(p+'assets/recheck.js','w').write(r)
print('ok')
