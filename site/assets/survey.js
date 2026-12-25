/* LIBRA India user survey of library service quality.
   Gap model (minimum, desired, perceived; 1 to 9) as used by SERVQUAL and LibQUAL+.
   Original statements covering the eleven LIBRA dimensions and the library as place.
   Everything is calculated and stored in the browser; nothing is sent to a server.
   The survey is not part of the LIBRA score. */
(function () {
  'use strict';
  const SVK = 'libra-survey-v1';
  // [en, hi]; the first statement of each section forms the short questionnaire
  const SV = [
    ['D1', [['Finding the books and journals I need through the library catalogue', 'पुस्तकालय कैटलॉग से आवश्यक पुस्तकें व पत्रिकाएँ खोज पाना'],
            ['Access to e-resources from home or off campus', 'घर या परिसर से बाहर से ई-संसाधनों तक पहुँच'],
            ['Opening hours that suit my needs', 'मेरी आवश्यकता के अनुरूप खुलने का समय']]],
    ['D2', [['Prompt and courteous help when I ask for it', 'माँगने पर शीघ्र एवं शिष्ट सहायता'],
            ['Easy borrowing, renewal and reservation of items', 'सामग्री का सरल निर्गमन, नवीनीकरण और आरक्षण'],
            ['Getting items the library does not hold (inter-library loan, document delivery)', 'पुस्तकालय में अनुपलब्ध सामग्री प्राप्त करना (अंतर-पुस्तकालय ऋण, प्रलेख आपूर्ति)']]],
    ['D3', [['Training that helps me find and evaluate information', 'सूचना खोजने और उसका मूल्यांकन करने का प्रशिक्षण'],
            ['Guidance on citing sources and avoiding plagiarism', 'स्रोतों का उल्लेख करने और साहित्यिक चोरी से बचने पर मार्गदर्शन'],
            ['Help in using databases and search tools', 'डेटाबेस और खोज उपकरणों के उपयोग में सहायता']]],
    ['D4', [['Support with literature searches for my research', 'शोध हेतु साहित्य-खोज में सहायता'],
            ['Advice on publishing, choosing journals and research metrics', 'प्रकाशन, पत्रिका-चयन और शोध मापकों पर परामर्श'],
            ['Help with reference management and research data', 'संदर्भ प्रबंधन और शोध डेटा में सहायता']]],
    ['D5', [['An institutional repository that makes our work easy to find', 'संस्थागत रिपॉज़िटरी जिससे हमारा कार्य आसानी से मिल सके'],
            ['Support with researcher profiles (ORCID, Google Scholar, IRINS)', 'शोधकर्ता प्रोफ़ाइल (ORCID, Google Scholar, IRINS) में सहायता'],
            ['Access to theses and the publications of the institution', 'शोध-प्रबंधों और संस्थान के प्रकाशनों तक पहुँच']]],
    ['D6', [['Being told about new resources and services', 'नए संसाधनों और सेवाओं की जानकारी मिलना'],
            ['Useful library updates on the website and social media', 'वेबसाइट और सोशल मीडिया पर उपयोगी पुस्तकालय सूचनाएँ'],
            ['An orientation that introduces new users to the library', 'नए उपयोगकर्ताओं हेतु पुस्तकालय परिचय (ओरिएंटेशन)']]],
    ['D7', [['A library website that is easy to use', 'उपयोग में सरल पुस्तकालय वेबसाइट'],
            ['Online services that work on my mobile phone', 'मोबाइल फ़ोन पर काम करने वाली ऑनलाइन सेवाएँ'],
            ['Self-service and digital tools (RFID, remote login, alerts)', 'स्व-सेवा और डिजिटल उपकरण (RFID, दूरस्थ लॉगिन, अलर्ट)']]],
    ['D8', [['Talks, exhibitions and book events', 'व्याख्यान, प्रदर्शनियाँ और पुस्तक-आयोजन'],
            ['Activities that encourage reading', 'पठन को प्रोत्साहित करने वाली गतिविधियाँ'],
            ['Collections for general and leisure reading', 'सामान्य एवं रुचिपूर्ण पठन हेतु संग्रह']]],
    ['D9', [['Services and facilities for users with disabilities', 'दिव्यांग उपयोगकर्ताओं हेतु सेवाएँ एवं सुविधाएँ'],
            ['Information and resources in Hindi and regional languages', 'हिन्दी और क्षेत्रीय भाषाओं में सूचना एवं संसाधन'],
            ['Fair and equal treatment of all users', 'सभी उपयोगकर्ताओं के साथ निष्पक्ष एवं समान व्यवहार']]],
    ['D10', [['Clear library rules and policies', 'स्पष्ट पुस्तकालय नियम और नीतियाँ'],
             ['A way to give feedback, and seeing it acted upon', 'प्रतिक्रिया देने का माध्यम और उस पर कार्रवाई होते देखना'],
             ['Published information on library performance (reports, statistics)', 'पुस्तकालय के प्रदर्शन पर प्रकाशित जानकारी (रिपोर्ट, आँकड़े)']]],
    ['D11', [['Staff who understand my information needs', 'मेरी सूचना आवश्यकताओं को समझने वाले कर्मचारी'],
             ['Staff with the knowledge to answer my questions', 'मेरे प्रश्नों का उत्तर देने का ज्ञान रखने वाले कर्मचारी'],
             ['Subject specialists I can approach', 'विषय-विशेषज्ञ जिनसे मैं संपर्क कर सकूँ']]],
    ['P', [['Quiet space for individual study', 'व्यक्तिगत अध्ययन हेतु शांत स्थान'],
           ['Space for group study and discussion', 'समूह अध्ययन और चर्चा हेतु स्थान'],
           ['A clean, comfortable and safe place (seating, lighting, Wi-Fi, power points)', 'स्वच्छ, आरामदायक और सुरक्षित स्थान (बैठक, प्रकाश, वाई-फ़ाई, बिजली)']]]
  ];
  const PLACE = ['Library as place', 'पुस्तकालय का स्थान एवं वातावरण'];
  const GEN = [['g1', 'Satisfaction with the way library staff treat users', 'पुस्तकालय कर्मचारियों द्वारा उपयोगकर्ताओं से व्यवहार पर संतोष'],
               ['g2', 'Satisfaction with library support for study, teaching and research', 'अध्ययन, शिक्षण और शोध हेतु पुस्तकालय सहयोग पर संतोष'],
               ['g3', 'Overall quality of library services', 'पुस्तकालय सेवाओं की समग्र गुणवत्ता']];
  const GROUPS = [['ug', 'Undergraduate student', 'स्नातक विद्यार्थी'], ['pg', 'Postgraduate student', 'स्नातकोत्तर विद्यार्थी'],
                  ['rs', 'Research scholar', 'शोधार्थी'], ['fa', 'Faculty member', 'संकाय सदस्य'], ['st', 'Staff member', 'कर्मचारी'],
                  ['pu', 'Public library member', 'सार्वजनिक पुस्तकालय सदस्य'], ['ot', 'Other', 'अन्य']];
  const FREQ = [['d', 'Daily', 'प्रतिदिन'], ['w', 'Weekly', 'साप्ताहिक'], ['m', 'Monthly', 'मासिक'], ['r', 'Rarely', 'कभी-कभार']];
  const LQ = [['AS', 'Affect of Service', 'सेवा का प्रभाव (Affect of Service)'], ['IC', 'Information Control', 'सूचना नियंत्रण (Information Control)'],
              ['LP', 'Library as Place', 'पुस्तकालय एक स्थान के रूप में (Library as Place)'], ['OV', 'Overall', 'समग्र']];
  const LV = [['m', 'Minimum', 'न्यूनतम'], ['d', 'Desired', 'अपेक्षित'], ['p', 'Perceived', 'अनुभूत']];

  const secName = s => { if (s === 'P') return tr(PLACE[0], PLACE[1]); const d = D.core.find(x => x.id === s); return d ? tr(d.name, d.hi) : s; };
  const items = form => SV.flatMap(([s, its]) => its.map((t, i) => ({ id: s + '.' + (i + 1), s, en: t[0], hi: t[1] })).filter((x, i) => form === 'full' || i === 0));
  const allItems = () => items('full');
  const iTxt = it => tr(it.en, it.hi);
  const f2 = v => v == null || isNaN(v) ? '–' : v.toFixed(2);
  const sg = v => v == null || isNaN(v) ? '–' : (v > 0 ? '+' : '') + v.toFixed(2);
  const mean = a => a.length ? a.reduce((x, y) => x + y, 0) / a.length : null;
  const vr = a => { const m = mean(a); return a.length > 1 ? a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1) : 0; };

  function get() { let s; try { s = JSON.parse(localStorage.getItem(SVK)); } catch (e) { s = null; } s = s || {};
    s.form = s.form || 'full'; s.responses = s.responses || []; s.lq = s.lq || { year: '', n: '', rows: {} }; s.lib = s.lib || ''; s.libName = s.libName || ''; return s; }
  function put(s) { try { localStorage.setItem(SVK, JSON.stringify(s)); } catch (e) { alert(tr('This browser could not store the data (storage is full or blocked).', 'यह ब्राउज़र डेटा सहेज नहीं सका (संग्रहण भरा या अवरुद्ध है)।')); } }
  const regName = id => { const r = D.register.find(x => x.id === id); return r ? r.name : ''; };

  /* ---------- calculation ---------- */
  function valid(t) { return Array.isArray(t) && t.every(v => Number.isInteger(v) && v >= 1 && v <= 9); }
  function compute(resps) {
    const out = { items: {}, secs: {}, gen: {}, n: resps.length, inv: 0, inc: 0, na: 0, groups: {} };
    resps.forEach(r => { out.groups[r.group || ''] = (out.groups[r.group || ''] || 0) + 1; });
    allItems().forEach(it => { const o = { m: [], d: [], p: [] };
      resps.forEach(r => { const t = r.r && r.r[it.id]; if (t == null) return; if (t === 'na') { out.na++; return; }
        if (!valid(t)) { out.inc++; return; } if (t[0] > t[1]) { out.inv++; return; } o.m.push(t[0]); o.d.push(t[1]); o.p.push(t[2]); });
      out.items[it.id] = o; });
    SV.forEach(([s, its]) => { const ids = its.map((x, i) => s + '.' + (i + 1)); const o = { m: [], d: [], p: [] }; let resp = 0;
      resps.forEach(r => { let any = false; ids.forEach(id => { const t = r.r && r.r[id]; if (valid(t) && t[0] <= t[1]) { o.m.push(t[0]); o.d.push(t[1]); o.p.push(t[2]); any = true; } }); if (any) resp++; });
      // Cronbach alpha of perceived scores: cases with valid ratings on every statement of the section
      const cases = resps.map(r => ids.map(id => { const t = r.r && r.r[id]; return valid(t) && t[0] <= t[1] ? t[2] : null; })).filter(c => c.every(v => v != null));
      let alpha = null; if (ids.length > 1 && cases.length >= 10) { const k = ids.length, iv = ids.map((_, j) => vr(cases.map(c => c[j]))).reduce((a, b) => a + b, 0), tv = vr(cases.map(c => c.reduce((a, b) => a + b, 0))); alpha = tv > 0 ? k / (k - 1) * (1 - iv / tv) : null; }
      out.secs[s] = Object.assign(o, { resp, alpha, cases: cases.length }); });
    GEN.forEach(([g]) => { out.gen[g] = resps.map(r => r.g && r.g[g]).filter(v => Number.isInteger(v) && v >= 1 && v <= 9); });
    return out;
  }
  const stat = o => { const m = mean(o.m), d = mean(o.d), p = mean(o.p); return { n: o.p.length, m, d, p, ag: p == null ? null : p - m, sg: p == null ? null : p - d }; };

  /* ---------- zone-of-tolerance chart: band from minimum to desired, marker at perceived ---------- */
  function zoneSVG(rows, title) {
    const W = 820, L = 300, R = 120, row = 30, top = 34, H = top + rows.length * row + 30, x = v => L + (v - 1) / 8 * (W - L - R);
    let g = `<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="${esc(title)}" class="sv-chart" xmlns="http://www.w3.org/2000/svg" font-family="Source Sans 3, Noto Sans Devanagari, sans-serif" font-size="13">`;
    for (let v = 1; v <= 9; v++) g += `<line x1="${x(v)}" x2="${x(v)}" y1="${top - 6}" y2="${H - 26}" stroke="#e4e8ef"/><text x="${x(v)}" y="${top - 12}" text-anchor="middle" fill="#575f6e">${v}</text>`;
    g += `<text x="${L}" y="14" fill="#575f6e" font-size="12">${esc(tr('Rating, 1 (low) to 9 (high)', 'मूल्यांकन, 1 (निम्न) से 9 (उच्च)'))}</text>`;
    rows.forEach((r, i) => { const y = top + i * row + row / 2; const lab = r.label.length > 44 ? r.label.slice(0, 42) + '…' : r.label;
      g += `<text x="${L - 10}" y="${y + 4}" text-anchor="end" fill="#1d2433"><title>${esc(r.label)}</title>${esc(lab)}</text>`;
      if (r.p == null) { g += `<text x="${L + 6}" y="${y + 4}" fill="#575f6e" font-style="italic">${esc(tr('No valid ratings', 'कोई मान्य मूल्यांकन नहीं'))}</text>`; return; }
      g += `<rect x="${x(r.m)}" y="${y - 7}" width="${Math.max(2, x(r.d) - x(r.m))}" height="14" fill="#cfe1da" stroke="#9cc3b6"/>`;
      const px = x(r.p);
      if (r.p < r.m) g += `<path d="M${px - 6} ${y - 5} L${px + 6} ${y - 5} L${px} ${y + 6} Z" fill="#a2482a"/>`;
      else if (r.p > r.d) g += `<path d="M${px - 6} ${y + 5} L${px + 6} ${y + 5} L${px} ${y - 6} Z" fill="#00704f"/>`;
      else g += `<circle cx="${px}" cy="${y}" r="5.5" fill="#1a4480"/>`;
      g += `<text x="${W - R + 10}" y="${y + 4}" fill="#1d2433">${f2(r.p)} <tspan fill="#575f6e">(n ${r.n})</tspan></text>`; });
    const ly = H - 10; g += `<rect x="${L}" y="${ly - 9}" width="22" height="10" fill="#cfe1da" stroke="#9cc3b6"/><text x="${L + 28}" y="${ly}" fill="#575f6e" font-size="12">${esc(tr('Minimum to desired (zone of tolerance)', 'न्यूनतम से अपेक्षित (सहनशीलता क्षेत्र)'))}</text>`;
    g += `<circle cx="${L + 290}" cy="${ly - 4}" r="5" fill="#1a4480"/><text x="${L + 300}" y="${ly}" fill="#575f6e" font-size="12">${esc(tr('Perceived', 'अनुभूत'))}</text>`;
    g += `<path d="M${L + 370} ${ly - 8} L${L + 382} ${ly - 8} L${L + 376} ${ly + 2} Z" fill="#a2482a"/><text x="${L + 388}" y="${ly}" fill="#575f6e" font-size="12">${esc(tr('below minimum', 'न्यूनतम से नीचे'))}</text></svg>`;
    return g;
  }

  /* ---------- view ---------- */
  const TABS = [['respond', 'Fill in a response', 'उत्तर भरें'], ['data', 'Responses and import', 'उत्तर एवं आयात'], ['results', 'Results', 'परिणाम'], ['libqual', 'LibQUAL+ results', 'LibQUAL+ परिणाम'], ['method', 'Method', 'पद्धति']];
  const opt = (v, l, sel) => `<option value="${v}" ${String(sel) === String(v) ? 'selected' : ''}>${l}</option>`;
  const scaleOpts = () => opt('', '–') + [1, 2, 3, 4, 5, 6, 7, 8, 9].map(v => opt(v, v)).join('') + opt('na', tr('N/A', 'लागू नहीं'));

  function vRespond(s) {
    const its = items(s.form); let cur = '';
    let h = `<div class="card sv-intro"><h2>${tr('How to answer', 'उत्तर कैसे दें')}</h2><p class="small">${tr('For each statement choose three ratings from 1 (low) to 9 (high):', 'प्रत्येक कथन के लिए 1 (निम्न) से 9 (उच्च) तक तीन मूल्यांकन चुनें:')}</p>
      <ul class="small sv-def"><li><b>${tr('Minimum', 'न्यूनतम')}</b>: ${tr('the lowest level of service you would accept', 'सेवा का वह न्यूनतम स्तर जो आपको स्वीकार्य हो')}</li><li><b>${tr('Desired', 'अपेक्षित')}</b>: ${tr('the level of service you would like', 'सेवा का वह स्तर जो आप चाहते हैं')}</li><li><b>${tr('Perceived', 'अनुभूत')}</b>: ${tr('the level of service the library provides now', 'सेवा का वह स्तर जो पुस्तकालय अभी दे रहा है')}</li></ul>
      <p class="small">${tr('Choose N/A when a service does not apply to you. Do not write your name anywhere.', 'जो सेवा आप पर लागू नहीं होती, उसके लिए "लागू नहीं" चुनें। कहीं भी अपना नाम न लिखें।')}</p></div>`;
    h += `<fieldset class="card sv-sec"><legend>${tr('About you', 'आपके बारे में')}</legend><div class="sv-two"><div class="form"><label for="sv-group">${tr('I am a', 'मैं हूँ')}</label><select id="sv-group">${opt('', '–')}${GROUPS.map(g => opt(g[0], tr(g[1], g[2]))).join('')}</select></div>
      <div class="form"><label for="sv-freq">${tr('How often do you use the library?', 'आप पुस्तकालय का उपयोग कितनी बार करते हैं?')}</label><select id="sv-freq">${opt('', '–')}${FREQ.map(g => opt(g[0], tr(g[1], g[2]))).join('')}</select></div></div></fieldset>`;
    its.forEach(it => { if (it.s !== cur) { if (cur) h += '</fieldset>'; cur = it.s;
        h += `<fieldset class="card sv-sec"><legend>${esc(secName(it.s))}</legend><div class="sv-head" aria-hidden="true"><span></span>${LV.map(l => `<span>${tr(l[1], l[2])}</span>`).join('')}</div>`; }
      h += `<div class="sv-item" data-item="${it.id}"><p class="sv-q" id="q-${it.id}">${esc(iTxt(it))}</p>${LV.map(l => `<label class="sv-cell"><span>${tr(l[1], l[2])}</span><select data-sv="${it.id}" data-lv="${l[0]}" aria-label="${esc(iTxt(it))}: ${tr(l[1], l[2])}">${scaleOpts()}</select></label>`).join('')}<p class="sv-warn tiny" aria-live="polite"></p></div>`; });
    h += '</fieldset>';
    h += `<fieldset class="card sv-sec"><legend>${tr('Overall', 'समग्र')}</legend>${GEN.map(g => `<div class="sv-gen"><label for="sv-${g[0]}">${tr(g[1], g[2])}</label><select id="sv-${g[0]}" data-gen="${g[0]}">${opt('', '–')}${[1, 2, 3, 4, 5, 6, 7, 8, 9].map(v => opt(v, v)).join('')}</select></div>`).join('')}
      <div class="form"><label for="sv-comment">${tr('Comments (optional; please do not write names)', 'टिप्पणी (वैकल्पिक; कृपया नाम न लिखें)')}</label><textarea id="sv-comment" rows="3" maxlength="1500"></textarea></div></fieldset>
      <p class="sv-actions"><button class="btn btn--pri" id="sv-save" type="button">${tr('Save response', 'उत्तर सहेजें')}</button><button class="btn" id="sv-clear" type="button">${tr('Clear form', 'प्रपत्र साफ़ करें')}</button><span id="sv-msg" class="small" role="status"></span></p>`;
    return h;
  }

  function vData(s) {
    const rows = s.responses.map((r, i) => { const n = Object.values(r.r || {}).filter(valid).length; const g = GROUPS.find(x => x[0] === r.group);
      return `<tr><td class="num">${i + 1}</td><td>${esc(r.date || '')}</td><td>${g ? tr(g[1], g[2]) : '–'}</td><td>${esc(r.libName || regName(r.lib) || '–')}</td><td class="num">${n}</td><td><button class="btn btn--sm" data-del="${i}" type="button" aria-label="${tr('Delete response', 'उत्तर हटाएँ')} ${i + 1}">${tr('Delete', 'हटाएँ')}</button></td></tr>`; }).join('');
    return `<div class="grid split sv-split"><div><div class="card"><h2>${tr('Stored responses', 'सहेजे गए उत्तर')} <span class="pill">${s.responses.length}</span></h2>
      <p class="small">${tr('Responses are kept only in this browser on this device. Download them regularly as a CSV file, which is also the backup.', 'उत्तर केवल इसी उपकरण के इस ब्राउज़र में रखे जाते हैं। इन्हें नियमित रूप से CSV फ़ाइल के रूप में डाउनलोड करें; यही बैकअप भी है।')}</p>
      ${s.responses.length ? `<div class="tblwrap"><table class="tbl"><thead><tr><th scope="col" class="num">#</th><th scope="col">${tr('Date', 'तिथि')}</th><th scope="col">${tr('User group', 'उपयोगकर्ता वर्ग')}</th><th scope="col">${tr('Library', 'पुस्तकालय')}</th><th scope="col" class="num">${tr('Statements rated', 'आँके गए कथन')}</th><th scope="col"><span class="sr">${tr('Action', 'क्रिया')}</span></th></tr></thead><tbody>${rows}</tbody></table></div>` : `<p class="muted small">${tr('No responses yet. Fill in a response or import a CSV file.', 'अभी कोई उत्तर नहीं। उत्तर भरें या CSV फ़ाइल आयात करें।')}</p>`}
      <p class="sv-actions"><button class="btn" id="sv-dl" type="button" ${s.responses.length ? '' : 'disabled'}>${tr('Download responses (CSV)', 'उत्तर डाउनलोड करें (CSV)')}</button><button class="btn" id="sv-wipe" type="button" ${s.responses.length ? '' : 'disabled'}>${tr('Delete all responses', 'सभी उत्तर हटाएँ')}</button></p></div></div>
      <div><div class="card"><h2>${tr('Collect on paper or in a spreadsheet', 'काग़ज़ या स्प्रेडशीट पर संग्रह')}</h2>
      <p class="small">${tr('Print the questionnaire for paper collection, or download the blank CSV template and enter one row per respondent in Excel. Use the values 1 to 9, NA for not applicable, and leave a cell empty when no answer was given. Save as CSV (UTF-8) and import it here. Responses collected through Google Forms or Microsoft Forms can be imported when the column headings match the template.', 'काग़ज़ पर संग्रह हेतु प्रश्नावली मुद्रित करें, या रिक्त CSV टेम्पलेट डाउनलोड कर Excel में प्रति उत्तरदाता एक पंक्ति भरें। 1 से 9 तक के मान, लागू न होने पर NA लिखें, और उत्तर न मिलने पर खाना खाली छोड़ें। CSV (UTF-8) के रूप में सहेजकर यहाँ आयात करें। Google Forms या Microsoft Forms के उत्तर भी आयात हो सकते हैं, यदि स्तंभ-शीर्षक टेम्पलेट के समान हों।')}</p>
      <p class="sv-actions"><button class="btn" id="sv-tpl" type="button">${tr('Blank template (CSV)', 'रिक्त टेम्पलेट (CSV)')}</button><button class="btn" id="sv-paper" type="button">${tr('Print questionnaire', 'प्रश्नावली मुद्रित करें')}</button></p>
      <div class="form"><label for="sv-file">${tr('Import completed CSV files', 'भरी हुई CSV फ़ाइलें आयात करें')}</label><input type="file" id="sv-file" accept=".csv,text/csv" multiple></div><p id="sv-imp" class="small" role="status"></p></div></div></div>`;
  }

  function vResults(s) {
    const q = QS(); const gsel = q.get('g') || ''; const libs = [...new Set(s.responses.map(r => r.lib || r.libName || ''))];
    const lsel = q.get('l') || ''; let resps = s.responses.filter(r => (!gsel || r.group === gsel) && (!lsel || (r.lib || r.libName || '') === lsel));
    if (!s.responses.length) return `<div class="card"><p>${tr('There are no responses yet, so there are no results. Results appear here as soon as responses are saved or imported.', 'अभी कोई उत्तर नहीं है, इसलिए परिणाम नहीं हैं। उत्तर सहेजे या आयात किए जाते ही परिणाम यहाँ दिखेंगे।')}</p></div>`;
    const c = compute(resps);
    const secRows = SV.map(([sid]) => Object.assign({ id: sid, label: secName(sid) }, stat(c.secs[sid]), { alpha: c.secs[sid].alpha, resp: c.secs[sid].resp }));
    const tblS = `<div class="tblwrap"><table class="tbl sv-tbl"><caption class="sr">${tr('Results by section', 'खंडवार परिणाम')}</caption><thead><tr><th scope="col">${tr('Section', 'खंड')}</th><th scope="col" class="num">${tr('Respondents', 'उत्तरदाता')}</th><th scope="col" class="num">${tr('Ratings', 'मूल्यांकन')}</th><th scope="col" class="num">${tr('Minimum', 'न्यूनतम')}</th><th scope="col" class="num">${tr('Desired', 'अपेक्षित')}</th><th scope="col" class="num">${tr('Perceived', 'अनुभूत')}</th><th scope="col" class="num">${tr('Adequacy gap', 'पर्याप्तता अंतराल')}</th><th scope="col" class="num">${tr('Superiority gap', 'श्रेष्ठता अंतराल')}</th><th scope="col" class="num">${tr('Alpha', 'अल्फ़ा')}</th></tr></thead><tbody>${secRows.map(r => `<tr><th scope="row">${esc(r.label)}</th><td class="num">${r.resp}</td><td class="num">${r.n}</td><td class="num">${f2(r.m)}</td><td class="num">${f2(r.d)}</td><td class="num">${f2(r.p)}</td><td class="num ${r.ag < 0 ? 'sv-neg' : ''}">${sg(r.ag)}</td><td class="num">${sg(r.sg)}</td><td class="num">${r.alpha == null ? '–' : r.alpha.toFixed(2)}</td></tr>`).join('')}</tbody></table></div>`;
    const itRows = allItems().map(it => Object.assign({ id: it.id, label: iTxt(it), s: it.s }, stat(c.items[it.id])));
    const tblI = `<details class="card sv-det"><summary>${tr('Results for each statement', 'प्रत्येक कथन के परिणाम')}</summary><div class="tblwrap"><table class="tbl sv-tbl"><thead><tr><th scope="col">${tr('Statement', 'कथन')}</th><th scope="col" class="num">n</th><th scope="col" class="num">${tr('Minimum', 'न्यूनतम')}</th><th scope="col" class="num">${tr('Desired', 'अपेक्षित')}</th><th scope="col" class="num">${tr('Perceived', 'अनुभूत')}</th><th scope="col" class="num">${tr('Adequacy gap', 'पर्याप्तता अंतराल')}</th><th scope="col" class="num">${tr('Superiority gap', 'श्रेष्ठता अंतराल')}</th></tr></thead><tbody>${itRows.map(r => `<tr><th scope="row"><span class="tiny muted">${r.id}</span> ${esc(r.label)}</th><td class="num">${r.n}</td><td class="num">${f2(r.m)}</td><td class="num">${f2(r.d)}</td><td class="num">${f2(r.p)}</td><td class="num ${r.ag < 0 ? 'sv-neg' : ''}">${sg(r.ag)}</td><td class="num">${sg(r.sg)}</td></tr>`).join('')}</tbody></table></div></details>`;
    const gen = `<div class="tblwrap"><table class="tbl sv-tbl"><thead><tr><th scope="col">${tr('Overall question', 'समग्र प्रश्न')}</th><th scope="col" class="num">n</th><th scope="col" class="num">${tr('Mean (1 to 9)', 'माध्य (1 से 9)')}</th></tr></thead><tbody>${GEN.map(g => `<tr><th scope="row">${tr(g[1], g[2])}</th><td class="num">${c.gen[g[0]].length}</td><td class="num">${f2(mean(c.gen[g[0]]))}</td></tr>`).join('')}</tbody></table></div>`;
    const grp = GROUPS.filter(g => c.groups[g[0]]).map(g => `${tr(g[1], g[2])} ${c.groups[g[0]]}`).concat(c.groups[''] ? [`${tr('Not stated', 'उल्लेख नहीं')} ${c.groups['']}`] : []).join(' · ');
    const below = secRows.filter(r => r.ag != null && r.ag < 0).map(r => r.label);
    return `<div class="card sv-filter"><div class="form"><label for="sv-fg">${tr('User group', 'उपयोगकर्ता वर्ग')}</label><select id="sv-fg">${opt('', tr('All users', 'सभी उपयोगकर्ता'), gsel)}${GROUPS.map(g => opt(g[0], tr(g[1], g[2]), gsel)).join('')}</select></div>
      ${libs.length > 1 ? `<div class="form"><label for="sv-fl">${tr('Library', 'पुस्तकालय')}</label><select id="sv-fl">${opt('', tr('All libraries in the stored responses', 'सहेजे गए उत्तरों के सभी पुस्तकालय'), lsel)}${libs.map(l => opt(esc(l), esc(regName(l) || l || tr('Not stated', 'उल्लेख नहीं')), lsel)).join('')}</select></div>` : ''}
      <p class="small" style="margin:0"><b>${c.n}</b> ${tr('responses', 'उत्तर')}${grp ? ' · ' + grp : ''}</p></div>
      ${c.n ? `<section class="card"><h2>${tr('Service quality by section', 'खंडवार सेवा-गुणवत्ता')}</h2><p class="small muted">${tr('The shaded band runs from the mean minimum to the mean desired rating. The marker is the mean perceived rating: a circle inside the band, a downward triangle below the minimum and an upward triangle above the desired level.', 'छायांकित पट्टी औसत न्यूनतम से औसत अपेक्षित मूल्यांकन तक है। चिह्न औसत अनुभूत मूल्यांकन है: पट्टी के भीतर वृत्त, न्यूनतम से नीचे उल्टा त्रिभुज और अपेक्षित से ऊपर सीधा त्रिभुज।')}</p>
      <div class="sv-chartwrap">${zoneSVG(secRows, tr('Service quality by section', 'खंडवार सेवा-गुणवत्ता'))}</div>
      <p class="small">${below.length ? tr('Perceived service is below the minimum acceptable level in: ', 'अनुभूत सेवा न्यूनतम स्वीकार्य स्तर से नीचे है: ') + esc(below.join('; ')) + '.' : tr('No section has a mean perceived rating below the mean minimum.', 'किसी खंड में औसत अनुभूत मूल्यांकन औसत न्यूनतम से नीचे नहीं है।')}</p>
      ${tblS}<p class="tiny muted">${tr('Adequacy gap = perceived minus minimum; a negative value means the minimum expectation is not met. Superiority gap = perceived minus desired; it is usually negative. Alpha is Cronbach alpha of perceived ratings for the three statements of a section, shown when at least ten respondents rated all three.', 'पर्याप्तता अंतराल = अनुभूत घटा न्यूनतम; ऋणात्मक मान का अर्थ है न्यूनतम अपेक्षा पूरी नहीं हुई। श्रेष्ठता अंतराल = अनुभूत घटा अपेक्षित; यह प्रायः ऋणात्मक होता है। अल्फ़ा तीनों कथनों के अनुभूत मूल्यांकनों का क्रोनबाख अल्फ़ा है, जो कम से कम दस उत्तरदाताओं के तीनों कथन आँकने पर दिखाया जाता है।')}
      ${tr('Excluded ratings', 'बाहर रखे गए मूल्यांकन')}: ${c.inv} ${tr('with minimum above desired', 'जिनमें न्यूनतम अपेक्षित से अधिक है')}, ${c.inc} ${tr('incomplete', 'अधूरे')}; ${c.na} ${tr('marked not applicable', 'लागू नहीं चिह्नित')}.</p></section>
      ${tblI}<section class="card"><h2>${tr('Overall satisfaction', 'समग्र संतोष')}</h2>${gen}</section>
      <p class="sv-actions"><button class="btn" id="sv-rcsv" type="button">${tr('Download results (CSV)', 'परिणाम डाउनलोड करें (CSV)')}</button><button class="btn" id="sv-svg" type="button">${tr('Download chart (SVG)', 'चार्ट डाउनलोड करें (SVG)')}</button><button class="btn" id="sv-print" type="button">${tr('Print report', 'रिपोर्ट मुद्रित करें')}</button></p>` : `<div class="card"><p>${tr('No responses match this filter.', 'इस फ़िल्टर से कोई उत्तर मेल नहीं खाता।')}</p></div>`}`;
  }

  function vLibqual(s) {
    const R = s.lq.rows || {}; const inp = (k, l) => `<input type="number" min="1" max="9" step="0.01" inputmode="decimal" data-lq="${k}" data-lv="${l}" value="${R[k] && R[k][l] != null ? R[k][l] : ''}" aria-label="${k} ${l}">`;
    const rows = LQ.map(([k, en, hi]) => { const r = R[k] || {}; const ok = ['m', 'd', 'p'].every(l => typeof r[l] === 'number');
      return `<tr><th scope="row">${tr(en, hi)}</th><td>${inp(k, 'm')}</td><td>${inp(k, 'd')}</td><td>${inp(k, 'p')}</td><td class="num">${ok ? sg(r.p - r.m) : '–'}</td><td class="num">${ok ? sg(r.p - r.d) : '–'}</td></tr>`; }).join('');
    const chartRows = LQ.map(([k, en, hi]) => { const r = R[k] || {}; const ok = ['m', 'd', 'p'].every(l => typeof r[l] === 'number'); return { label: tr(en, hi), m: ok ? r.m : null, d: ok ? r.d : null, p: ok ? r.p : null, n: s.lq.n || '–' }; });
    const any = chartRows.some(r => r.p != null);
    return `<div class="card"><h2>${tr('Enter results from a licensed LibQUAL+ survey', 'लाइसेंस प्राप्त LibQUAL+ सर्वेक्षण के परिणाम दर्ज करें')}</h2>
      <p class="small">${tr('If your library has taken part in LibQUAL+, enter the dimension means for minimum, desired and perceived service from your results notebook. The adequacy and superiority gaps and the chart are calculated here so that the results can be read next to the LIBRA evidence profile.', 'यदि आपके पुस्तकालय ने LibQUAL+ में भाग लिया है, तो परिणाम-पुस्तिका से न्यूनतम, अपेक्षित और अनुभूत सेवा के आयामवार माध्य दर्ज करें। पर्याप्तता एवं श्रेष्ठता अंतराल और चार्ट यहीं गणना किए जाते हैं ताकि परिणाम LIBRA साक्ष्य प्रोफ़ाइल के साथ पढ़े जा सकें।')}</p>
      <div class="sv-two"><div class="form"><label for="lq-year">${tr('Survey year', 'सर्वेक्षण वर्ष')}</label><input id="lq-year" inputmode="numeric" maxlength="4" value="${esc(s.lq.year)}"></div><div class="form"><label for="lq-n">${tr('Number of respondents', 'उत्तरदाताओं की संख्या')}</label><input id="lq-n" inputmode="numeric" value="${esc(s.lq.n)}"></div></div>
      <div class="tblwrap" style="margin-top:12px"><table class="tbl sv-tbl sv-lq"><thead><tr><th scope="col">${tr('Dimension', 'आयाम')}</th><th scope="col">${tr('Minimum', 'न्यूनतम')}</th><th scope="col">${tr('Desired', 'अपेक्षित')}</th><th scope="col">${tr('Perceived', 'अनुभूत')}</th><th scope="col" class="num">${tr('Adequacy gap', 'पर्याप्तता अंतराल')}</th><th scope="col" class="num">${tr('Superiority gap', 'श्रेष्ठता अंतराल')}</th></tr></thead><tbody id="lq-body">${rows}</tbody></table></div>
      <p id="lq-msg" class="small" role="status"></p>
      ${any ? `<div class="sv-chartwrap">${zoneSVG(chartRows, 'LibQUAL+')}</div><p class="sv-actions"><button class="btn" id="lq-csv" type="button">${tr('Download (CSV)', 'डाउनलोड (CSV)')}</button><button class="btn" id="lq-clear" type="button">${tr('Clear', 'साफ़ करें')}</button></p>` : ''}
      <p class="tiny muted">${tr('LibQUAL+® is a registered trademark of the Association of Research Libraries (ARL) and is offered by ARL as a licensed service. LIBRA India is not affiliated with ARL; the LibQUAL+ questionnaire is not reproduced on this site. Enter only results that your library is entitled to use.', 'LibQUAL+® एसोसिएशन ऑफ़ रिसर्च लाइब्रेरीज़ (ARL) का पंजीकृत ट्रेडमार्क है और ARL इसे लाइसेंस सेवा के रूप में देता है। LIBRA India का ARL से कोई संबंध नहीं है; LibQUAL+ प्रश्नावली इस साइट पर नहीं दी गई है। केवल वही परिणाम दर्ज करें जिनके उपयोग का अधिकार आपके पुस्तकालय को है।')}</p></div>`;
  }

  function vMethod() {
    return `<div class="card sv-method"><h2>${tr('What the survey measures', 'सर्वेक्षण क्या मापता है')}</h2>
      <p>${tr('The LIBRA score measures the public evidence of services on a library website. The survey adds what that evidence cannot show: how users judge the services they receive. It follows the gap model of service quality, in which users rate their minimum acceptable, desired and perceived level of each service (Parasuraman et al., 1988). LibQUAL+ applies the same three ratings on a 1 to 9 scale to 22 core statements in three dimensions (Rehman et al., 2014; Shoeb and Ahmed, 2020).', 'LIBRA अंक पुस्तकालय वेबसाइट पर सेवाओं के सार्वजनिक साक्ष्य को मापता है। सर्वेक्षण वह जोड़ता है जो साक्ष्य नहीं दिखा सकता: उपयोगकर्ता प्राप्त सेवाओं को कैसे आँकते हैं। यह सेवा-गुणवत्ता के अंतराल मॉडल पर आधारित है, जिसमें उपयोगकर्ता प्रत्येक सेवा के न्यूनतम स्वीकार्य, अपेक्षित और अनुभूत स्तर को आँकते हैं (Parasuraman et al., 1988)। LibQUAL+ यही तीन मूल्यांकन 1 से 9 के पैमाने पर तीन आयामों के 22 मुख्य कथनों पर लागू करता है (Rehman et al., 2014; Shoeb and Ahmed, 2020)।')}</p>
      <h3>${tr('Statements', 'कथन')}</h3><p>${tr('The LIBRA questionnaire has 36 statements written for this platform: three for each of the eleven LIBRA dimensions and three for the library as place. The short form uses the first statement of each section (12 statements). Three overall questions are rated once on the same 1 to 9 scale.', 'LIBRA प्रश्नावली में इस मंच के लिए लिखे गए 36 कथन हैं: LIBRA के ग्यारह आयामों में से प्रत्येक के लिए तीन और पुस्तकालय के स्थान के लिए तीन। संक्षिप्त रूप में प्रत्येक खंड का पहला कथन है (12 कथन)। तीन समग्र प्रश्न उसी 1 से 9 पैमाने पर एक बार आँके जाते हैं।')}</p>
      <h3>${tr('Calculation', 'गणना')}</h3><ul class="small"><li>${tr('Means are taken over all valid ratings in a statement or section.', 'माध्य किसी कथन या खंड के सभी मान्य मूल्यांकनों पर लिया जाता है।')}</li><li>${tr('Adequacy gap = perceived minus minimum. Superiority gap = perceived minus desired.', 'पर्याप्तता अंतराल = अनुभूत घटा न्यूनतम। श्रेष्ठता अंतराल = अनुभूत घटा अपेक्षित।')}</li><li>${tr('A rating is excluded when any of its three values is missing or when the minimum is higher than the desired level. Not applicable answers are counted separately and never treated as zero.', 'जब तीनों में से कोई मान अनुपस्थित हो या न्यूनतम अपेक्षित से अधिक हो, तब मूल्यांकन बाहर रखा जाता है। "लागू नहीं" उत्तर अलग गिने जाते हैं और कभी शून्य नहीं माने जाते।')}</li><li>${tr('Cronbach alpha of the perceived ratings is reported for each section once ten or more respondents have rated all of its statements.', 'प्रत्येक खंड के अनुभूत मूल्यांकनों का क्रोनबाख अल्फ़ा तब दिखाया जाता है जब दस या अधिक उत्तरदाताओं ने उसके सभी कथन आँके हों।')}</li></ul>
      <h3>${tr('Status and limits', 'स्थिति एवं सीमाएँ')}</h3><p>${tr('This is a pilot instrument. Its statements have not yet been tested for reliability and validity in Indian libraries, so results should be reported with the number of respondents, the user groups and the way respondents were invited. Results from small or self-selected samples describe those respondents only. Survey results are not part of the LIBRA score or place.', 'यह एक पायलट उपकरण है। इसके कथनों की विश्वसनीयता और वैधता का परीक्षण भारतीय पुस्तकालयों में अभी नहीं हुआ है, इसलिए परिणाम उत्तरदाताओं की संख्या, उपयोगकर्ता वर्गों और उन्हें आमंत्रित करने के तरीके सहित बताए जाने चाहिए। छोटे या स्व-चयनित नमूनों के परिणाम केवल उन्हीं उत्तरदाताओं का वर्णन करते हैं। सर्वेक्षण परिणाम LIBRA अंक या स्थान का भाग नहीं हैं।')}</p>
      <h3>${tr('Privacy', 'गोपनीयता')}</h3><p>${tr('No name, e-mail address or other identifier is asked for. Responses stay in the browser in which they were entered until they are downloaded or deleted; nothing is sent to LIBRA India.', 'कोई नाम, ई-मेल पता या अन्य पहचान नहीं माँगी जाती। उत्तर उसी ब्राउज़र में रहते हैं जिसमें भरे गए, जब तक उन्हें डाउनलोड या हटाया न जाए; LIBRA India को कुछ नहीं भेजा जाता।')}</p>
      <h3>${tr('References', 'संदर्भ')}</h3><ul class="small refs"><li>Ahmed, S. M. Z., &amp; Shoeb, M. Z. H. (2022). A psychometric evaluation of the applicability of LibQUAL+® in a developing country perspective in Bangladesh. <i>Performance Measurement and Metrics, 23</i>(3/4), 53–66. <a href="https://doi.org/10.1108/PMM-06-2021-0034" rel="noopener">https://doi.org/10.1108/PMM-06-2021-0034</a></li>
      <li>Association of Research Libraries. (n.d.). <i>LibQUAL+®</i>. <a href="https://www.arl.org/libqual/" rel="noopener">https://www.arl.org/libqual/</a></li>
      <li>Parasuraman, A., Zeithaml, V. A., &amp; Berry, L. L. (1988). SERVQUAL: A multiple-item scale for measuring consumer perceptions of service quality. <i>Journal of Retailing, 64</i>(1), 12–40.</li>
      <li>Rehman, S. U., Kyrillidou, M., &amp; Hameed, I. (2014). Reliability and validity of a modified LibQUAL+® survey in Pakistan: An Urdu language experience. <i>Malaysian Journal of Library &amp; Information Science, 19</i>(2), 83–102.</li>
      <li>Shoeb, M. Z. H., &amp; Ahmed, S. M. Z. (2020). How far are the public university libraries in Bangladesh meeting students' expectations? An analysis of service quality through LibQUAL+ core items. <i>Performance Measurement and Metrics, 22</i>(1), 49–69. <a href="https://doi.org/10.1108/PMM-05-2020-0028" rel="noopener">https://doi.org/10.1108/PMM-05-2020-0028</a></li></ul></div>`;
  }

  function viewSurvey() {
    const s = get(); const q = QS(); const lib = q.get('lib');
    if (lib && D.register.some(r => r.id === lib) && s.lib !== lib) { s.lib = lib; s.libName = regName(lib); put(s); }
    const tab = TABS.some(t => t[0] === q.get('tab')) ? q.get('tab') : 'respond';
    const body = { respond: vRespond, data: vData, results: vResults, libqual: vLibqual, method: vMethod }[tab](s);
    const libLink = s.lib && LIB[s.lib] ? ` <a class="tiny" href="#/library/${s.lib}">${tr('LIBRA evidence profile', 'LIBRA साक्ष्य प्रोफ़ाइल')}</a>` : '';
    return page(tr('User survey', 'उपयोगकर्ता सर्वेक्षण'), tr('Service quality survey', 'सेवा-गुणवत्ता सर्वेक्षण'),
      tr('A survey of how users judge library services, based on the gap model used by SERVQUAL and LibQUAL+: each user rates the minimum, desired and perceived level of a service on a scale of 1 to 9. It covers all eleven LIBRA dimensions and the library as place. Results are calculated in this browser and are reported beside, not inside, the LIBRA score.', 'उपयोगकर्ता पुस्तकालय सेवाओं को कैसे आँकते हैं, इसका सर्वेक्षण, जो SERVQUAL और LibQUAL+ में प्रयुक्त अंतराल मॉडल पर आधारित है: प्रत्येक उपयोगकर्ता किसी सेवा के न्यूनतम, अपेक्षित और अनुभूत स्तर को 1 से 9 के पैमाने पर आँकता है। इसमें LIBRA के सभी ग्यारह आयाम और पुस्तकालय का स्थान शामिल हैं। परिणाम इसी ब्राउज़र में गणना होते हैं और LIBRA अंक के साथ बताए जाते हैं, उसके भीतर नहीं।'),
      `<div class="card sv-setup"><div class="form sv-lib"><label for="sv-lib">${tr('Library surveyed', 'सर्वेक्षित पुस्तकालय')}</label><input id="sv-lib" list="sv-libs" value="${esc(s.libName)}" placeholder="${tr('Type to search the register', 'रजिस्टर में खोजने हेतु लिखें')}" autocomplete="off"><datalist id="sv-libs">${D.register.map(r => `<option value="${esc(r.name)}"></option>`).join('')}</datalist><p class="tiny muted" style="margin:4px 0 0">${s.lib ? esc(s.lib) + libLink : tr('Any library may be entered; libraries on the register are linked to their LIBRA profile.', 'कोई भी पुस्तकालय दर्ज किया जा सकता है; रजिस्टर के पुस्तकालय उनकी LIBRA प्रोफ़ाइल से जुड़ते हैं।')}</p></div>
       <div><p class="small" style="margin:0 0 6px"><b>${tr('Questionnaire', 'प्रश्नावली')}</b></p><div class="seg" role="group" aria-label="${tr('Questionnaire', 'प्रश्नावली')}"><button type="button" data-svform="full" aria-pressed="${s.form === 'full'}">${tr('Full, 36 statements', 'पूर्ण, 36 कथन')}</button><button type="button" data-svform="short" aria-pressed="${s.form === 'short'}">${tr('Short, 12 statements', 'संक्षिप्त, 12 कथन')}</button></div></div>
       <p class="small sv-count" style="margin:0"><b>${s.responses.length}</b> ${tr('responses stored in this browser', 'उत्तर इस ब्राउज़र में सहेजे गए')}</p></div>
       <nav class="sv-tabs" aria-label="${tr('Survey sections', 'सर्वेक्षण भाग')}">${TABS.map(t => `<a href="${href('survey', Object.assign({ tab: t[0] }, lib ? { lib } : {}))}" ${t[0] === tab ? 'aria-current="page"' : ''}>${tr(t[1], t[2])}</a>`).join('')}</nav>
       <div class="sv-body" data-tab="${tab}">${body}</div>`);
  }

  /* ---------- CSV ---------- */
  const COLS = () => ['response_id', 'date', 'library_id', 'library_name', 'form', 'user_group', 'frequency'].concat(allItems().flatMap(it => [it.id + '_min', it.id + '_des', it.id + '_per'])).concat(GEN.map(g => g[0]), ['comment']);
  function respRow(r, i) { return [r.id || 'R' + (i + 1), r.date || '', r.lib || '', r.libName || '', r.form || '', r.group || '', r.freq || '']
      .concat(allItems().flatMap(it => { const t = r.r && r.r[it.id]; if (t === 'na') return ['NA', 'NA', 'NA']; return Array.isArray(t) ? t.map(v => v == null ? '' : v) : ['', '', '']; }))
      .concat(GEN.map(g => r.g && r.g[g[0]] != null ? r.g[g[0]] : ''), [r.c || '']); }
  function parseCSV(t) { t = t.replace(/^\uFEFF/, ''); const rows = []; let row = [], f = '', q = false;
    for (let i = 0; i < t.length; i++) { const c = t[i];
      if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; } else f += c; }
    if (f !== '' || row.length) { row.push(f); rows.push(row); } return rows.filter(r => r.some(x => String(x).trim() !== '')); }
  function importRows(rows) { const head = rows[0].map(h => h.trim().toLowerCase()); const ix = k => head.indexOf(k.toLowerCase());
    const res = { ok: 0, skipped: 0, bad: 0, list: [] }; if (ix('user_group') < 0 && !allItems().some(it => ix(it.id + '_per') >= 0)) return null;
    const code = (v, L) => { v = String(v || '').trim().toLowerCase(); const m = L.find(x => x[0] === v || x[1].toLowerCase() === v || x[2] === v); return m ? m[0] : ''; };
    const num = v => { v = String(v ?? '').trim(); if (v === '') return null; if (/^n\/?a$/i.test(v)) return 'na'; const n = Number(v); return Number.isInteger(n) && n >= 1 && n <= 9 ? n : NaN; };
    rows.slice(1).forEach((c, k) => { const r = { id: (c[ix('response_id')] || '').trim() || 'I' + Date.now().toString(36) + k, date: (c[ix('date')] || '').trim(), lib: (c[ix('library_id')] || '').trim(), libName: (c[ix('library_name')] || '').trim(), form: (c[ix('form')] || '').trim(), group: code(c[ix('user_group')], GROUPS), freq: code(c[ix('frequency')], FREQ), r: {}, g: {}, c: (c[ix('comment')] || '').trim().slice(0, 1500) };
      let any = false;
      allItems().forEach(it => { const v = ['_min', '_des', '_per'].map(sfx => ix(it.id + sfx) >= 0 ? num(c[ix(it.id + sfx)]) : null);
        if (v.every(x => x == null)) return; any = true; if (v.some(x => x === 'na')) { r.r[it.id] = 'na'; return; }
        if (v.some(x => Number.isNaN(x))) res.bad++; r.r[it.id] = v.map(x => Number.isNaN(x) ? null : x); });
      GEN.forEach(g => { const v = ix(g[0]) >= 0 ? num(c[ix(g[0])]) : null; if (Number.isInteger(v)) { r.g[g[0]] = v; any = true; } else if (Number.isNaN(v)) res.bad++; });
      if (r.lib && !r.libName) r.libName = regName(r.lib);
      if (any) { res.ok++; res.list.push(r); } else res.skipped++; });
    return res; }

  function paperForm(s) {
    const its = items(s.form); let cur = '', body = '';
    its.forEach(it => { if (it.s !== cur) { cur = it.s; body += `<tr class="sec"><th colspan="5">${esc(secName(it.s))}</th></tr>`; } body += `<tr><td>${esc(iTxt(it))}</td><td></td><td></td><td></td><td></td></tr>`; });
    const w = window.open('', '_blank'); if (!w) { alert(tr('Allow pop-up windows to print the questionnaire.', 'प्रश्नावली मुद्रित करने हेतु पॉप-अप विंडो की अनुमति दें।')); return; }
    w.document.write(`<!doctype html><html lang="${LANG}"><head><meta charset="utf-8"><title>LIBRA India ${tr('service quality survey', 'सेवा-गुणवत्ता सर्वेक्षण')}</title><style>body{font-family:"Source Sans 3","Noto Sans Devanagari",Arial,sans-serif;font-size:11pt;margin:18mm;color:#1d2433}h1{font-size:16pt;margin:0 0 4px}table{border-collapse:collapse;width:100%;margin-top:10px}th,td{border:1px solid #999;padding:5px 6px;text-align:left;vertical-align:top}td:nth-child(n+2),th.c{width:16mm;text-align:center}tr.sec th{background:#eef3f1}p{margin:4px 0}</style></head><body>
      <h1>LIBRA India · ${tr('Service quality survey', 'सेवा-गुणवत्ता सर्वेक्षण')}</h1><p>${tr('Library', 'पुस्तकालय')}: ${esc(s.libName || '................................................')}</p>
      <p>${tr('Rate each statement from 1 (low) to 9 (high). Minimum: the lowest level you would accept. Desired: the level you would like. Perceived: the level the library provides now. Write NA if a service does not apply to you. Do not write your name.', 'प्रत्येक कथन को 1 (निम्न) से 9 (उच्च) तक आँकें। न्यूनतम: वह न्यूनतम स्तर जो आपको स्वीकार्य हो। अपेक्षित: वह स्तर जो आप चाहते हैं। अनुभूत: वह स्तर जो पुस्तकालय अभी देता है। सेवा लागू न हो तो NA लिखें। अपना नाम न लिखें।')}</p>
      <p>${tr('I am a', 'मैं हूँ')}: ${GROUPS.map(g => '☐ ' + tr(g[1], g[2])).join('  ')}</p><p>${tr('I use the library', 'मैं पुस्तकालय का उपयोग करता/करती हूँ')}: ${FREQ.map(g => '☐ ' + tr(g[1], g[2])).join('  ')}</p>
      <table><thead><tr><th>${tr('Statement', 'कथन')}</th><th class="c">${tr('Minimum', 'न्यूनतम')}</th><th class="c">${tr('Desired', 'अपेक्षित')}</th><th class="c">${tr('Perceived', 'अनुभूत')}</th><th class="c">NA</th></tr></thead><tbody>${body}</tbody></table>
      <table><tbody>${GEN.map(g => `<tr><td>${tr(g[1], g[2])} (1–9)</td><td style="width:20mm"></td></tr>`).join('')}</tbody></table><p style="margin-top:10px">${tr('Comments', 'टिप्पणी')}:</p><div style="border:1px solid #999;height:30mm"></div></body></html>`);
    w.document.close(); w.focus(); setTimeout(() => w.print(), 300); }

  /* ---------- wiring ---------- */
  function wireSurvey() {
    const s = get(); const q = QS(); const tab = q.get('tab') || 'respond';
    $$('[data-svform]').forEach(b => b.onclick = () => { const st = get(); st.form = b.dataset.svform; put(st); render(false); });
    const li = $('#sv-lib'); if (li) li.onchange = () => { const st = get(); const v = li.value.trim(); const m = D.register.find(r => r.name === v); st.lib = m ? m.id : ''; st.libName = v; put(st); render(false); };
    if (tab === 'respond' || !q.get('tab')) {
      const check = it => { const sels = $$(`[data-sv="${it}"]`), v = sels.map(x => x.value), w = $(`[data-item="${it}"] .sv-warn`);
        const bad = v[0] && v[1] && v[0] !== 'na' && v[1] !== 'na' && +v[0] > +v[1]; w.textContent = bad ? tr('The minimum is higher than the desired level; please check.', 'न्यूनतम स्तर अपेक्षित से अधिक है; कृपया जाँचें।') : ''; $(`[data-item="${it}"]`).classList.toggle('sv-bad', !!bad); };
      $$('[data-sv]').forEach(x => x.onchange = () => { const it = x.dataset.sv; if (x.value === 'na') $$(`[data-sv="${it}"]`).forEach(y => y.value = 'na'); else $$(`[data-sv="${it}"]`).forEach(y => { if (y.value === 'na') y.value = ''; }); check(it); });
      const clear = () => { $$('[data-sv],[data-gen],#sv-group,#sv-freq').forEach(x => x.value = ''); $('#sv-comment').value = ''; $$('.sv-item').forEach(x => { x.classList.remove('sv-bad'); $('.sv-warn', x).textContent = ''; }); };
      $('#sv-clear').onclick = clear;
      $('#sv-save').onclick = () => { const st = get(); const r = { id: 'R' + Date.now().toString(36), date: new Date().toISOString().slice(0, 10), lib: st.lib, libName: st.libName, form: st.form, group: $('#sv-group').value, freq: $('#sv-freq').value, r: {}, g: {}, c: $('#sv-comment').value.trim().slice(0, 1500) };
        let inc = 0, inv = 0, n = 0;
        items(st.form).forEach(it => { const v = $$(`[data-sv="${it.id}"]`).map(x => x.value); if (v.every(x => x === '')) return;
          if (v.includes('na')) { r.r[it.id] = 'na'; return; } const t = v.map(x => x === '' ? null : +x); r.r[it.id] = t; if (t.includes(null)) inc++; else { n++; if (t[0] > t[1]) inv++; } });
        GEN.forEach(g => { const v = $('#sv-' + g[0]).value; if (v) r.g[g[0]] = +v; });
        const msg = $('#sv-msg');
        if (!n && !Object.keys(r.g).length && !Object.values(r.r).includes('na')) { msg.textContent = tr('Nothing to save yet: rate at least one statement.', 'अभी सहेजने को कुछ नहीं: कम से कम एक कथन आँकें।'); return; }
        st.responses.push(r); put(st); clear(); window.scrollTo(0, 0);
        msg.textContent = tr(`Response ${st.responses.length} saved.`, `उत्तर ${st.responses.length} सहेजा गया।`) + (inc ? ' ' + tr(`${inc} statements were incomplete and will not be counted.`, `${inc} कथन अधूरे थे और गिने नहीं जाएँगे।`) : '') + (inv ? ' ' + tr(`${inv} had a minimum above the desired level and will not be counted.`, `${inv} में न्यूनतम अपेक्षित से अधिक था और गिने नहीं जाएँगे।`) : '');
        const cnt = $('.sv-count b'); if (cnt) cnt.textContent = st.responses.length; $('#sv-save').focus(); };
    }
    if (tab === 'data') {
      $$('[data-del]').forEach(b => b.onclick = () => { const st = get(); st.responses.splice(+b.dataset.del, 1); put(st); render(false); });
      const wipe = $('#sv-wipe'); if (wipe) wipe.onclick = () => { if (confirm(tr('Delete every stored response? Download them first if you need them.', 'सभी सहेजे गए उत्तर हटाएँ? आवश्यकता हो तो पहले डाउनलोड कर लें।'))) { const st = get(); st.responses = []; put(st); render(false); } };
      $('#sv-dl').onclick = () => download('libra_india_survey_responses.csv', [COLS()].concat(s.responses.map(respRow)));
      $('#sv-tpl').onclick = () => download('libra_india_survey_template.csv', [COLS()]);
      $('#sv-paper').onclick = () => paperForm(s);
      $('#sv-file').onchange = async e => { const out = $('#sv-imp'); let ok = 0, sk = 0, bad = 0, nf = 0; const st = get(); const ids = new Set(st.responses.map(r => r.id)); let dup = 0;
        for (const f of e.target.files) { const res = importRows(parseCSV(await f.text())); if (!res) { nf++; continue; } res.list.forEach(r => { if (ids.has(r.id)) { dup++; return; } ids.add(r.id); st.responses.push(r); ok++; }); sk += res.skipped; bad += res.bad; }
        put(st); render(false); const m = $('#sv-imp');
        if (m) m.textContent = tr(`${ok} responses imported.`, `${ok} उत्तर आयात हुए।`) + (dup ? ' ' + tr(`${dup} already stored were skipped.`, `${dup} पहले से सहेजे होने से छोड़े गए।`) : '') + (sk ? ' ' + tr(`${sk} empty rows skipped.`, `${sk} खाली पंक्तियाँ छोड़ी गईं।`) : '') + (bad ? ' ' + tr(`${bad} values outside 1 to 9 were left blank.`, `1 से 9 के बाहर के ${bad} मान खाली छोड़े गए।`) : '') + (nf ? ' ' + tr(`${nf} files did not have the template columns.`, `${nf} फ़ाइलों में टेम्पलेट के स्तंभ नहीं थे।`) : ''); };
    }
    if (tab === 'results' && s.responses.length) {
      const nav = (k, v) => { const p = Object.fromEntries(QS()); if (v) p[k] = v; else delete p[k]; location.hash = href('survey', p); };
      $('#sv-fg').onchange = e => nav('g', e.target.value); const fl = $('#sv-fl'); if (fl) fl.onchange = e => nav('l', e.target.value);
      const rc = $('#sv-rcsv'); if (!rc) return;
      const gsel = q.get('g') || '', lsel = q.get('l') || ''; const resps = s.responses.filter(r => (!gsel || r.group === gsel) && (!lsel || (r.lib || r.libName || '') === lsel)); const c = compute(resps);
      rc.onclick = () => { const rows = [['LIBRA India service quality survey', s.libName || '', 'responses ' + c.n, 'group ' + (gsel || 'all'), new Date().toISOString().slice(0, 10)], ['Level', 'Id', 'Label', 'n', 'Minimum', 'Desired', 'Perceived', 'Adequacy gap', 'Superiority gap', 'Cronbach alpha']];
        SV.forEach(([sid]) => { const t = stat(c.secs[sid]); rows.push(['Section', sid, sid === 'P' ? PLACE[0] : (D.core.find(x => x.id === sid) || {}).name, t.n, f2(t.m), f2(t.d), f2(t.p), sg(t.ag), sg(t.sg), c.secs[sid].alpha == null ? '' : c.secs[sid].alpha.toFixed(3)]); });
        allItems().forEach(it => { const t = stat(c.items[it.id]); rows.push(['Statement', it.id, it.en, t.n, f2(t.m), f2(t.d), f2(t.p), sg(t.ag), sg(t.sg), '']); });
        GEN.forEach(g => rows.push(['Overall', g[0], g[1], c.gen[g[0]].length, '', '', f2(mean(c.gen[g[0]])), '', '', '']));
        rows.push([], ['Excluded: minimum above desired', c.inv], ['Excluded: incomplete', c.inc], ['Not applicable', c.na]);
        download('libra_india_survey_results.csv', rows); };
      $('#sv-svg').onclick = () => { const svg = $('.sv-chart'); const b = new Blob(['<?xml version="1.0" encoding="UTF-8"?>\n' + svg.outerHTML], { type: 'image/svg+xml' }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'libra_india_survey_chart.svg'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); };
      $('#sv-print').onclick = () => { const d = $('.sv-det'); if (d) d.open = true; window.print(); };
    }
    if (tab === 'libqual') {
      const save = () => { const st = get(); st.lq.year = $('#lq-year').value.trim(); st.lq.n = $('#lq-n').value.trim(); let bad = 0;
        $$('[data-lq]').forEach(x => { const k = x.dataset.lq, l = x.dataset.lv; st.lq.rows[k] = st.lq.rows[k] || {}; const v = x.value.trim() === '' ? null : Number(x.value);
          if (v != null && (isNaN(v) || v < 1 || v > 9)) { bad++; x.setAttribute('aria-invalid', 'true'); st.lq.rows[k][l] = null; } else { x.removeAttribute('aria-invalid'); st.lq.rows[k][l] = v; } });
        put(st); return bad; };
      $$('[data-lq],#lq-year,#lq-n').forEach(x => x.onchange = () => { const bad = save(); const f = document.activeElement && document.activeElement.dataset ? [document.activeElement.dataset.lq, document.activeElement.dataset.lv] : null; render(false);
        if (bad) $('#lq-msg').textContent = tr('Values must lie between 1 and 9.', 'मान 1 से 9 के बीच होने चाहिए।');
        if (f && f[0]) { const el = $(`[data-lq="${f[0]}"][data-lv="${f[1]}"]`); if (el) el.focus(); } });
      const cs = $('#lq-csv'); if (cs) cs.onclick = () => { const st = get(); const rows = [['LibQUAL+ results entered in LIBRA India', st.libName || '', 'year ' + st.lq.year, 'n ' + st.lq.n], ['Dimension', 'Minimum', 'Desired', 'Perceived', 'Adequacy gap', 'Superiority gap']];
        LQ.forEach(([k, en]) => { const r = st.lq.rows[k] || {}; const ok = ['m', 'd', 'p'].every(l => typeof r[l] === 'number'); rows.push([en, r.m ?? '', r.d ?? '', r.p ?? '', ok ? (r.p - r.m).toFixed(2) : '', ok ? (r.p - r.d).toFixed(2) : '']); }); download('libra_india_libqual_results.csv', rows); };
      const cl = $('#lq-clear'); if (cl) cl.onclick = () => { if (confirm(tr('Clear the LibQUAL+ results?', 'LibQUAL+ परिणाम साफ़ करें?'))) { const st = get(); st.lq = { year: '', n: '', rows: {} }; put(st); render(false); } };
    }
  }

  // register the page with the portal
  ROUTES.survey = [() => viewSurvey(), () => wireSurvey(), 'Service quality survey'];
  ALIAS.libqual = 'survey'; ALIAS.feedback = 'survey'; ALIAS.servqual = 'survey';
  const at = NAV.findIndex(n => n[0] === 'measure'); NAV.splice(at + 1, 0, ['survey', 'Survey', 'सर्वेक्षण']);
  window.LIBRASurvey = { compute, importRows, parseCSV, items, COLS };
})();
