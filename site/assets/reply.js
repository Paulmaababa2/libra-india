/* LIBRA India right of reply.
   A library may point to public pages that show services the reading did not find,
   or record a statement of disagreement. The request is prepared in the browser and
   downloaded; nothing is sent to a server. Accepted evidence is applied at the next
   capture under the same text rules for every library, and every change is logged. */
(function () {
  'use strict';
  // Submission address for requests. Left empty until the editorial contact is confirmed.
  const REPLY_TO = '';
  const RPK = 'libra-reply-v1';
  const store = () => { try { return JSON.parse(localStorage.getItem(RPK) || '{}'); } catch (e) { return {}; } };
  const save = s => { try { localStorage.setItem(RPK, JSON.stringify(s)); } catch (e) { } };
  const blank = () => ({ items: {}, statement: '', name: '', role: '', email: '', page: '', preview: null });
  const getRec = key => Object.assign(blank(), store()[key] || {});
  const putRec = (key, r) => { const s = store(); s[key] = r; save(s); };

  // score from a set of marks, by the published formula (all dimensions apply to academic libraries)
  function scoreOf(marks) {
    const core = D.core, mods = D.modules.Academic;
    const W = core.reduce((a, d) => a + d.weight, 0);
    const CSI = core.reduce((a, d) => a + d.weight * 100 * d.items.reduce((s, i) => s + (marks[i.id] ? 1 : 0), 0) / d.items.length, 0) / W;
    const TMI = 100 * mods.reduce((s, i) => s + (marks[i.id] ? 1 : 0), 0) / mods.length;
    return Math.round((0.75 * CSI + 0.25 * TMI) * 10 + 1e-9) / 10;
  }
  const rankOf = (L, T) => 1 + D.libraries.filter(x => x.type === L.type && x.key !== L.key && x.TSC > T).length;
  const allItems = () => D.core.flatMap(d => d.items.map(i => Object.assign({ dim: d.id }, i))).concat(D.modules.Academic.map(i => Object.assign({ dim: 'Academic module' }, i)));

  function viewReply() {
    const key = QS().get('lib') || '', L = LIB[key], R = REG[key];
    const scored = D.libraries.slice().sort((a, b) => (a.short || a.name).localeCompare(b.short || b.name));
    const other = D.register.filter(r => !LIB[r.id]).sort((a, b) => a.name.localeCompare(b.name));
    const sel = `<label for="rp-lib"><b>${tr('Library', 'पुस्तकालय')}</b></label><select id="rp-lib"><option value="">${tr('Choose a library…', 'पुस्तकालय चुनें…')}</option><optgroup label="${tr('Scored libraries', 'अंकित पुस्तकालय')}">${scored.map(l => `<option value="${l.key}"${l.key === key ? ' selected' : ''}>${esc(l.short || l.name)}</option>`).join('')}</optgroup><optgroup label="${tr('Listed but not scored', 'सूचीबद्ध पर अनंकित')}">${other.map(r => `<option value="${r.id}"${r.id === key ? ' selected' : ''}>${esc(r.name)}</option>`).join('')}</optgroup></select>`;
    const how = `<article class="card card--paper"><h2 style="margin-top:0">${tr('How a reply is handled', 'उत्तर पर कैसे विचार होता है')}</h2><ol class="small"><li>${tr('Each address is opened by hand to confirm that it is a public page of the library or its parent institution.', 'प्रत्येक पता हाथ से खोलकर पुष्टि की जाती है कि यह पुस्तकालय या उसके संस्थान का सार्वजनिक पृष्ठ है।')}</li><li>${tr('The page is read with the same published text rule that is used for every library. A check is credited only if the rule finds it; a request alone never changes a score.', 'पृष्ठ को उसी प्रकाशित पाठ-नियम से पढ़ा जाता है जो प्रत्येक पुस्तकालय पर लागू है। जाँच तभी मिलती है जब नियम उसे पाए; केवल अनुरोध से अंक नहीं बदलता।')}</li><li>${tr('Accepted evidence is applied at the next capture, and the change, the page address and the matching excerpt are published in the change log.', 'स्वीकृत प्रमाण अगले संग्रह में लागू होता है, और परिवर्तन, पृष्ठ पता तथा मिलान अंश परिवर्तन-लॉग में प्रकाशित होते हैं।')}</li><li>${tr('A statement of disagreement is published with the library profile if the library agrees, whether or not the score changes.', 'असहमति का कथन, पुस्तकालय की सहमति होने पर, प्रोफ़ाइल के साथ प्रकाशित होता है, अंक बदले या न बदले।')}</li></ol><p class="tiny muted">${tr('A score records what the library publishes on its website. It does not measure the skill, experience or innovation of the library staff.', 'अंक वही दर्शाता है जो पुस्तकालय अपनी वेबसाइट पर प्रकाशित करता है। यह कर्मियों के कौशल, अनुभव या नवाचार को नहीं मापता।')}</p></article>`;
    let body;
    if (!key || (!L && !R)) body = `<div class="grid split" style="margin-top:16px"><div class="card form">${sel}<p class="small muted" style="margin-top:10px">${tr('Choose your library to see the checks that were not found and to prepare a request.', 'जो जाँचें नहीं मिलीं उन्हें देखने और अनुरोध तैयार करने हेतु अपना पुस्तकालय चुनें।')}</p></div>${how}</div>`;
    else if (!L) {
      const r = getRec(key);
      body = `<div class="grid split" style="margin-top:16px"><div class="card form">${sel}<h2>${esc(R.name)}</h2><p class="small">${tr('Not scored', 'अनंकित')}: ${esc(R.status || '')}. ${tr('Give the address of the central library page so that it can be read at the next capture.', 'केंद्रीय पुस्तकालय पृष्ठ का पता दें ताकि अगले संग्रह में उसे पढ़ा जा सके।')}</p><label for="rp-page">${tr('Library page address', 'पुस्तकालय पृष्ठ का पता')}</label><input id="rp-page" type="url" inputmode="url" value="${esc(r.page)}" placeholder="https://">${contactHtml(r)}${actions()}</div>${how}</div>`;
    } else {
      const r = getRec(key);
      const miss = allItems().filter(i => !L.marks[i.id]);
      const pv = r.preview;
      const proj = pv ? Object.assign({}, L.marks, pv.found) : null;
      const projScore = proj ? scoreOf(proj) : null;
      const rows = miss.map(i => { const v = r.items[i.id] || {}; const f = pv && pv.found[i.id]; return `<li class="rp-item"><input type="checkbox" id="rp-c-${i.id}" data-rp="${i.id}"${v.on ? ' checked' : ''}><div style="flex:1"><label for="rp-c-${i.id}"><b>${esc(il(ITEM[i.id] || i))}</b> <span class="tiny muted">${i.id} · ${esc(i.dim)}</span></label>${f ? ` <span class="mk mk--y" title="${tr('Found by the rule on the page given', 'दिए पृष्ठ पर नियम से मिला')}">✓</span> <span class="tiny">${tr('found on the page given', 'दिए पृष्ठ पर मिला')}</span>` : ''}<div class="rp-fields"${v.on ? '' : ' hidden'}><label for="rp-u-${i.id}" class="tiny">${tr('Public page that shows this service', 'यह सेवा दर्शाने वाला सार्वजनिक पृष्ठ')}</label><input id="rp-u-${i.id}" data-rpu="${i.id}" type="url" inputmode="url" value="${esc(v.url || '')}" placeholder="https://"><label for="rp-n-${i.id}" class="tiny">${tr('Note (optional)', 'टिप्पणी (वैकल्पिक)')}</label><input id="rp-n-${i.id}" data-rpn="${i.id}" value="${esc(v.note || '')}"></div></div></li>`; }).join('');
      const nOn = Object.values(r.items).filter(v => v.on).length;
      body = `<div class="grid split" style="margin-top:16px"><div><div class="card form">${sel}<h2>${esc(L.short || L.name)}</h2><p class="small">${tr('Current score', 'वर्तमान अंक')} <b>${fmt(L.TSC)}</b> · ${band(L.band)} · #${L.rank} ${tr('of', '/')} ${L.n} ${groupName(L.type)}. ${tr('Pages read', 'पढ़े गए पृष्ठ')}: ${(L.pages_read || [L.url]).length}. <a href="${href('library/' + L.key, { tab: 'pages' })}">${tr('See the pages read', 'पढ़े गए पृष्ठ देखें')}</a></p></div>
        <div class="card" style="margin-top:14px"><h2 style="margin-top:0">${tr('Checks not found', 'जो जाँचें नहीं मिलीं')} <span class="tiny muted">(${miss.length})</span></h2><p class="small muted">${tr('Tick a check only if the library provides the service and a public page says so. Give the address of that page.', 'जाँच तभी चुनें जब पुस्तकालय यह सेवा देता हो और कोई सार्वजनिक पृष्ठ यह बताता हो। उस पृष्ठ का पता दें।')}</p><ul class="ev rp-list">${rows}</ul>
        <p><button class="btn" id="rp-preview" type="button"${nOn ? '' : ' disabled'}>${tr('Read the pages given now', 'दिए गए पृष्ठ अभी पढ़ें')}</button> <span class="small muted" id="rp-pmsg" aria-live="polite">${pv ? tr(`Read on ${pv.when}: ${Object.keys(pv.found).length} of the ticked checks found by the rule.`, `${pv.when} को पढ़ा गया: चुनी गई जाँचों में से ${Object.keys(pv.found).length} नियम से मिलीं।`) : ''}</span></p>
        ${pv ? `<div class="note"><b>${tr('Projected score if accepted', 'स्वीकृत होने पर अनुमानित अंक')}: ${fmt(projScore)}</b> (${tr('now', 'अभी')} ${fmt(L.TSC)}) · #${rankOf(L, projScore)} ${tr('of', '/')} ${L.n}. ${tr('Provisional: the pages must still be confirmed by hand as the library\'s own public pages.', 'अनंतिम: पृष्ठों की पुष्टि हाथ से पुस्तकालय के अपने सार्वजनिक पृष्ठों के रूप में होनी शेष है।')}</div>` : ''}</div>
        <div class="card form" style="margin-top:14px"><label for="rp-st"><b>${tr('Statement of disagreement (optional)', 'असहमति का कथन (वैकल्पिक)')}</b></label><textarea id="rp-st" rows="4" maxlength="2000">${esc(r.statement)}</textarea><p class="tiny muted">${tr('Up to 2,000 characters. State what the reading missed or misread, with page addresses where possible.', 'अधिकतम 2,000 अक्षर। पाठ में क्या छूटा या गलत पढ़ा गया, यथासंभव पृष्ठ पतों सहित बताएँ।')}</p>${contactHtml(r)}${actions()}</div></div>${how}</div>`;
    }
    return page(tr('Right of reply', 'उत्तर का अधिकार'), tr('Submit evidence or a reply', 'प्रमाण या उत्तर प्रस्तुत करें'), tr('A library that provides a service the reading did not find can point to the public page that shows it, or record its disagreement. The same rule is applied to every library, so a score can rise only through evidence that anyone can open.', 'जो पुस्तकालय ऐसी सेवा देता है जो पाठ में नहीं मिली, वह उसे दर्शाने वाला सार्वजनिक पृष्ठ बता सकता है या अपनी असहमति दर्ज कर सकता है। प्रत्येक पुस्तकालय पर एक ही नियम लागू है, अतः अंक केवल ऐसे प्रमाण से बढ़ सकता है जिसे कोई भी खोल सके।'), body);
  }
  function contactHtml(r) {
    return `<fieldset style="border:0;padding:0;margin:14px 0 0"><legend class="small"><b>${tr('Contact for this request', 'इस अनुरोध हेतु संपर्क')}</b></legend><label for="rp-name">${tr('Name', 'नाम')}</label><input id="rp-name" autocomplete="name" value="${esc(r.name)}"><label for="rp-role">${tr('Designation', 'पदनाम')}</label><input id="rp-role" autocomplete="organization-title" value="${esc(r.role)}"><label for="rp-email">${tr('Official e-mail', 'आधिकारिक ई-मेल')}</label><input id="rp-email" type="email" autocomplete="email" value="${esc(r.email)}"></fieldset>`;
  }
  function actions() {
    const where = REPLY_TO ? `${tr('Send the downloaded file to', 'डाउनलोड की गई फ़ाइल भेजें')} <a href="mailto:${esc(REPLY_TO)}">${esc(REPLY_TO)}</a>.` : tr('The address for sending requests will be published on this page. Keep the downloaded file until then.', 'अनुरोध भेजने का पता इसी पृष्ठ पर प्रकाशित होगा। तब तक डाउनलोड की गई फ़ाइल सुरक्षित रखें।');
    return `<p style="margin-top:14px"><button class="btn btn--pri" id="rp-json" type="button">${tr('Download request (JSON)', 'अनुरोध डाउनलोड करें (JSON)')}</button> <button class="btn" id="rp-csv" type="button">${tr('Download (CSV)', 'डाउनलोड (CSV)')}</button> <button class="btn" id="rp-copy" type="button">${tr('Copy as text', 'पाठ के रूप में कॉपी करें')}</button></p><p class="small muted" id="rp-msg" aria-live="polite"></p><p class="tiny muted">${where} ${tr('Nothing is sent from this page; the form is kept only in this browser.', 'इस पृष्ठ से कुछ नहीं भेजा जाता; प्रपत्र केवल इसी ब्राउज़र में रहता है।')}</p>`;
  }
  function request(key) {
    const L = LIB[key], R = REG[key] || {}, r = getRec(key);
    const ev = Object.entries(r.items).filter(([, v]) => v.on).map(([id, v]) => ({ check: id, label: (ITEM[id] || {}).label || id, page: v.url || '', note: v.note || '', found_by_rule_in_browser: r.preview ? !!r.preview.found[id] : null }));
    return { request: 'LIBRA India right of reply', release: D.framework.version, prepared: new Date().toISOString().slice(0, 16).replace('T', ' ') + ' UTC',
      library: { key, institution: L ? L.name : R.name, library: L ? L.library : '', state: L ? L.state : R.state, peer_group: L ? L.type : R.type, page_read: L ? L.url : (R.library_url || '') },
      current: L ? { score: L.TSC, band: L.band, place: L.rank, of: L.n } : { status: R.status || 'Not scored' },
      library_page_offered: L ? undefined : r.page, evidence: ev, statement_of_disagreement: r.statement || '',
      projected_if_accepted: L && r.preview ? { score: scoreOf(Object.assign({}, L.marks, r.preview.found)), place: rankOf(L, scoreOf(Object.assign({}, L.marks, r.preview.found))) } : null,
      contact: { name: r.name, designation: r.role, email: r.email } };
  }
  function asText(q) {
    const lines = [`LIBRA India right of reply (release ${q.release}), prepared ${q.prepared}`, `Library: ${q.library.institution}${q.library.library ? ' (' + q.library.library + ')' : ''}, ${q.library.state || ''}`, q.current.score != null ? `Current score ${q.current.score}, ${q.current.band}, place ${q.current.place} of ${q.current.of}` : `Status: ${q.current.status}`];
    if (q.library_page_offered) lines.push(`Library page offered: ${q.library_page_offered}`);
    q.evidence.forEach(e => lines.push(`- ${e.check} ${e.label}: ${e.page}${e.note ? ' (' + e.note + ')' : ''}`));
    if (q.statement_of_disagreement) lines.push('Statement: ' + q.statement_of_disagreement);
    lines.push(`Contact: ${q.contact.name || ''}, ${q.contact.designation || ''}, ${q.contact.email || ''}`);
    return lines.join('\n');
  }
  function wireReply() {
    const s = $('#rp-lib'); if (!s) return; const key = QS().get('lib') || '';
    s.onchange = () => { location.hash = '#/reply' + (s.value ? '?lib=' + encodeURIComponent(s.value) : ''); };
    if (!key || (!LIB[key] && !REG[key])) return;
    const upd = f => { const r = getRec(key); f(r); putRec(key, r); };
    $$('[data-rp]').forEach(c => c.onchange = () => { const id = c.dataset.rp; upd(r => { r.items[id] = Object.assign(r.items[id] || {}, { on: c.checked }); }); const fl = c.parentElement.querySelector('.rp-fields'); fl.hidden = !c.checked; const pb = $('#rp-preview'); if (pb) pb.disabled = !Object.values(getRec(key).items).some(v => v.on); if (c.checked) $('#rp-u-' + id).focus(); });
    $$('[data-rpu]').forEach(x => x.onchange = () => upd(r => { r.items[x.dataset.rpu] = Object.assign(r.items[x.dataset.rpu] || {}, { url: x.value.trim() }); }));
    $$('[data-rpn]').forEach(x => x.onchange = () => upd(r => { r.items[x.dataset.rpn] = Object.assign(r.items[x.dataset.rpn] || {}, { note: x.value.trim() }); }));
    [['#rp-st', 'statement'], ['#rp-name', 'name'], ['#rp-role', 'role'], ['#rp-email', 'email'], ['#rp-page', 'page']].forEach(([id, k]) => { const x = $(id); if (x) x.onchange = () => upd(r => { r[k] = x.value.trim(); }); });
    const msg = t => { const m = $('#rp-msg'); if (m) m.textContent = t; };
    const valid = () => { const r = getRec(key); const bad = Object.entries(r.items).filter(([, v]) => v.on && !/^https?:\/\/\S+\.\S+/.test(v.url || '')); if (bad.length) { msg(tr('Give a full web address for every ticked check: ', 'प्रत्येक चुनी गई जाँच हेतु पूरा वेब पता दें: ') + bad.map(b => b[0]).join(', ')); return false; } if (r.email && !/^\S+@\S+\.\S+$/.test(r.email)) { msg(tr('Please check the e-mail address.', 'कृपया ई-मेल पता जाँचें।')); return false; } return true; };
    const fn = ext => 'libra_india_reply_' + key + '.' + ext;
    $('#rp-json').onclick = () => { if (!valid()) return; const b = new Blob([JSON.stringify(request(key), null, 2)], { type: 'application/json' }); const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = fn('json'); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 2000); msg(tr('Request file downloaded.', 'अनुरोध फ़ाइल डाउनलोड हुई।')); };
    $('#rp-csv').onclick = () => { if (!valid()) return; const q = request(key); download(fn('csv'), [['Library key', 'Institution', 'Check', 'Label', 'Public page', 'Note', 'Found by the rule in the browser', 'Statement of disagreement', 'Contact name', 'Designation', 'E-mail', 'Prepared', 'Release'], ...(q.evidence.length ? q.evidence : [{ check: '', label: '', page: q.library_page_offered || '', note: '', found_by_rule_in_browser: null }]).map(e => [key, q.library.institution, e.check, e.label, e.page, e.note, e.found_by_rule_in_browser == null ? '' : e.found_by_rule_in_browser ? 'yes' : 'no', q.statement_of_disagreement, q.contact.name, q.contact.designation, q.contact.email, q.prepared, q.release])]); msg(tr('CSV downloaded.', 'CSV डाउनलोड हुई।')); };
    $('#rp-copy').onclick = async () => { if (!valid()) return; const t = asText(request(key)); try { await navigator.clipboard.writeText(t); msg(tr('Copied.', 'कॉपी हुआ।')); } catch (e) { msg(t); } };
    const pb = $('#rp-preview');
    if (pb) pb.onclick = async () => {
      if (!valid()) return; const r = getRec(key); const on = Object.entries(r.items).filter(([, v]) => v.on && v.url);
      const urls = [...new Set(on.map(([, v]) => v.url))].slice(0, 10); const pm = $('#rp-pmsg'); pb.disabled = true; const found = {}, fail = [];
      for (const [i, u] of urls.entries()) {
        pm.textContent = tr(`Reading page ${i + 1} of ${urls.length}…`, `पृष्ठ ${i + 1}/${urls.length} पढ़ा जा रहा है…`);
        try { const m = LIBRAMeasure.measure(await LIBRAMeasure.fetchText(u), FWO(), 'Academic'); on.filter(([, v]) => v.url === u).forEach(([id]) => { if (m.marks[id]) found[id] = 1; }); }
        catch (e) { fail.push(u); }
      }
      upd(x => { x.preview = { when: new Date().toISOString().slice(0, 16).replace('T', ' ') + ' UTC', found, failed: fail }; });
      render(false);
      if (fail.length) { const p = $('#rp-pmsg'); if (p) p.textContent += ' ' + tr(`${fail.length} page(s) could not be read from this browser; they will be read at the next capture.`, `${fail.length} पृष्ठ इस ब्राउज़र से नहीं पढ़े जा सके; अगले संग्रह में पढ़े जाएँगे।`); }
    };
  }
  ROUTES.reply = [() => viewReply(), () => wireReply(), 'Right of reply'];
  ALIAS.contest = 'reply'; ALIAS.oppose = 'reply'; ALIAS.appeal = 'reply'; ALIAS.evidence = 'reply';
  window.LIBRAReply = { scoreOf, rankOf };
})();
