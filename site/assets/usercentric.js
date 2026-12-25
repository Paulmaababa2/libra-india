/* LIBRA India release 4.3: staff and user-centric record.
   Groups the published checks into the chain the ranking follows: the people who run the library,
   what they build, and what users meet. Status comes only from the published marks; points come from
   the published formula. Staff qualifications are taken as given under the recruitment rules and are
   never suggested. A library may declare on its own device that it has or maintains a practice; the
   declaration goes into its right-of-reply request and is not scored until a public page confirms it. */
(function () {
  'use strict';
  const RPK = 'libra-reply-v1';
  const store = () => { try { return JSON.parse(localStorage.getItem(RPK) || '{}'); } catch (e) { return {}; } };
  const save = s => { try { localStorage.setItem(RPK, JSON.stringify(s)); } catch (e) { } };
  const declared = (key, id) => { const r = store()[key]; return !!(r && r.items && r.items[id] && r.items[id].on); };
  function declare(key, id, on) {
    const s = store(); const r = s[key] || { items: {}, statement: '', name: '', role: '', email: '', page: '', preview: null };
    r.items = r.items || {};
    if (on) r.items[id] = Object.assign({ url: '', note: '' }, r.items[id] || {}, { on: true, declared: true });
    else if (r.items[id]) r.items[id].on = false;
    s[key] = r; save(s);
  }

  // Checks that are never put forward as suggestions. They stay in the published 4.0 rule so that scores
  // remain comparable; they are simply not presented as something a library ought to do.
  const NOSUG_FIXED = { S3: 1, S6: 1 };
  const SOCIAL = ['M1', 'M2', 'M3', 'M4', 'M5', 'M6'];
  function notSuggested(L, id) {
    if (NOSUG_FIXED[id]) return true;
    if (SOCIAL.includes(id) && L) {
      // one active channel is enough; extra platforms are not suggested
      if (SOCIAL.some(s => L.marks[s])) return true;
      return id !== SOCIAL[0];
    }
    return false;
  }

  const t = (en, hi) => ({ en, hi });
  const T = o => LANG === 'hi' ? o.hi : o.en;
  const AREAS = [
    { stage: 0, id: 'qual', checks: [], given: true,
      name: t('Qualified staff, recruited under the rules', 'नियमानुसार भर्ती योग्य कर्मी'),
      why: t('Library posts in central and state government institutions are filled under UGC, AICTE or institutional recruitment rules, which already fix the qualifications. LIBRA India takes this compliance as given and never asks a library to publish degrees. What the ranking looks for is what qualified staff go on to do. The published 4.0 rule still holds one staff-qualification check (S3) so that scores stay comparable; it is not suggested to any library and will be reviewed at the next edition.', 'केंद्र एवं राज्य सरकारी संस्थानों में पुस्तकालय पद UGC, AICTE या संस्थागत भर्ती नियमों के अंतर्गत भरे जाते हैं, जो योग्यता पहले से तय करते हैं। LIBRA India इस अनुपालन को स्वीकार्य मानता है और किसी पुस्तकालय से डिग्रियाँ प्रकाशित करने को नहीं कहता। रैंकिंग यह देखती है कि योग्य कर्मी आगे क्या करते हैं। प्रकाशित 4.0 नियम में अंकों की तुलनीयता हेतु एक कर्मी-योग्यता जाँच (S3) अभी बनी है; यह किसी पुस्तकालय को सुझाई नहीं जाती और अगले संस्करण में इसकी समीक्षा होगी।') },
    { stage: 0, id: 'lead', checks: ['S1', 'Q1', 'Q2', 'M10'],
      name: t('Leadership steps', 'नेतृत्व के कदम'),
      why: t('A named librarian, a library committee or annual report, published service standards and work with professional associations show that someone owns the service and answers for it.', 'नामित पुस्तकालयाध्यक्ष, पुस्तकालय समिति या वार्षिक रिपोर्ट, प्रकाशित सेवा मानक और व्यावसायिक संघों से जुड़ाव दिखाते हैं कि सेवा का उत्तरदायित्व किसी के पास है।') },
    { stage: 0, id: 'learn', checks: ['S5'],
      name: t('Training, deputation, cross exposure and new learning for staff', 'कर्मियों हेतु प्रशिक्षण, प्रतिनियुक्ति, अन्य संस्थानों का अनुभव और नई सीख'),
      why: t('Courses attended, deputation to other libraries, visits, refresher programmes and papers presented keep skills current. This is the check that links staff to better service.', 'पाठ्यक्रम, अन्य पुस्तकालयों में प्रतिनियुक्ति, अध्ययन भ्रमण, पुनश्चर्या कार्यक्रम और प्रस्तुत शोध-पत्र कौशल को अद्यतन रखते हैं। यही जाँच कर्मियों को बेहतर सेवा से जोड़ती है।') },
    { stage: 1, id: 'prog', checks: ['M9'],
      name: t('Staff development programmes conducted by the library', 'पुस्तकालय द्वारा आयोजित कर्मी विकास कार्यक्रम'),
      why: t('Conferences, seminars, workshops and development programmes organised or hosted by the library show that its staff also train others.', 'पुस्तकालय द्वारा आयोजित सम्मेलन, संगोष्ठी, कार्यशाला और विकास कार्यक्रम दिखाते हैं कि उसके कर्मी दूसरों को भी प्रशिक्षित करते हैं।') },
    { stage: 1, id: 'innov', checks: ['I1', 'I2', 'I4', 'I5', 'I6'],
      name: t('Innovation and development projects', 'नवाचार एवं विकास परियोजनाएँ'),
      why: t('Digitisation, a mobile catalogue, a virtual enquiry service, guidance on new research tools and a learning commons or makerspace are projects users can actually use. Their stage is shown in the Innovation tab.', 'डिजिटलीकरण, मोबाइल कैटलॉग, आभासी पूछताछ सेवा, नए शोध उपकरणों पर मार्गदर्शन तथा लर्निंग कॉमन्स या मेकरस्पेस ऐसी परियोजनाएँ हैं जिनका उपयोगकर्ता वास्तव में लाभ लेते हैं। इनका चरण नवाचार टैब में दिखाया गया है।') },
    { stage: 1, id: 'coll', checks: ['M8', 'A5', 'U2', 'AC2'],
      name: t('New library collections', 'नए पुस्तकालय संग्रह'),
      why: t('A new arrivals list, an e-books page, a route for users to suggest titles and national subscriptions (ONOS or N-LIST) show a collection that keeps growing with its users.', 'नई पुस्तकों की सूची, ई-पुस्तक पृष्ठ, उपयोगकर्ताओं द्वारा शीर्षक सुझाने का मार्ग और राष्ट्रीय सदस्यताएँ (ONOS या N-LIST) दिखाती हैं कि संग्रह उपयोगकर्ताओं के साथ बढ़ रहा है।') },
    { stage: 2, id: 'meet', checks: ['E1', 'L1', 'L2', 'L3', 'L4', 'U4'],
      name: t('User meet and user interaction', 'उपयोगकर्ता बैठक एवं संवाद'),
      why: t('User meets, orientation, workshops, events, reading programmes and a way to ask a librarian show direct contact with users, online or offline.', 'उपयोगकर्ता बैठक, अभिविन्यास, कार्यशालाएँ, कार्यक्रम, पठन गतिविधियाँ और पुस्तकालयाध्यक्ष से पूछने की सुविधा उपयोगकर्ताओं से प्रत्यक्ष संपर्क दिखाती हैं, ऑनलाइन या ऑफ़लाइन।') },
    { stage: 2, id: 'fb', checks: ['U6'],
      name: t('User feedback', 'उपयोगकर्ता प्रतिक्रिया'),
      why: t('A feedback form or user survey closes the loop: users say what works, and the library can show what it changed.', 'प्रतिक्रिया प्रपत्र या उपयोगकर्ता सर्वेक्षण चक्र पूरा करता है: उपयोगकर्ता बताते हैं क्या ठीक है, और पुस्तकालय दिखा सकता है कि उसने क्या बदला।') }
  ];
  const STAGES = [t('People who run the library', 'पुस्तकालय चलाने वाले लोग'), t('What the staff build', 'कर्मी क्या निर्मित करते हैं'), t('What users meet', 'उपयोगकर्ता क्या पाते हैं')];

  const itemOf = id => (window.ITEM && ITEM[id]) || D.core.flatMap(d => d.items).concat(D.modules.Academic || []).find(i => i.id === id) || { id, label: id };
  function pts(id) {
    const W = D.core.reduce((a, x) => a + x.weight, 0);
    const d = D.core.find(x => x.items.some(i => i.id === id));
    if (d) return 75 * d.weight / W / d.items.length;
    const mod = D.modules.Academic || [];
    return mod.some(i => i.id === id) ? 25 / mod.length : 0;
  }
  const p2 = v => fmt(Math.floor(v * 100 + 0.5 - 1e-9) / 100, 2);
  const nPeers = id => D.libraries.filter(l => !l.live && l.marks && l.marks[id]).length;
  const nAll = () => D.libraries.filter(l => !l.live).length;
  const areaPts = a => a.checks.reduce((s, id) => s + pts(id), 0);
  const ucTotal = () => AREAS.reduce((s, a) => s + areaPts(a), 0);

  function excerpt(L, id) {
    const ev = L.evidence || {}; const k = Object.keys(ev).find(x => x.split(':')[1] === id);
    return k ? String(ev[k]).replace(/\s+/g, ' ').slice(0, 160) : '';
  }

  function checkRow(L, id) {
    const it = itemOf(id), on = !!L.marks[id], dec = !on && declared(L.key, id);
    const st = on ? `<span class="uc-st uc-st--done">${tr('Done', 'पूर्ण')}</span>`
      : dec ? `<span class="uc-st uc-st--dec">${tr('Declared by the library', 'पुस्तकालय द्वारा घोषित')}</span>`
        : `<span class="uc-st uc-st--open">${tr('Not seen on the pages read', 'पढ़े गए पृष्ठों पर नहीं दिखा')}</span>`;
    const ex = on ? excerpt(L, id) : '';
    const act = on ? (ex ? `<p class="tiny muted uc-ex">${tr('Seen', 'दिखा')}: "${esc(ex)}" <a href="${href('library/' + L.key, { tab: 'evidence' })}">${tr('evidence', 'प्रमाण')}</a></p>` : '')
      : `<p class="tiny">${dec ? tr('Recorded on this device and added to the right-of-reply request. It is not scored until a public page shows it.', 'इस उपकरण पर दर्ज और उत्तर-अधिकार अनुरोध में जोड़ा गया। सार्वजनिक पृष्ठ पर दिखने तक इसके अंक नहीं जुड़ते।') + ` <a href="${href('reply', { lib: L.key })}">${tr('Add the page link', 'पृष्ठ लिंक जोड़ें')}</a>` : tr('Not finding it on the website does not mean the library lacks it.', 'वेबसाइट पर न मिलने का अर्थ यह नहीं कि पुस्तकालय में यह नहीं है।')}</p>
        <button type="button" class="btn btn--sm uc-dec" data-uc-dec="${esc(id)}" aria-pressed="${dec ? 'true' : 'false'}">${dec ? tr('Withdraw declaration', 'घोषणा वापस लें') : tr('We have or maintain this', 'यह हमारे पास है या हम इसे बनाए रखते हैं')}</button>`;
    return `<li class="uc-ck${on ? ' is-done' : ''}"><span class="uc-ic" aria-hidden="true">${on ? '&#10003;' : dec ? '&#9998;' : '&#9675;'}</span><div class="uc-ck__b"><div class="uc-ck__h"><b>${esc(il(it))}</b> <span class="tiny muted">${esc(id)} · ${p2(pts(id))} ${tr('points', 'अंक')}</span> ${st}</div>${act}</div></li>`;
  }

  function areaCard(L, a) {
    if (a.given) return `<article class="uc-area uc-area--given"><h4>${esc(T(a.name))} <span class="uc-st uc-st--given">${tr('Taken as given', 'स्वीकार्य माना गया')}</span></h4><p class="small">${esc(T(a.why))}</p></article>`;
    const done = a.checks.filter(id => L.marks[id]).length;
    const s = done === a.checks.length ? tr('Followed', 'पालन किया गया') : done ? tr(`Partly seen (${done} of ${a.checks.length})`, `आंशिक (${a.checks.length} में से ${done})`) : tr('Not seen yet', 'अभी नहीं दिखा');
    const cls = done === a.checks.length ? 'done' : done ? 'part' : 'open';
    return `<article class="uc-area"><h4>${esc(T(a.name))} <span class="uc-st uc-st--${cls}">${s}</span></h4><p class="small muted">${esc(T(a.why))}</p><ul class="uc-cks">${a.checks.map(id => checkRow(L, id)).join('')}</ul></article>`;
  }

  function logic(L) {
    const tot = ucTotal();
    const got = L ? AREAS.reduce((s, a) => s + a.checks.filter(id => L.marks[id]).reduce((x, id) => x + pts(id), 0), 0) : null;
    return `<div class="uc-chain" role="list">${STAGES.map((s, i) => `<div class="uc-step" role="listitem"><span class="uc-step__n">${i + 1}</span><b>${esc(T(s))}</b><span class="tiny">${AREAS.filter(a => a.stage === i).map(a => esc(T(a.name))).join(' · ')}</span></div>`).join('<span class="uc-arrow" aria-hidden="true">&#8594;</span>')}</div>
      <p class="small">${tr(`The ranking reads this chain from the outcome backwards. Qualified people are the starting point, so the ranking does not ask for qualifications to be published and never suggests it. What earns points is the evidence that staff keep learning, lead, build services and stay in touch with users. These ${AREAS.reduce((s, a) => s + a.checks.length, 0)} checks carry ${p2(tot)} of the 100 points in the published rule.`, `रैंकिंग इस श्रृंखला को परिणाम से पीछे की ओर पढ़ती है। योग्य कर्मी प्रारंभिक आधार हैं, इसलिए रैंकिंग योग्यताएँ प्रकाशित करने को न कहती है न सुझाती है। अंक उस प्रमाण से मिलते हैं कि कर्मी सीखते रहते हैं, नेतृत्व करते हैं, सेवाएँ बनाते हैं और उपयोगकर्ताओं से जुड़े रहते हैं। ये ${AREAS.reduce((s, a) => s + a.checks.length, 0)} जाँचें प्रकाशित नियम के 100 में से ${p2(tot)} अंक रखती हैं।`)}${L ? ' ' + tr(`${esc(L.short || L.name)} shows ${p2(got)} of them.`, `${esc(L.short || L.name)} इनमें से ${p2(got)} अंक दिखाता है।`) : ''}</p>`;
  }

  function panel(L) {
    const ucIds = AREAS.flatMap(a => a.checks);
    const done = ucIds.filter(id => L.marks[id]).length;
    const fb = L.feedback || {};
    const extra = [fb.suggestion ? tr('a route for users to suggest books', 'पुस्तकें सुझाने का मार्ग') : '', fb.testimonials ? tr('user testimonials', 'उपयोगकर्ता प्रशंसापत्र') : '', fb.survey_results ? tr('published survey results', 'प्रकाशित सर्वेक्षण परिणाम') : ''].filter(Boolean);
    return `<section class="uc" id="uc-root" data-uc="${esc(L.key)}">
      <div class="uc-head"><div><p class="kicker">${tr('Staff and user-centric record', 'कर्मी एवं उपयोगकर्ता-केंद्रित रिकॉर्ड')}</p><h2>${tr('How the ranking reads staff and users', 'रैंकिंग कर्मियों और उपयोगकर्ताओं को कैसे पढ़ती है')}</h2></div><p class="uc-count"><span><b>${done}</b> / ${ucIds.length}</span><span class="tiny">${tr('practices seen', 'प्रथाएँ दिखीं')}</span></p></div>
      ${logic(L)}
      ${STAGES.map((s, i) => `<h3 class="uc-h3"><span class="uc-step__n">${i + 1}</span> ${esc(T(s))}</h3><div class="uc-grid">${AREAS.filter(a => a.stage === i).map(a => areaCard(L, a)).join('')}</div>`).join('')}
      ${extra.length ? `<p class="small">${tr('The feedback reading also found', 'प्रतिक्रिया पठन में यह भी मिला')}: ${extra.join('; ')}.</p>` : ''}
      <div class="note small">${tr('"Done" means a public page or library document read for this ranking shows the practice. "Not seen" is not a finding that it is absent. If the library has or maintains a practice, press "We have or maintain this"; it is added to the right-of-reply request on this device, and nothing is sent. It counts only after a public page confirms it at the next capture, under the same rule for every library.', '"पूर्ण" का अर्थ है कि इस रैंकिंग हेतु पढ़ा गया सार्वजनिक पृष्ठ या पुस्तकालय दस्तावेज़ यह प्रथा दिखाता है। "नहीं दिखा" का अर्थ अनुपस्थिति नहीं है। यदि पुस्तकालय में यह प्रथा है, तो "यह हमारे पास है" दबाएँ; यह इस उपकरण पर उत्तर-अधिकार अनुरोध में जुड़ जाता है, कुछ भेजा नहीं जाता। अगले संग्रहण में सार्वजनिक पृष्ठ से पुष्टि होने पर ही, सभी पुस्तकालयों हेतु एक ही नियम से, इसकी गणना होती है।')} <a href="${href('reply', { lib: L.key })}">${tr('Open the right of reply', 'उत्तर का अधिकार खोलें')}</a></div>
    </section>`;
  }

  function overview() {
    const N = nAll();
    return `${logic(null)}<div class="tblwrap card" style="padding:0" tabindex="0" role="region" aria-label="${tr('Staff and user-centric checks', 'कर्मी एवं उपयोगकर्ता-केंद्रित जाँचें')}"><table class="tbl"><caption class="sr">${tr('Staff and user-centric checks', 'कर्मी एवं उपयोगकर्ता-केंद्रित जाँचें')}</caption><thead><tr><th scope="col">${tr('Area', 'क्षेत्र')}</th><th scope="col">${tr('Checks', 'जाँचें')}</th><th scope="col">${tr('Points', 'अंक')}</th><th scope="col">${tr('Libraries where seen', 'जहाँ दिखा')}</th></tr></thead><tbody>${AREAS.map(a => `<tr><th scope="row">${esc(T(a.name))}</th><td class="small">${a.given ? tr('Not suggested; taken as given', 'सुझाव नहीं; स्वीकार्य माना गया') : a.checks.map(id => esc(id) + ' ' + esc(il(itemOf(id)))).join('<br>')}</td><td class="num">${a.given ? '–' : p2(areaPts(a))}</td><td class="small">${a.given ? '–' : a.checks.map(id => `${esc(id)}: ${nPeers(id)} / ${N}`).join('<br>')}</td></tr>`).join('')}</tbody></table></div>`;
  }

  function wire(L) {
    const root = document.getElementById('uc-root'); if (!root || !L) return;
    root.querySelectorAll('[data-uc-dec]').forEach(b => {
      b.onclick = () => {
        const id = b.dataset.ucDec, on = b.getAttribute('aria-pressed') !== 'true';
        declare(L.key, id, on);
        const li = b.closest('li'); const tmp = document.createElement('ul'); tmp.innerHTML = checkRow(L, id);
        const nl = tmp.firstElementChild; li.replaceWith(nl);
        wire(L); const nb = nl.querySelector('[data-uc-dec]'); if (nb) nb.focus();
      };
    });
  }

  window.LIBRAUC = { panel, wire, overview, logic, notSuggested, declared, declare, AREAS };
})();
