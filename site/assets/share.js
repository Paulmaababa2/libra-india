/* LIBRA India: profile sharing, evidence card and the home feature guide.
   Reuses tr, esc, groupName, BH, D and FW from app.js. Adds no score, rank or award. */
(function () {
  'use strict';
  const SITE = (location.origin + location.pathname).replace(/\/(index\.html)?$/, '');
  const profileURL = L => SITE + '/#/library/' + encodeURIComponent(L.key);
  const bandTxt = b => (LANG === 'hi' ? (BH[b] || b) : b);
  const xml = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const BANDC = { Exemplary: '#00704f', Strong: '#005ea2', Developing: '#8a5a00', Emerging: '#4d5a6e' };

  function fit(s, n) { s = String(s || ''); return s.length > n ? s.slice(0, n - 1).trim() + '\u2026' : s; }

  /* Evidence card: values are copied from the published record only. */
  function cardSVG(L) {
    const W = 480, H = 252, bc = BANDC[L.band] || '#1a4480';
    const nm0 = L.short || L.name, nfs = nm0.length > 30 ? 18 : 22, name = fit(nm0, nfs === 18 ? 44 : 34), lib = fit(L.library && L.library !== L.name ? L.library : L.name, 52);
    const cap = String(L.captured || '').slice(0, 10);
    const f = "font-family=\"'Source Sans 3','Noto Sans Devanagari',Arial,sans-serif\"";
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="img" aria-label="${xml(tr('LIBRA India evidence profile', 'LIBRA India प्रमाण प्रोफ़ाइल') + ': ' + (L.short || L.name) + ', ' + L.TSC + ' / 100')}">
<rect width="${W}" height="${H}" rx="14" fill="#ffffff"/><rect x="0.5" y="0.5" width="${W - 1}" height="${H - 1}" rx="14" fill="none" stroke="#c8d5e6"/>
<path d="M0 14a14 14 0 0 1 14-14h${W - 28}a14 14 0 0 1 14 14v34H0z" fill="#1a4480"/>
<text x="20" y="31" ${f} font-size="16" font-weight="700" fill="#ffffff">LIBRA <tspan fill="#a1d3ff">India</tspan></text>
<text x="${W - 20}" y="31" ${f} font-size="12.5" fill="#d9e8f6" text-anchor="end">${xml(tr('Library service evidence profile', 'पुस्तकालय सेवा प्रमाण प्रोफ़ाइल'))}</text>
<text x="20" y="80" ${f} font-size="${nfs}" font-weight="700" fill="#162e51">${xml(name)}</text>
<text x="20" y="102" ${f} font-size="13.5" fill="#4d5a6e">${xml(lib)}</text>
<text x="20" y="150" ${f} font-size="40" font-weight="700" fill="#1a4480">${xml(L.TSC)}</text>
<text x="${20 + String(L.TSC).length * 21 + 6}" y="150" ${f} font-size="14" fill="#4d5a6e">/ 100</text>
<text x="20" y="172" ${f} font-size="12.5" fill="#4d5a6e">${xml(tr('Evidence score', 'प्रमाण स्कोर'))}</text>
<rect x="196" y="122" width="${Math.max(96, bandTxt(L.band).length * 9 + 26)}" height="28" rx="14" fill="${bc}"/>
<text x="${196 + Math.max(96, bandTxt(L.band).length * 9 + 26) / 2}" y="141" ${f} font-size="13.5" font-weight="700" fill="#ffffff" text-anchor="middle">${xml(bandTxt(L.band))}</text>
<text x="${W - 20}" y="146" ${f} font-size="26" font-weight="700" fill="#162e51" text-anchor="end">${xml('#' + L.rank)} <tspan font-size="14" font-weight="400" fill="#4d5a6e">${xml(tr('of', '/') + ' ' + L.n)}</tspan></text>
<text x="${W - 20}" y="168" ${f} font-size="12.5" fill="#4d5a6e" text-anchor="end">${xml(fit(groupName(L.type), 34))}</text>
<line x1="20" y1="192" x2="${W - 20}" y2="192" stroke="#dfe7f1"/>
<text x="20" y="214" ${f} font-size="12" fill="#4d5a6e">${xml(tr('Evidence captured', 'प्रमाण कैप्चर') + ' ' + cap + ' \u00b7 ' + tr('Independent; not an official ranking', 'स्वतंत्र; आधिकारिक रैंकिंग नहीं'))}</text>
<text x="20" y="234" ${f} font-size="12" fill="#005ea2">${xml(tr('Check the evidence', 'प्रमाण जाँचें') + ': ' + SITE.replace('https://', '') + '/#/library/' + L.key)}</text>
</svg>`;
  }

  function panel(L) {
    if (!L || L.TSC == null) return '';
    const u = profileURL(L), t = encodeURIComponent(tr(`${L.short || L.name}: library service evidence profile on LIBRA India`, `${L.short || L.name}: LIBRA India पर पुस्तकालय सेवा प्रमाण प्रोफ़ाइल`));
    return `<details class="sh" id="share-panel"><summary class="btn btn--sm">${tr('Share and evidence card', 'साझा करें और प्रमाण कार्ड')}</summary>
<div class="sh__body card"><div class="sh__grid"><div><h2 class="sh__h">${tr('Share this profile', 'यह प्रोफ़ाइल साझा करें')}</h2>
<p class="small muted">${tr('The link opens this profile with its evidence, so anyone who receives it can check each mark.', 'लिंक इसी प्रोफ़ाइल को उसके प्रमाण सहित खोलता है, ताकि पाने वाला हर अंक की जाँच कर सके।')}</p>
<p class="sh__row"><button type="button" class="btn btn--sm btn--pri" data-sh-copy>${tr('Copy link', 'लिंक कॉपी करें')}</button>${navigator.share ? ` <button type="button" class="btn btn--sm" data-sh-native>${tr('Share', 'साझा करें')}</button>` : ''}
<a class="btn btn--sm" target="_blank" rel="noopener noreferrer" href="https://www.linkedin.com/sharing/share-offsite/?url=${encodeURIComponent(u)}">LinkedIn</a>
<a class="btn btn--sm" target="_blank" rel="noopener noreferrer" href="https://wa.me/?text=${t}%20${encodeURIComponent(u)}">WhatsApp</a>
<a class="btn btn--sm" target="_blank" rel="noopener noreferrer" href="https://twitter.com/intent/tweet?text=${t}&amp;url=${encodeURIComponent(u)}">X</a></p>
<p class="tiny sh__msg" data-sh-msg role="status" aria-live="polite"></p>
<h2 class="sh__h">${tr('Evidence card', 'प्रमाण कार्ड')}</h2>
<p class="small muted">${tr('A card that the library can place on its website, in an annual report or in an accreditation file. It repeats the score, band and peer-group place exactly as published here, gives the capture date and links back to this profile. It is not an award and not an official ranking.', 'यह कार्ड पुस्तकालय अपनी वेबसाइट, वार्षिक रिपोर्ट या प्रत्यायन फ़ाइल में लगा सकता है। इसमें स्कोर, श्रेणी और समकक्ष समूह में स्थान ठीक वैसे ही हैं जैसे यहाँ प्रकाशित हैं, साथ में कैप्चर की तिथि है, और यह इसी प्रोफ़ाइल से जुड़ता है। यह कोई पुरस्कार या आधिकारिक रैंकिंग नहीं है।')}</p>
<p class="sh__row"><button type="button" class="btn btn--sm" data-sh-svg>${tr('Download SVG', 'SVG डाउनलोड करें')}</button> <button type="button" class="btn btn--sm" data-sh-png>${tr('Download PNG', 'PNG डाउनलोड करें')}</button> <button type="button" class="btn btn--sm" data-sh-embed>${tr('Copy embed code', 'एम्बेड कोड कॉपी करें')}</button></p>
<p class="tiny muted">${tr('When the evidence is captured again, the card should be downloaded again so that it shows the current values.', 'प्रमाण दोबारा कैप्चर होने पर कार्ड फिर से डाउनलोड करें, ताकि उसमें वर्तमान मान दिखें।')}</p></div>
<div class="sh__card">${cardSVG(L)}</div></div></div></details>`;
  }

  function save(blob, name) { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 400); }
  async function copy(text) { try { await navigator.clipboard.writeText(text); return true; } catch (e) { const ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select(); let ok = false; try { ok = document.execCommand('copy'); } catch (_) { } ta.remove(); return ok; } }

  function wire(L) {
    const P = document.getElementById('share-panel'); if (!P || !L) return;
    const msg = P.querySelector('[data-sh-msg]'), say = t => { msg.textContent = t; };
    const u = profileURL(L), svg = cardSVG(L), fn = 'LIBRA_India_' + L.key + '_evidence_card';
    P.querySelector('[data-sh-copy]').onclick = async () => say(await copy(u) ? tr('Link copied.', 'लिंक कॉपी हो गया।') : u);
    const nb = P.querySelector('[data-sh-native]'); if (nb) nb.onclick = () => navigator.share({ title: 'LIBRA India', text: (L.short || L.name), url: u }).catch(() => { });
    P.querySelector('[data-sh-svg]').onclick = () => save(new Blob([svg], { type: 'image/svg+xml' }), fn + '.svg');
    P.querySelector('[data-sh-png]').onclick = () => {
      const img = new Image(), url = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' }));
      img.onload = () => { const c = document.createElement('canvas'); c.width = 960; c.height = 504; const x = c.getContext('2d'); x.drawImage(img, 0, 0, 960, 504); URL.revokeObjectURL(url); c.toBlob(b => b ? save(b, fn + '.png') : say(tr('The PNG could not be made in this browser; use the SVG.', 'इस ब्राउज़र में PNG नहीं बन सका; SVG का उपयोग करें।')), 'image/png'); };
      img.onerror = () => { URL.revokeObjectURL(url); say(tr('The PNG could not be made in this browser; use the SVG.', 'इस ब्राउज़र में PNG नहीं बन सका; SVG का उपयोग करें।')); };
      img.src = url;
    };
    P.querySelector('[data-sh-embed]').onclick = async () => {
      const b64 = btoa(unescape(encodeURIComponent(svg)));
      const code = `<a href="${u}" target="_blank" rel="noopener"><img src="data:image/svg+xml;base64,${b64}" width="480" height="252" alt="${xml(tr('LIBRA India evidence profile', 'LIBRA India प्रमाण प्रोफ़ाइल') + ': ' + (L.short || L.name) + ', ' + L.TSC + ' / 100, ' + bandTxt(L.band) + ', #' + L.rank + ' ' + tr('of', '/') + ' ' + L.n)}"></a>`;
      say(await copy(code) ? tr('Embed code copied. Paste it into the library website.', 'एम्बेड कोड कॉपी हो गया। इसे पुस्तकालय की वेबसाइट में चिपकाएँ।') : tr('Copying was blocked by the browser.', 'ब्राउज़र ने कॉपी करने से रोका।'));
    };
  }

  /* Home: a short guide to what the portal does, with live counts from the data. */
  function homeFeatures() {
    const pages = D.libraries.reduce((a, l) => a + (l.pages_read ? l.pages_read.length : 0), 0);
    const checks = FW.core.reduce((a, d) => a + d.items.length, 0) + (FW.modules.Academic ? FW.modules.Academic.length : 0);
    const corr = Array.isArray(D.data_corrections) ? D.data_corrections.length : 0;
    const T = [
      ['explore', tr('Open the evidence behind every mark', 'हर अंक के पीछे का प्रमाण देखें'), tr(`${pages.toLocaleString('en-IN')} library web pages were read. Each mark shows the excerpt and the page it came from.`, `${pages.toLocaleString('en-IN')} पुस्तकालय वेब पृष्ठ पढ़े गए। हर अंक के साथ अंश और उसका स्रोत पृष्ठ दिखता है।`), 'M4 5h16v14H4z M8 9h8 M8 13h5'],
      ['parameters', tr('One rule book for every library', 'हर पुस्तकालय के लिए एक ही नियम'), tr(`${checks} checks with published weights, applied in the same way to every institution.`, `${checks} जाँचें, प्रकाशित भार के साथ, हर संस्थान पर एक ही तरह लागू।`), 'M5 12l4 4 10-10'],
      ['measure', tr('Re-check a library now', 'अभी किसी पुस्तकालय की पुनः जाँच करें'), tr('Read a library website live in your browser and compare it with the stored result.', 'अपने ब्राउज़र में पुस्तकालय की वेबसाइट लाइव पढ़ें और संग्रहीत परिणाम से तुलना करें।'), 'M4 12a8 8 0 1 0 3-6.2 M4 4v4h4'],
      ['library/in0585?tab=innov', tr('See innovation, with sources', 'स्रोतों सहित नवाचार देखें'), tr('Emerging services and their stage, from planned to impact demonstrated, each linked to its source.', 'उभरती सेवाएँ और उनका चरण, नियोजित से प्रभाव-प्रदर्शित तक, हर एक अपने स्रोत से जुड़ा।'), 'M12 3l2.6 5.6 6 .6-4.5 4 1.3 6-5.4-3.1-5.4 3.1 1.3-6-4.5-4 6-.6z'],
      ['reply', tr('Reply and correct', 'उत्तर दें और सुधार कराएँ'), tr(`Libraries can submit evidence or a reply. ${corr} corrections are logged in the open revision record.`, `पुस्तकालय प्रमाण या उत्तर भेज सकते हैं। खुले संशोधन रिकॉर्ड में ${corr} सुधार दर्ज हैं।`), 'M4 6h16v10H8l-4 4z'],
      ['downloads', tr('Share and reuse the results', 'परिणाम साझा करें और पुनः उपयोग करें'), tr('Every profile has a share link and an evidence card. The full data set is open under CC BY 4.0, and the portal reads in English and Hindi.', 'हर प्रोफ़ाइल का साझा लिंक और प्रमाण कार्ड है। पूरा डेटा सेट CC BY 4.0 के अंतर्गत खुला है, और पोर्टल अंग्रेज़ी और हिंदी में उपलब्ध है।'), 'M12 4v11 M7 10l5 5 5-5 M5 20h14']
    ];
    return `<section class="sec feat" aria-labelledby="feat-h"><div class="sec__head"><div><p class="kicker">${tr('What you can do here', 'यहाँ आप क्या कर सकते हैं')}</p><h2 id="feat-h">${tr('Built to be checked', 'जाँच के लिए बनाया गया')}</h2></div></div>
<div class="feat__grid">${T.map(([r, h, p, d], i) => `<a class="feat__tile" href="#/${r}"><span class="feat__ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg></span><span class="feat__n" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span><h3>${h}</h3><p>${p}</p></a>`).join('')}</div></section>`;
  }

  window.LIBRAShare = { panel, wire, cardSVG, homeFeatures };
})();
