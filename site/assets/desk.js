/* LIBRA India: pilot service desk (#/desk).
   A reader reports a problem with a library service; the library acknowledges, works on and closes it;
   the reader confirms. In this static release the records are kept only in this browser (localStorage)
   and can be exported or imported as files. Nothing here changes any LIBRA score. */
(function () {
  'use strict';
  const KEY = 'libra_desk_v1', STAFF = 'libra_desk_staff';
  const CAT = [['opac', 'Catalogue or OPAC not working', 'कैटलॉग या OPAC काम नहीं कर रहा'], ['eres', 'E-journal or database access', 'ई-जर्नल या डेटाबेस तक पहुँच'],
    ['remote', 'Remote or off-campus access', 'दूरस्थ या परिसर से बाहर पहुँच'], ['web', 'Broken link or outdated web page', 'टूटी कड़ी या पुराना वेब पृष्ठ'],
    ['book', 'Book not found, request or loan', 'पुस्तक न मिलना, अनुरोध या ऋण'], ['space', 'Space, seating, power or Wi-Fi', 'स्थान, बैठक, बिजली या वाई-फ़ाई'],
    ['help', 'Help or reply from staff', 'कर्मचारियों से सहायता या उत्तर'], ['access', 'Accessibility or language', 'सुगम्यता या भाषा'], ['other', 'Something else', 'अन्य']];
  const ST = { reported: ['Reported', 'दर्ज', '#a2482a'], ack: ['Acknowledged', 'पावती दी गई', '#9a6a00'], progress: ['In progress', 'कार्य प्रगति पर', '#0072B2'], closed: ['Closed', 'बंद', '#00704f'] };
  const catName = id => { const c = CAT.find(x => x[0] === id) || CAT[CAT.length - 1]; return LANG === 'hi' ? c[2] : c[1]; };
  const stName = s => LANG === 'hi' ? ST[s][1] : ST[s][0];
  const load = () => { try { const a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } };
  const save = a => { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) { /* storage full or blocked */ } };
  const staff = () => { try { return localStorage.getItem(STAFF) === '1'; } catch (e) { return false; } };
  const DAY = 864e5;
  const when = iso => { const d = new Date(iso); return isNaN(d) ? '' : d.toLocaleString(LANG === 'hi' ? 'hi-IN' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' }); };
  const libs = () => D.libraries.filter(l => !l.live);
  const nm = l => l.short || l.name;
  const at = (r, s) => { const e = (r.log || []).find(x => x.s === s); return e ? e.at : null; };
  const days = (a, b) => (a && b) ? (new Date(b) - new Date(a)) / DAY : null;

  function stats(list) {
    const n = list.length, ack3 = list.filter(r => { const d = days(r.at, at(r, 'ack') || at(r, 'progress') || at(r, 'closed')); return d != null && d <= 3; }).length;
    const cl = list.filter(r => r.status === 'closed'), cl30 = cl.filter(r => { const d = days(r.at, at(r, 'closed')); return d != null && d <= 30; }).length;
    const conf = cl.filter(r => r.confirmed === true).length;
    const dd = cl.map(r => days(r.at, at(r, 'closed'))).filter(x => x != null).sort((a, b) => a - b);
    const med = dd.length ? dd[Math.floor(dd.length / 2)] : null;
    const idx = n ? Math.round(10 * (40 * ack3 / n + 40 * cl30 / n + 20 * (cl.length ? conf / cl.length : 0))) / 10 : null;
    return { n, ack3, cl: cl.length, cl30, conf, med, idx, open: n - cl.length };
  }

  const tabs = [['report', 'Report a problem', 'समस्या दर्ज करें'], ['track', 'Track reports', 'रिपोर्ट देखें'], ['resp', 'Responsiveness', 'उत्तरदायित्व'], ['plan', 'How it could join the ranking', 'यह श्रेणीकरण से कैसे जुड़ सकता है']];

  function reportTab(lib) {
    const groups = (GROUPS || []).map(g => `<optgroup label="${esc(groupName(g))}">${libs().filter(l => l.type === g).sort((a, b) => a.name.localeCompare(b.name)).map(l => `<option value="${esc(l.key)}"${l.key === lib ? ' selected' : ''}>${esc(l.name)}${l.state ? ' (' + esc(l.state) + ')' : ''}</option>`).join('')}</optgroup>`).join('');
    return `<form id="dk-form" class="dk-form" novalidate><div class="dk-grid">
      <label class="dk-f dk-f--wide">${tr('Library', 'पुस्तकालय')} <span class="dk-req">*</span><select id="dk-lib" required><option value="">${tr('Choose the library', 'पुस्तकालय चुनें')}</option>${groups}</select></label>
      <fieldset class="dk-f dk-f--wide dk-cats"><legend>${tr('What is the problem about?', 'समस्या किस विषय में है?')} <span class="dk-req">*</span></legend>${CAT.map(([id], i) => `<label class="dk-cat"><input type="radio" name="dk-cat" value="${id}"${i === 0 ? ' checked' : ''}><span>${esc(catName(id))}</span></label>`).join('')}</fieldset>
      <label class="dk-f dk-f--wide">${tr('Describe what happened', 'क्या हुआ, बताइए')} <span class="dk-req">*</span><textarea id="dk-text" rows="4" maxlength="1000" required placeholder="${tr('For example: the remote-access link on the e-resources page gives an error since Monday.', 'उदाहरण: ई-संसाधन पृष्ठ पर दूरस्थ पहुँच की कड़ी सोमवार से त्रुटि दे रही है।')}"></textarea></label>
      <label class="dk-f">${tr('Web address of the page (optional)', 'पृष्ठ का वेब पता (वैकल्पिक)')}<input id="dk-url" type="url" inputmode="url" placeholder="https://"></label>
      <label class="dk-f">${tr('Who are you? (optional)', 'आप कौन हैं? (वैकल्पिक)')}<select id="dk-who"><option value="">${tr('Prefer not to say', 'नहीं बताना चाहते')}</option><option value="student">${tr('Student', 'विद्यार्थी')}</option><option value="scholar">${tr('Research scholar', 'शोधार्थी')}</option><option value="faculty">${tr('Teacher', 'शिक्षक')}</option><option value="staff">${tr('Staff', 'कर्मचारी')}</option><option value="visitor">${tr('Visitor', 'आगंतुक')}</option></select></label></div>
      <p class="tiny muted">${tr('Please do not enter names, phone numbers or other personal details. In this pilot the report is saved only in this browser; export it to send it to the library.', 'कृपया नाम, फ़ोन नंबर या अन्य व्यक्तिगत विवरण न लिखें। इस प्रायोगिक चरण में रिपोर्ट केवल इसी ब्राउज़र में सहेजी जाती है; पुस्तकालय को भेजने हेतु इसे निर्यात करें।')}</p>
      <p id="dk-msg" class="dk-msg" role="status" aria-live="polite"></p><button class="btn btn--pri" type="submit">${tr('Save the report', 'रिपोर्ट सहेजें')}</button></form>`;
  }

  function card(r, isStaff) {
    const L = LIB[r.lib], steps = ['reported', 'ack', 'progress', 'closed'], cur = steps.indexOf(r.status);
    const btn = (a, en, hi) => `<button type="button" class="btn btn--sm dk-act" data-act="${a}" data-id="${esc(r.id)}">${tr(en, hi)}</button>`;
    let acts = '';
    if (isStaff) {
      if (r.status === 'reported') acts += btn('ack', 'Acknowledge', 'पावती दें');
      if (r.status === 'reported' || r.status === 'ack') acts += btn('progress', 'Mark in progress', 'प्रगति पर चिह्नित करें');
      if (r.status !== 'closed') acts += `<label class="dk-note">${tr('Reply or action taken', 'उत्तर या की गई कार्रवाई')}<input type="text" maxlength="300" id="dk-n-${esc(r.id)}"></label>` + btn('closed', 'Close with this note', 'इस टिप्पणी सहित बंद करें');
    } else if (r.status === 'closed' && r.confirmed == null) acts += btn('yes', 'Yes, it is solved', 'हाँ, हल हो गया') + btn('no', 'No, still a problem', 'नहीं, समस्या बनी है');
    if (r.status === 'closed' && (isStaff || r.confirmed === false)) acts += btn('reopen', 'Reopen', 'पुनः खोलें');
    return `<li class="dk-card" style="--sc:${ST[r.status][2]}"><div class="dk-card__h"><span class="dk-chip">${esc(stName(r.status))}</span><b>${esc(r.id)}</b><span class="tiny muted">${esc(when(r.at))}</span>${r.confirmed === true ? `<span class="dk-ok">${tr('Confirmed by reader', 'पाठक द्वारा पुष्टि')}</span>` : r.confirmed === false ? `<span class="dk-no">${tr('Reader says not solved', 'पाठक के अनुसार हल नहीं')}</span>` : ''}</div>
      <p class="dk-card__lib">${L ? `<a href="#/library/${esc(L.key)}">${esc(L.name)}</a>` : esc(r.lib)} · ${esc(catName(r.cat))}</p><p>${esc(r.text)}</p>${r.url ? `<p class="tiny"><a href="${esc(r.url)}" rel="noopener nofollow" target="_blank">${esc(r.url)}</a></p>` : ''}
      <ol class="dk-tl" aria-label="${tr('Progress', 'प्रगति')}">${steps.map((s, i) => { const e = (r.log || []).filter(x => x.s === s).pop(); return `<li class="${i <= cur ? 'is-done' : ''}"><b>${esc(stName(s))}</b>${e ? `<span class="tiny">${esc(when(e.at))}</span>${e.note ? `<span class="tiny">${esc(e.note)}</span>` : ''}` : ''}</li>`; }).join('')}</ol>${acts ? `<div class="dk-acts">${acts}</div>` : ''}</li>`;
  }

  function trackTab(lib) {
    const A = load(), isStaff = staff(), inA = [...new Set(A.map(r => r.lib))];
    const list = A.filter(r => !lib || r.lib === lib).sort((a, b) => b.at.localeCompare(a.at));
    return `<div class="dk-bar"><label>${tr('Library', 'पुस्तकालय')} <select id="dk-flt"><option value="">${tr('All libraries', 'सभी पुस्तकालय')} (${A.length})</option>${inA.map(k => `<option value="${esc(k)}"${k === lib ? ' selected' : ''}>${esc(LIB[k] ? nm(LIB[k]) : k)}</option>`).join('')}</select></label>
      <label class="dk-sw"><input type="checkbox" id="dk-staff"${isStaff ? ' checked' : ''}> ${tr('Library staff view (acknowledge and close)', 'पुस्तकालय कर्मचारी दृश्य (पावती एवं समाधान)')}</label>
      <span class="dk-bar__x"><button type="button" class="btn btn--sm" id="dk-x">${tr('Export Excel', 'Excel निर्यात')}</button><button type="button" class="btn btn--sm" id="dk-c">CSV</button><button type="button" class="btn btn--sm" id="dk-j">JSON</button><label class="btn btn--sm dk-imp">${tr('Import JSON', 'JSON आयात')}<input type="file" id="dk-i" accept="application/json,.json" class="sr"></label></span></div>
      <p id="dk-msg2" class="dk-msg" role="status" aria-live="polite"></p>
      ${list.length ? `<ul class="dk-list">${list.map(r => card(r, isStaff)).join('')}</ul>` : `<div class="dk-empty"><p>${tr('No reports are saved in this browser yet.', 'इस ब्राउज़र में अभी कोई रिपोर्ट सहेजी नहीं गई है।')}</p><a class="btn btn--pri" href="#/desk?tab=report${lib ? '&lib=' + esc(lib) : ''}">${tr('Report a problem', 'समस्या दर्ज करें')}</a></div>`}
      ${A.length ? `<p class="tiny"><button type="button" id="dk-clear">${tr('Delete all reports in this browser', 'इस ब्राउज़र की सभी रिपोर्ट हटाएँ')}</button></p>` : ''}`;
  }

  function respTab() {
    const A = load(), by = {};
    A.forEach(r => { (by[r.lib] = by[r.lib] || []).push(r); });
    const rows = Object.keys(by).map(k => ({ k, s: stats(by[k]) })).sort((a, b) => b.s.n - a.s.n);
    const pc = (a, b) => b ? Math.round(100 * a / b) + '%' : '–';
    return `<p class="muted">${tr('Worked out from the reports in this browser with the proposed formula below. A library needs at least 10 reports in twelve months before an index is shown.', 'इस ब्राउज़र की रिपोर्टों से नीचे दिए प्रस्तावित सूत्र द्वारा निकाला गया। सूचकांक दिखाने हेतु पुस्तकालय को बारह महीनों में कम से कम 10 रिपोर्ट चाहिए।')}</p>
      <div class="dk-formula"><span><b>40</b> × ${tr('share acknowledged within 3 days', '3 दिनों में पावती का अंश')}</span><span>+</span><span><b>40</b> × ${tr('share closed within 30 days', '30 दिनों में बंद का अंश')}</span><span>+</span><span><b>20</b> × ${tr('share of closures confirmed by the reader', 'पाठक द्वारा पुष्ट समाधानों का अंश')}</span></div>
      ${rows.length ? `<div class="tblwrap" role="region" aria-label="${tr('Responsiveness by library', 'पुस्तकालय अनुसार उत्तरदायित्व')}" tabindex="0"><table class="tbl"><thead><tr><th scope="col">${tr('Library', 'पुस्तकालय')}</th><th scope="col" class="num">${tr('Reports', 'रिपोर्ट')}</th><th scope="col" class="num">${tr('Open', 'खुली')}</th><th scope="col" class="num">${tr('Acknowledged ≤ 3 days', 'पावती ≤ 3 दिन')}</th><th scope="col" class="num">${tr('Closed ≤ 30 days', 'बंद ≤ 30 दिन')}</th><th scope="col" class="num">${tr('Confirmed', 'पुष्ट')}</th><th scope="col" class="num">${tr('Median days to close', 'बंद होने के माध्य दिन')}</th><th scope="col" class="num">${tr('Index (0–100)', 'सूचकांक (0–100)')}</th></tr></thead>
      <tbody>${rows.map(({ k, s }) => `<tr><th scope="row">${LIB[k] ? `<a href="#/library/${esc(k)}">${esc(nm(LIB[k]))}</a>` : esc(k)}</th><td class="num">${s.n}</td><td class="num">${s.open}</td><td class="num">${pc(s.ack3, s.n)}</td><td class="num">${pc(s.cl30, s.n)}</td><td class="num">${pc(s.conf, s.cl)}</td><td class="num">${s.med == null ? '–' : fmt(s.med, 1)}</td><td class="num">${s.n >= 10 ? `<b>${fmt(s.idx, 1)}</b>` : `<span class="tiny muted">${tr('too few reports', 'रिपोर्ट बहुत कम')}</span>`}</td></tr>`).join('')}</tbody></table></div>` : `<p class="dk-empty">${tr('No reports yet, so there is nothing to work out.', 'अभी कोई रिपोर्ट नहीं, इसलिए गणना हेतु कुछ नहीं है।')}</p>`}`;
  }

  function planTab() {
    const box = (c, h, p) => `<div class="dk-pl" style="--tc:${c}"><h2>${h}</h2>${p}</div>`;
    return `<div class="dk-plan">
      ${box('#a2482a', tr('Why the number of problems is not used', 'समस्याओं की संख्या का उपयोग क्यों नहीं'), `<p>${tr('Counting complaints would punish the libraries that are busiest and most open to their readers, and a few people could flood a desk to pull a library down. A large library will always receive more reports than a small one.', 'शिकायतें गिनने से सबसे व्यस्त और पाठकों के प्रति सबसे खुले पुस्तकालय दंडित होंगे, और कुछ लोग डेस्क को भरकर किसी पुस्तकालय को नीचे खींच सकते हैं। बड़ा पुस्तकालय हमेशा छोटे से अधिक रिपोर्ट पाएगा।')}</p><p>${tr('What can be measured fairly is how the library responds: how quickly it acknowledges, how many problems it closes, and whether readers agree they were solved.', 'निष्पक्ष रूप से यह मापा जा सकता है कि पुस्तकालय कैसे प्रत्युत्तर देता है: कितनी जल्दी पावती देता है, कितनी समस्याएँ हल करता है, और क्या पाठक सहमत हैं कि वे हल हुईं।')}</p>`)}
      ${box('#0072B2', tr('Safeguards before any score', 'किसी भी अंक से पहले सुरक्षा उपाय'), `<ul><li>${tr('At least 10 reports in twelve months before an index is shown.', 'सूचकांक दिखाने से पहले बारह महीनों में कम से कम 10 रिपोर्ट।')}</li><li>${tr('One report per person per problem; abusive or off-topic reports removed by a named moderator.', 'प्रति व्यक्ति प्रति समस्या एक रिपोर्ट; अपमानजनक या असंबद्ध रिपोर्ट नामित मॉडरेटर द्वारा हटाई जाएँ।')}</li><li>${tr('No personal data in the public record; the library may reply to every report.', 'सार्वजनिक अभिलेख में कोई व्यक्तिगत आँकड़ा नहीं; पुस्तकालय प्रत्येक रिपोर्ट का उत्तर दे सकता है।')}</li><li>${tr('A closure counts as confirmed only when the reader agrees, or after 14 days without a reply from the reader.', 'समाधान तभी पुष्ट माना जाए जब पाठक सहमत हो, या पाठक के उत्तर के बिना 14 दिन बीतने पर।')}</li></ul>`)}
      ${box('#00704f', tr('Three steps to a real indicator', 'वास्तविक संकेतक तक तीन कदम'), `<ol><li><b>${tr('Pilot (this release).', 'प्रायोगिक (यह संस्करण)।')}</b> ${tr('The desk works in the browser, so libraries and readers can try the workflow and export the records. It changes no score.', 'डेस्क ब्राउज़र में चलता है, ताकि पुस्तकालय और पाठक कार्यप्रवाह आज़मा सकें और अभिलेख निर्यात कर सकें। इससे कोई अंक नहीं बदलता।')}</li><li><b>${tr('Library-run desks.', 'पुस्तकालय-संचालित डेस्क।')}</b> ${tr('Each library runs its own desk (for example the open-source osTicket, or the problem-report form in the Koha OPAC) and publishes monthly acknowledgement and closure figures on its own site. LIBRA can then read those figures as public web evidence, under the same rule as every other check.', 'प्रत्येक पुस्तकालय अपना डेस्क चलाए (जैसे मुक्त स्रोत osTicket, या Koha OPAC का समस्या-रिपोर्ट प्रपत्र) और अपनी साइट पर मासिक पावती एवं समाधान आँकड़े प्रकाशित करे। तब LIBRA उन आँकड़ों को अन्य सभी जाँचों के समान नियम से सार्वजनिक वेब साक्ष्य के रूप में पढ़ सकता है।')}</li><li><b>${tr('Consultation, then an indicator.', 'परामर्श, फिर संकेतक।')}</b> ${tr('After consultation with libraries, the index could enter the engagement and outreach layer as a new feedback component. It would not enter the main LIBRA score until it has been tested for a full year.', 'पुस्तकालयों से परामर्श के बाद यह सूचकांक सहभागिता एवं प्रसार स्तर में एक नए प्रतिक्रिया घटक के रूप में जुड़ सकता है। पूरे एक वर्ष के परीक्षण से पहले यह मुख्य LIBRA अंक में नहीं जुड़ेगा।')}</li></ol>`)}
      ${box('#7178a0', tr('A worked illustration', 'एक उदाहरण गणना'), `<p>${tr('An illustration, not data: a library receives 20 reports, acknowledges 18 within 3 days, closes 15 within 30 days, and readers confirm 12 of its 16 closures. Index = 40 × 18/20 + 40 × 15/20 + 20 × 12/16 = 36 + 30 + 15 = 81.', 'यह उदाहरण है, आँकड़ा नहीं: एक पुस्तकालय को 20 रिपोर्ट मिलती हैं, वह 18 की 3 दिनों में पावती देता है, 15 को 30 दिनों में बंद करता है, और पाठक उसके 16 समाधानों में से 12 की पुष्टि करते हैं। सूचकांक = 40 × 18/20 + 40 × 15/20 + 20 × 12/16 = 36 + 30 + 15 = 81।')}</p>`)}</div>`;
  }

  function view() {
    const p = QS(), tab = tabs.some(t => t[0] === p.get('tab')) ? p.get('tab') : 'report', lib = p.get('lib') && LIB[p.get('lib')] ? p.get('lib') : '';
    const A = load(), s = stats(A);
    const tl = `<nav class="dk-tabs" aria-label="${tr('Service desk sections', 'सेवा डेस्क अनुभाग')}">${tabs.map(([id, en, hi]) => `<a href="${href('desk', Object.assign({ tab: id }, lib ? { lib } : {}))}"${id === tab ? ' aria-current="page"' : ''}>${tr(en, hi)}</a>`).join('')}</nav>`;
    const kp = `<div class="dk-kpi"><div><b>${s.n}</b><span>${tr('reports in this browser', 'इस ब्राउज़र में रिपोर्ट')}</span></div><div><b>${s.open}</b><span>${tr('still open', 'अभी खुली')}</span></div><div><b>${s.cl}</b><span>${tr('closed', 'बंद')}</span></div><div><b>${s.conf}</b><span>${tr('confirmed by readers', 'पाठकों द्वारा पुष्ट')}</span></div></div>`;
    const banner = `<div class="dk-pilot" role="note"><b>${tr('Pilot', 'प्रायोगिक')}</b> ${tr('Reports are kept only in this browser and are not sent anywhere. Nothing on this page changes any LIBRA score.', 'रिपोर्ट केवल इसी ब्राउज़र में रखी जाती हैं और कहीं भेजी नहीं जातीं। इस पृष्ठ की कोई भी बात किसी LIBRA अंक को नहीं बदलती।')}</div>`;
    const body = { report: () => reportTab(lib), track: () => trackTab(lib), resp: respTab, plan: planTab }[tab]();
    return page(tr('Service desk', 'सेवा डेस्क'), tr('Report a library problem and follow it to the end', 'पुस्तकालय की समस्या दर्ज करें और समाधान तक देखें'),
      tr('Readers mark a problem; the library acknowledges it, works on it and closes it with a note; the reader confirms. What matters is how well the library responds, not how many problems are reported.', 'पाठक समस्या दर्ज करते हैं; पुस्तकालय पावती देता है, उस पर कार्य करता है और टिप्पणी सहित बंद करता है; पाठक पुष्टि करता है। महत्त्व इस बात का है कि पुस्तकालय कितना अच्छा प्रत्युत्तर देता है, न कि कितनी समस्याएँ दर्ज होती हैं।'),
      banner + kp + tl + `<section class="sec dk-sec">${body}</section>`);
  }

  function log(r, s, note) { r.status = s; (r.log = r.log || []).push({ s, at: new Date().toISOString(), note: note || '' }); }
  function rowsOf(A) {
    return [['Report ID', 'LIBRA ID', 'Library', 'Category', 'Description', 'Page', 'Reporter type', 'Reported at', 'Status', 'Acknowledged at', 'In progress at', 'Closed at', 'Closing note', 'Reader confirmed']].concat(A.map(r => {
      const c = (r.log || []).filter(x => x.s === 'closed').pop();
      return [r.id, r.lib, LIB[r.lib] ? LIB[r.lib].name : '', (CAT.find(x => x[0] === r.cat) || CAT[8])[1], r.text, r.url || '', r.who || '', r.at, r.status, at(r, 'ack') || '', at(r, 'progress') || '', c ? c.at : '', c ? c.note : '', r.confirmed == null ? '' : r.confirmed ? 'yes' : 'no'];
    }));
  }
  function wire() {
    const f = $('#dk-form');
    if (f) f.onsubmit = e => {
      e.preventDefault();
      const lib = $('#dk-lib').value, text = $('#dk-text').value.trim(), url = $('#dk-url').value.trim(), cat = (f.querySelector('input[name="dk-cat"]:checked') || {}).value || 'other', msg = $('#dk-msg');
      if (!lib || !LIB[lib]) { msg.textContent = tr('Please choose the library.', 'कृपया पुस्तकालय चुनें।'); $('#dk-lib').focus(); return; }
      if (text.length < 10) { msg.textContent = tr('Please describe the problem in a sentence or two.', 'कृपया समस्या एक-दो वाक्यों में बताइए।'); $('#dk-text').focus(); return; }
      if (url && !/^https?:\/\//i.test(url)) { msg.textContent = tr('The web address should begin with http:// or https://', 'वेब पता http:// या https:// से आरंभ होना चाहिए'); $('#dk-url').focus(); return; }
      const A = load(), now = new Date(), id = 'LD-' + now.toISOString().slice(0, 10).replace(/-/g, '') + '-' + Math.random().toString(36).slice(2, 6).toUpperCase();
      const r = { id, lib, cat, text, url, who: $('#dk-who').value, at: now.toISOString(), status: 'reported', confirmed: null, log: [{ s: 'reported', at: now.toISOString(), note: '' }] };
      A.push(r); save(A);
      location.hash = href('desk', { tab: 'track', lib });
    };
    const fl = $('#dk-flt'); if (fl) fl.onchange = () => { location.hash = href('desk', Object.assign({ tab: 'track' }, fl.value ? { lib: fl.value } : {})); };
    const sw = $('#dk-staff'); if (sw) sw.onchange = () => { try { localStorage.setItem(STAFF, sw.checked ? '1' : '0'); } catch (e) { } render(); };
    $$('.dk-act').forEach(b => b.onclick = () => {
      const A = load(), r = A.find(x => x.id === b.dataset.id); if (!r) return;
      const a = b.dataset.act;
      if (a === 'ack' || a === 'progress') log(r, a);
      else if (a === 'closed') { const n = document.getElementById('dk-n-' + r.id); const note = n ? n.value.trim() : ''; if (!note) { if (n) { n.focus(); n.setAttribute('aria-invalid', 'true'); } const m = $('#dk-msg2'); if (m) m.textContent = tr('Please write the reply or the action taken before closing.', 'बंद करने से पहले उत्तर या की गई कार्रवाई लिखें।'); return; } log(r, 'closed', note); r.confirmed = null; }
      else if (a === 'yes') r.confirmed = true;
      else if (a === 'no') r.confirmed = false;
      else if (a === 'reopen') { log(r, 'reported', tr('Reopened', 'पुनः खोली गई')); r.confirmed = null; }
      save(A); render();
    });
    const about = () => LIBRAExport.aboutOf({ Note: 'Pilot service desk records exported from one browser. They are not LIBRA data and change no score.' });
    const x = $('#dk-x'), c = $('#dk-c'), j = $('#dk-j');
    if (x) x.onclick = () => LIBRAExport.write('xlsx', 'libra_desk_reports', rowsOf(load()), about());
    if (c) c.onclick = () => LIBRAExport.write('csv', 'libra_desk_reports', rowsOf(load()), about());
    if (j) j.onclick = () => { const b = new Blob([JSON.stringify({ format: 'libra_desk_v1', exported: new Date().toISOString(), reports: load() }, null, 1)], { type: 'application/json' }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'libra_desk_reports.json'; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); };
    const im = $('#dk-i'); if (im) im.onchange = () => {
      const file = im.files && im.files[0]; if (!file) return;
      file.text().then(t => {
        const o = JSON.parse(t), inc = (o && Array.isArray(o.reports) ? o.reports : []).filter(r => r && r.id && r.lib && ST[r.status] && r.at);
        const A = load(), ids = new Set(A.map(r => r.id)); let n = 0;
        inc.forEach(r => { if (!ids.has(r.id)) { A.push({ id: String(r.id), lib: String(r.lib), cat: String(r.cat || 'other'), text: String(r.text || '').slice(0, 1000), url: String(r.url || ''), who: String(r.who || ''), at: String(r.at), status: r.status, confirmed: r.confirmed === true ? true : r.confirmed === false ? false : null, log: Array.isArray(r.log) ? r.log.filter(e => e && ST[e.s]).map(e => ({ s: e.s, at: String(e.at), note: String(e.note || '').slice(0, 300) })) : [] }); n++; } });
        save(A); render(); setTimeout(() => { const m = $('#dk-msg2'); if (m) m.textContent = tr(`${n} reports imported.`, `${n} रिपोर्ट आयात की गईं।`); }, 50);
      }).catch(() => { const m = $('#dk-msg2'); if (m) m.textContent = tr('That file could not be read.', 'वह फ़ाइल पढ़ी नहीं जा सकी।'); });
    };
    const cl = $('#dk-clear'); if (cl) cl.onclick = () => { if (confirm(tr('Delete all reports saved in this browser?', 'इस ब्राउज़र में सहेजी गई सभी रिपोर्ट हटाएँ?'))) { save([]); render(); } };
  }
  ROUTES.desk = [() => view(), () => wire(), 'Service desk'];
  ALIAS['service-desk'] = 'desk'; ALIAS.report = 'desk';
  window.LIBRADesk = { stats, load, CAT };
})();
