p='/srv/libra/glpir-site/assets/'
s=open(p+'improve.js').read()
import re
# S3 / S6 guidance text
s=re.sub(r"    S3: \['pub', [^\n]*\n","    S3: ['pub', 'Not suggested. Qualifications are fixed by the UGC, AICTE or institutional recruitment rules under which posts are filled, so LIBRA India takes them as given and does not ask for them to be published.', 'सुझाव नहीं। योग्यताएँ UGC, AICTE या संस्थागत भर्ती नियमों से तय होती हैं जिनके अंतर्गत पद भरे जाते हैं, इसलिए LIBRA India इन्हें स्वीकार्य मानता है और प्रकाशित करने को नहीं कहता।'],\n",s,1)
s=re.sub(r"    S6: \['pub', [^\n]*\n","    S6: ['pub', 'Not suggested. Sanctioned posts are a matter for the institution; users are better served by a direct staff contact (S4) and a record of staff training (S5).', 'सुझाव नहीं। स्वीकृत पद संस्थान का विषय हैं; उपयोगकर्ताओं हेतु सीधा कर्मी संपर्क (S4) और कर्मी प्रशिक्षण का रिकॉर्ड (S5) अधिक उपयोगी है।'],\n",s,1)
s=re.sub(r"    S5: \['pub', [^\n]*\n","    S5: ['pub', 'Record staff training, deputation, cross exposure visits, refresher courses attended and papers presented, for example in the annual report or a news page.', 'कर्मियों के प्रशिक्षण, प्रतिनियुक्ति, अन्य संस्थानों के अध्ययन भ्रमण, पुनश्चर्या पाठ्यक्रम और प्रस्तुत शोध-पत्र दर्ज करें, उदाहरण हेतु वार्षिक रिपोर्ट या समाचार पृष्ठ में।'],\n",s,1)
# per-library: drop not-suggested checks
o="const miss = all.filter(it => !L.marks[it.id]).map(it => ({ it, g: gainOf(L, it.id) }));"
assert o in s
s=s.replace(o,"const NS = it => window.LIBRAUC && LIBRAUC.notSuggested(L, it.id);\n      const miss = all.filter(it => !L.marks[it.id] && !NS(it)).map(it => ({ it, g: gainOf(L, it.id) }));\n      const nsN = all.filter(it => !L.marks[it.id] && NS(it)).length, doneL = all.filter(it => L.marks[it.id]);",1)
o="${tr('checks not yet found', 'अभी न मिली जाँचें')}: <b>${miss.length}</b></p>"
assert o in s
s=s.replace(o,"${tr('practices seen', 'दिखी प्रथाएँ')}: <b>${doneL.length}</b> · ${tr('suggestions', 'सुझाव')}: <b>${miss.length}</b></p><p class=\"small muted\">${tr('A suggestion means only that the practice was not seen on the public pages read; many libraries do things they do not publish. If yours does, press \"We have or maintain this\".', 'सुझाव का अर्थ केवल इतना है कि पढ़े गए सार्वजनिक पृष्ठों पर यह प्रथा नहीं दिखी; कई पुस्तकालय ऐसे कार्य करते हैं जिन्हें वे प्रकाशित नहीं करते। यदि आपका पुस्तकालय करता है, तो \"यह हमारे पास है या हम इसे बनाए रखते हैं\" दबाएँ।')}${nsN ? ' ' + tr(`${nsN} checks are not suggested at all: staff qualifications and posts, which the recruitment rules already cover, and extra social platforms once one is active.`, `${nsN} जाँचें सुझाई ही नहीं जातीं: कर्मी योग्यता और पद, जिन्हें भर्ती नियम पहले से नियंत्रित करते हैं, तथा एक मंच सक्रिय होने पर अतिरिक्त सोशल मंच।`) : ''}</p>",1)
# done list + people link before suggestions
o="      ${kinds.map(k => { const xs = miss.filter("
assert o in s
s=s.replace(o,"      <details class=\"imp-done-list\"><summary><b>${tr('Already followed', 'पहले से पालन')}</b> <span class=\"tiny muted\">(${doneL.length})</span></summary><ul class=\"imp-dl\">${doneL.map(it => `<li><span class=\"imp-done\" aria-hidden=\"true\">&#10003;</span> <b>${esc(it.id)}</b> ${esc(il(it))} <span class=\"uc-st uc-st--done\">${tr('Done', 'पूर्ण')}</span></li>`).join('')}</ul></details>\n      <p class=\"small\"><a href=\"${href('library/' + L.key, { tab: 'people' })}\">${tr('See the staff and user-centric record of this library', 'इस पुस्तकालय का कर्मी एवं उपयोगकर्ता-केंद्रित रिकॉर्ड देखें')}</a></p>\n"+o,1)
# declare button in per-library rows
o="<p class=\"small\">${esc(act(it))}</p>"
assert o in s
s=s.replace(o,o+"${L ? (window.LIBRAUC && LIBRAUC.declared(L.key, it.id) ? `<p class=\"tiny\"><span class=\"uc-st uc-st--dec\">${tr('Declared by the library', 'पुस्तकालय द्वारा घोषित')}</span> ${tr('Not scored until a public page shows it.', 'सार्वजनिक पृष्ठ पर दिखने तक अंक नहीं।')} <a href=\"${href('reply', { lib: L.key })}\">${tr('Add the page link', 'पृष्ठ लिंक जोड़ें')}</a> <button type=\"button\" class=\"btn btn--sm\" data-imp-dec=\"${esc(it.id)}\" aria-pressed=\"true\">${tr('Withdraw declaration', 'घोषणा वापस लें')}</button></p>` : `<p><button type=\"button\" class=\"btn btn--sm\" data-imp-dec=\"${esc(it.id)}\" aria-pressed=\"false\">${tr('We have or maintain this', 'यह हमारे पास है या हम इसे बनाए रखते हैं')}</button></p>`) : ''}",1)
# general view: staff and users overview
o="<section class=\"sec\"><h2>${tr('Services, check by check',"
assert o in s
s=s.replace(o,"<section class=\"sec\"><h2>${tr('How the ranking reads staff and users', 'रैंकिंग कर्मियों और उपयोगकर्ताओं को कैसे पढ़ती है')}</h2>${window.LIBRAUC ? LIBRAUC.overview() : ''}</section>\n      "+o,1)
# wire declare buttons
o="    const s = $('#imp-lib'); if (s) s.onchange"
s=s.replace(o,"    $$('[data-imp-dec]').forEach(b => { b.onclick = () => { const lib = QS().get('lib'); if (!lib || !window.LIBRAUC) return; const id = b.dataset.impDec; LIBRAUC.declare(lib, id, b.getAttribute('aria-pressed') !== 'true'); render(false); setTimeout(() => { const nb = document.querySelector(`[data-imp-dec=\"${id}\"]`); if (nb) nb.focus(); }, 0); }; });\n"+o,1)
open(p+'improve.js','w').write(s)
r=open(p+'recheck.js').read()
o="const todo = items(L).filter(x => !L.marks[x.i.id]);"
assert o in r; r=r.replace(o,"const todo = items(L).filter(x => !L.marks[x.i.id] && !(window.LIBRAUC && LIBRAUC.notSuggested(L, x.i.id)));",1)
o="<ol class=\"steps\">${B.map(x => row(x, ref(x.i.id))).join('')}</ol>"
assert o in r; r=r.replace(o,o+"\n      <p class=\"tiny muted\">${tr('Not listed here: staff qualifications and posts, which the recruitment rules already cover, and extra social platforms once one is active. See the Staff and users tab for what has been followed.', 'यहाँ सूचीबद्ध नहीं: कर्मी योग्यता और पद, जिन्हें भर्ती नियम पहले से नियंत्रित करते हैं, तथा एक मंच सक्रिय होने पर अतिरिक्त सोशल मंच। क्या पालन हुआ है, यह कर्मी और उपयोगकर्ता टैब में देखें।')}</p>",1)
open(p+'recheck.js','w').write(r)
print('ok')
