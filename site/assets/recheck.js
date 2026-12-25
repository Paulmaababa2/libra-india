/* LIBRA India release 4.0: the Next steps panel and the live re-check.
   Unseen checks are split into (a) those met by at least four of the five reference libraries read outside India
   and (b) other or national provision. The live re-check reads the library's own pages again and tests the same patterns.
   It never changes the published score, which changes only at the next capture. */
(function () {
  'use strict';
  const NEG = /\b(do(es)? not|don't|not (yet )?(available|provided|offered)|planning to|plans? to|working on|will be (started|made|provided|available|uploaded)|proposed|under process|coming soon)\b/i;
  const items = L => {
    const W = D.core.reduce((a, x) => a + x.weight, 0), out = [];
    D.core.forEach(d => d.items.forEach(i => out.push({ i, dim: d.id, gain: 75 * d.weight / W / d.items.length })));
    const mod = (D.modules[L.module] || []);
    mod.forEach(i => out.push({ i, dim: 'MOD', gain: 25 / mod.length }));
    return out;
  };
  const G = () => D.global_ref || { must: [], count: {}, n: 5, na: {} };
  const row = (x, extra) => `<li><span><b>${esc(il(x.i))}</b><br><span class="tiny muted">${esc(x.i.id)}${extra ? ' · ' + extra : ''}</span></span><b class="small">+${fmt(Math.floor(x.gain * 100 + 0.5 - 1e-9) / 100, 2)}</b></li>`;
  window.planTab = function (L) {
    const g = G(), must = new Set(g.must), unseen = items(L).filter(x => !L.marks[x.i.id] && !(window.LIBRAUC && LIBRAUC.notSuggested(L, x.i.id))).sort((a, b) => b.gain - a.gain);
    const A = unseen.filter(x => must.has(x.i.id)), B = unseen.filter(x => !must.has(x.i.id));
    const met = g.must.filter(i => L.marks[i]).length;
    const ref = i => g.na && g.na[i] ? tr('India-specific; not applicable abroad', 'भारत-विशिष्ट; विदेश में लागू नहीं') :
      (g.count && g.count[i] !== undefined && g.count[i] !== null ? tr('published by ' + g.count[i] + ' of ' + g.n + ' reference libraries', g.n + ' में से ' + g.count[i] + ' संदर्भ पुस्तकालयों में प्रकाशित') : '');
    const cred = (k, en, hi) => (L[k] || []).length ? `<p class="small"><b>${tr(en, hi)}:</b> ${L[k].map(i => esc(i) + ' ' + esc(il(ITEM[i]))).join('; ')}</p>` : '';
    return `<div class="grid g2"><article class="card">
      <h2>${tr('Global must-haves not yet seen', 'वैश्विक अनिवार्य जाँचें जो अभी तक नहीं दिखीं')}</h2>
      <p class="small muted">${tr('A global must-have is a check that at least four of five reference research libraries outside India (MIT, Cambridge, Toronto, UCLA, HKU) publish on their own sites, read under the same patterns. This library meets ' + met + ' of ' + g.must.length + '.', 'वैश्विक अनिवार्य जाँच वह है जिसे भारत के बाहर के पाँच संदर्भ शोध पुस्तकालयों (MIT, Cambridge, Toronto, UCLA, HKU) में से कम से कम चार अपनी साइट पर प्रकाशित करते हैं, उन्हीं पैटर्न से पढ़कर। यह पुस्तकालय ' + g.must.length + ' में से ' + met + ' पूरी करता है।')}</p>
      ${A.length ? `<ol class="steps">${A.map(x => row(x, ref(x.i.id))).join('')}</ol>` : `<p class="note small"><b>${tr('All global must-haves are met on the pages read.', 'पढ़े गए पृष्ठों पर सभी वैश्विक अनिवार्य जाँचें पूरी हैं।')}</b> ${tr('The remaining items below are national provision or practices that even the reference libraries seldom publish.', 'नीचे शेष मद राष्ट्रीय प्रावधान हैं या ऐसी प्रथाएँ हैं जिन्हें संदर्भ पुस्तकालय भी कम ही प्रकाशित करते हैं।')}</p>`}
      <h2 style="margin-top:18px">${tr('Other provision not yet seen on the pages read', 'अन्य प्रावधान जो पढ़े गए पृष्ठों पर अभी तक नहीं दिखे')}</h2>
      <p class="small muted">${tr('These were not found on the ' + L.pages_read.length + ' public pages and library documents read (listed under Pages read). Many libraries provide such things but do not publish them. This is not a finding that the service is absent. Gains show how the formula works, not a promised change in service quality.', 'ये पढ़े गए ' + L.pages_read.length + ' सार्वजनिक पृष्ठों और पुस्तकालय दस्तावेज़ों (पढ़े गए पृष्ठ में सूचीबद्ध) पर नहीं मिले। कई पुस्तकालय ऐसी सेवाएँ देते हैं पर प्रकाशित नहीं करते। इसका अर्थ यह नहीं कि सेवा उपलब्ध नहीं है। अंक-वृद्धि केवल सूत्र को दर्शाती है, सेवा-गुणवत्ता में निश्चित सुधार नहीं।')}</p>
      <ol class="steps">${B.map(x => row(x, ref(x.i.id))).join('')}</ol>
      <p class="tiny muted">${tr('Not listed here: staff qualifications and posts, which the recruitment rules already cover, and extra social platforms once one is active. See the Staff and users tab for what has been followed.', 'यहाँ सूचीबद्ध नहीं: कर्मी योग्यता और पद, जिन्हें भर्ती नियम पहले से नियंत्रित करते हैं, तथा एक मंच सक्रिय होने पर अतिरिक्त सोशल मंच। क्या पालन हुआ है, यह कर्मी और उपयोगकर्ता टैब में देखें।')}</p>
      ${cred('new_marks_v40', 'Credited in release 4.0 from library documents and widened rules', 'रिलीज़ 4.0 में पुस्तकालय दस्तावेज़ों और विस्तृत नियमों से जोड़े गए')}
      ${cred('new_marks_v39', 'Credited in release 3.9 from further pages read', 'रिलीज़ 3.9 में और पृष्ठ पढ़कर जोड़े गए')}
    </article><div class="grid"><article class="card card--paper">
      <h2>${tr('Check again now', 'अभी फिर जाँचें')}</h2>
      <p class="small">${tr('Reads this library\'s home page and up to five of its pages read again, live, and tests the ' + unseen.length + ' checks not yet seen with the same patterns. Nothing found here changes the published score; it is counted at the next capture, under the same rule for every library.', 'इस पुस्तकालय का होम पृष्ठ और पढ़े गए पृष्ठों में से अधिकतम पाँच को अभी फिर पढ़ता है और अभी तक न दिखी ' + unseen.length + ' जाँचों को उन्हीं पैटर्न से परखता है। यहाँ मिला कुछ भी प्रकाशित अंक नहीं बदलता; उसे अगले संग्रहण में, सभी पुस्तकालयों के एक ही नियम से, गिना जाएगा।')}</p>
      <button class="btn btn--pri" type="button" data-recheck="${esc(L.key)}">${tr('Check again now', 'अभी फिर जाँचें')}</button>
      <div id="recheck-out" class="small" aria-live="polite" style="margin-top:12px"></div>
    </article><article class="card">
      <h2>${tr('Turn this into a quality plan', 'इसे गुणवत्ता योजना बनाएँ')}</h2>
      <p>${tr('Use the full checklist to document provision, assign responsibility and collect outcome evidence. A published link alone is insufficient for an external quality claim.', 'पूर्ण जाँच-सूची में सेवाएँ दर्ज करें, ज़िम्मेदारी तय करें और परिणाम-प्रमाण जुटाएँ। बाहरी गुणवत्ता दावे के लिए केवल लिंक पर्याप्त नहीं।')}</p>
      ${link('check', tr('Open the quality checklist', 'गुणवत्ता जाँच-सूची खोलें'), 'btn btn--pri')} <a class="btn" href="#/reply?lib=${esc(L.key)}">${tr('Already provided? Send the page link', 'पहले से उपलब्ध? पृष्ठ का लिंक भेजें')}</a>
      <p class="small muted" style="margin-top:14px">${tr('Next evidence band', 'अगली प्रमाण श्रेणी')}: ${L.plan.next_band ? (LANG === 'hi' ? BH[L.plan.next_band] : L.plan.next_band) + ' (' + L.plan.threshold + ')' : tr('Top band reached', 'शीर्ष श्रेणी प्राप्त')}</p>
      ${link('global', tr('See the global benchmark', 'वैश्विक मानदंड देखें'))}
    </article></div></div>`;
  };
  const clean = t => String(t).replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/https?:\/\/\S+/g, ' ').replace(/[*#|\\_`>\[\]()]+/g, ' ').replace(/\s+/g, ' ');
  async function recheck(key, out) {
    const L = D.libraries.find(l => l.key === key); if (!L || !window.LIBRAMeasure) return;
    const todo = items(L).filter(x => !L.marks[x.i.id] && !(window.LIBRAUC && LIBRAUC.notSuggested(L, x.i.id)));
    const urls = [L.url].concat((L.pages_read || []).filter(u => u !== L.url && !/\.pdf($|\?)/i.test(u)).slice(0, 5));
    const found = {}, read = [], failed = [];
    for (const u of urls) {
      out.textContent = tr('Reading ', 'पढ़ा जा रहा है: ') + u + ' …';
      let T; try { T = await LIBRAMeasure.fetchText(u); read.push(u); } catch (e) { failed.push(u); continue; }
      const C = clean(T);
      for (const x of todo) {
        if (found[x.i.id]) continue;
        let re = null;
        if (!x.i.rx && LIBRAMeasure.SOCIAL[x.i.id]) re = LIBRAMeasure.SOCIAL[x.i.id];
        else if (x.i.rx) { try { re = new RegExp(x.i.rx, 'ig'); } catch (e) { re = null; } }
        if (!re) continue;
        const src = x.i.rx ? C : T; let m; re.lastIndex = 0;
        if (re.global) { while ((m = re.exec(src))) { const w = src.slice(Math.max(0, m.index - 90), m.index + m[0].length + 90); if (!NEG.test(w)) break; if (!m[0].length) re.lastIndex++; } }
        else m = re.exec(src);
        if (m) found[x.i.id] = { u, ex: src.slice(Math.max(0, m.index - 70), m.index + m[0].length + 70) };
      }
    }
    const f = Object.keys(found);
    out.innerHTML = `<p><b>${tr('Pages read now', 'अभी पढ़े गए पृष्ठ')}: ${read.length}</b>${failed.length ? ' · ' + tr('could not be read', 'नहीं पढ़े जा सके') + ': ' + failed.length : ''} · ${esc(new Date().toISOString().slice(0, 16).replace('T', ' '))} UTC</p>` +
      (f.length ? `<p>${tr('Now found on the live pages (not yet in the published score):', 'जीवित पृष्ठों पर अब मिले (प्रकाशित अंक में अभी नहीं):')}</p><ul>${f.map(i => `<li><b>${esc(i)} ${esc(il(ITEM[i]))}</b>: “${esc(found[i].ex.trim())}” <a href="${esc(found[i].u)}" rel="noopener" target="_blank">${tr('page', 'पृष्ठ')}</a></li>`).join('')}</ul><p class="muted">${tr('Please check each excerpt. A pattern can match wording that does not describe the service; such matches are not counted.', 'कृपया हर अंश जाँचें। पैटर्न ऐसे शब्दों से भी मिल सकता है जो सेवा का वर्णन नहीं करते; ऐसे मिलान गिने नहीं जाते।')}</p>`
        : `<p>${tr('None of the checks not yet seen was found on the live pages. If the library provides them, publish a page that states them, or send the link.', 'अभी तक न दिखी कोई जाँच जीवित पृष्ठों पर नहीं मिली। यदि पुस्तकालय ये सेवाएँ देता है, तो उन्हें बताने वाला पृष्ठ प्रकाशित करें या लिंक भेजें।')}</p>`);
  }
  document.addEventListener('click', e => {
    const b = e.target.closest && e.target.closest('[data-recheck]'); if (!b) return;
    const out = document.getElementById('recheck-out'); b.disabled = true;
    recheck(b.dataset.recheck, out).catch(err => { out.textContent = tr('The live reader could not be reached: ', 'जीवित रीडर तक पहुँच नहीं हुई: ') + err.message; }).finally(() => { b.disabled = false; });
  });
  /* Global benchmark page (#/global) */
  window.globalPage = function () {
    const g = G(), refs = g.refs || [];
    const all = []; D.core.forEach(d => d.items.forEach(i => all.push([d.id, i]))); (D.modules.Academic || []).forEach(i => all.push(['MOD', i]));
    const pct = id => { const L = D.libraries; return Math.round(100 * L.filter(l => l.marks[id]).length / L.length); };
    const cell = (r, id) => { if (g.na && g.na[id]) return '<td class="muted">–</td>'; const m = r.marks && r.marks[id]; return m ? `<td><a style="display:inline-block;min-width:32px;min-height:32px;line-height:32px;text-align:center" href="${esc(m.page)}" rel="noopener" target="_blank" title="${esc(m.excerpt)}" aria-label="${esc(r.name + ' ' + id + ': ' + m.excerpt)}">✓</a></td>` : '<td class="muted">·</td>'; };
    const rows = all.map(([d, i]) => `<tr${g.must.includes(i.id) ? ' style="background:#eef2f8"' : ''}><th scope="row"><span class="tiny muted">${esc(i.id)}</span> ${esc(il(i))}</th>${refs.map(r => cell(r, i.id)).join('')}<td class="num">${g.na && g.na[i.id] ? '–' : esc(String(g.count[i.id]))}/${g.n}</td><td class="num">${pct(i.id)}%</td></tr>`).join('');
    return `<div class="wrap pad"><p class="kicker">LIBRA India 4.0</p><h1>${tr('Global benchmark', 'वैश्विक मानदंड')}</h1>
      <p>${tr(g.rule, 'हर संदर्भ पुस्तकालय का होम पृष्ठ और उसकी अपनी साइट के अधिकतम 30 जुड़े सेवा पृष्ठ पढ़े गए और भारतीय पुस्तकालयों वाले ही पैटर्न से परखे गए। पाँच में से कम से कम चार संदर्भ पुस्तकालयों द्वारा पूरी की गई जाँच को वैश्विक अनिवार्य माना गया है। भारत-विशिष्ट जाँचें लागू नहीं। संदर्भ पुस्तकालयों को न अंक दिए जाते हैं, न रैंक।')}</p>
      <p class="small muted">${tr('Read on ' + esc(g.date) + '. Shaded rows are global must-haves (' + g.must.length + '). A tick links to the page where the check was seen; hover for the excerpt. The patterns were written for Indian library sites, so a check not seen abroad may reflect different wording rather than absence. The last column is the share of the 423 Indian libraries that meet the check.', esc(g.date) + ' को पढ़ा गया। छायांकित पंक्तियाँ वैश्विक अनिवार्य जाँचें हैं (' + g.must.length + ')। ✓ उस पृष्ठ से जुड़ा है जहाँ जाँच दिखी। पैटर्न भारतीय पुस्तकालय साइटों के लिए लिखे गए हैं, इसलिए विदेश में न दिखी जाँच का कारण भिन्न शब्दावली भी हो सकती है। अंतिम स्तंभ 423 भारतीय पुस्तकालयों में जाँच पूरी करने वालों का अनुपात है।')}</p>
      <div class="tblwrap"><table class="tbl"><caption class="sr">${tr('Checks seen at five reference libraries', 'पाँच संदर्भ पुस्तकालयों में दिखी जाँचें')}</caption><thead><tr><th scope="col">${tr('Check', 'जाँच')}</th>${refs.map(r => `<th scope="col"><a href="${esc(r.url)}" rel="noopener" target="_blank">${esc(r.name.replace(/ Libraries| Library|University of /g, ''))}</a><br><span class="tiny muted">${r.pages_read} ${tr('pages', 'पृष्ठ')}</span></th>`).join('')}<th scope="col">${tr('Reference', 'संदर्भ')}</th><th scope="col">${tr('India', 'भारत')}</th></tr></thead><tbody>${rows}</tbody></table></div>
      <h2>${tr('Not applicable abroad', 'विदेश में लागू नहीं')}</h2><ul class="small">${Object.entries(g.na || {}).map(([i, r]) => `<li><b>${esc(i)}</b> ${esc(il(ITEM[i]))}: ${esc(r)}</li>`).join('')}</ul>
      <p class="small">${tr('What even the reference libraries rarely publish: a citizen\'s charter or service standards (' + g.count.Q2 + ' of 5), an open-access deposit policy on the library site (' + g.count.RV5 + ' of 5), and staff strength (' + g.count.S6 + ' of 5). These remain in the Indian checks because Indian public bodies are expected to publish them, but they are not treated as global must-haves.', 'जिन्हें संदर्भ पुस्तकालय भी कम ही प्रकाशित करते हैं: नागरिक चार्टर या सेवा मानक (5 में से ' + g.count.Q2 + '), पुस्तकालय साइट पर मुक्त-पहुँच जमा नीति (5 में से ' + g.count.RV5 + '), और कर्मचारी संख्या (5 में से ' + g.count.S6 + ')। ये भारतीय जाँचों में बने हैं क्योंकि भारतीय सार्वजनिक निकायों से इन्हें प्रकाशित करने की अपेक्षा है, पर इन्हें वैश्विक अनिवार्य नहीं माना गया है।')}</p>
      <p class="small">${tr('Caution: a match shows that a reference library site uses the words the pattern looks for, which is the same test applied to Indian libraries. Some matches are thin, for example a link name only. On a strict reading, A1, R8, U6, G1, U7 and S2 would fall below four of five references. Treat this list as a guide to what leading libraries usually publish, not as a formal standard.','सावधानी: मिलान केवल यह दर्शाता है कि संदर्भ पुस्तकालय की साइट पर वही शब्द हैं जिन्हें नियम खोजता है; भारतीय पुस्तकालयों पर भी यही परीक्षण लागू है। कुछ मिलान कमज़ोर हैं, जैसे केवल लिंक का नाम। कड़ी व्याख्या में A1, R8, U6, G1, U7 और S2 पाँच में से चार संदर्भों से नीचे आ जाएँगे। इस सूची को अग्रणी पुस्तकालयों की सामान्य प्रकाशित सेवाओं का मार्गदर्शक मानें, औपचारिक मानक नहीं।')}</p></div>`;
  };
})();
