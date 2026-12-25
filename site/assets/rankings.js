/* LIBRA India: India Library Rankings pages and the home-page slideshow.
   Layout follows the familiar pattern of national ranking portals (category tiles,
   a searchable ranking table per category, rank bands, a score card per institution).
   Scores, ranks, bands, colours and the method are unchanged: everything is read from libra.json. */
(function () {
  'use strict';
  const YEAR = '2026';
  const SLUG = { technology: 'Technology institutes', management: 'Management institutes', medical: 'Medical institutes', specialised: 'Specialised institutes', central: 'Central universities', state: 'State universities' };
  const slugOf = g => Object.keys(SLUG).find(k => SLUG[k] === g) || '';
  const ICON = {
    technology: '<path d="M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7Z"/><path d="M19.4 13.5a7.6 7.6 0 0 0 0-3l2-1.6-2-3.4-2.4.9a7.5 7.5 0 0 0-2.6-1.5L14 2.4h-4l-.4 2.5A7.5 7.5 0 0 0 7 6.4l-2.4-.9-2 3.4 2 1.6a7.6 7.6 0 0 0 0 3l-2 1.6 2 3.4 2.4-.9a7.5 7.5 0 0 0 2.6 1.5l.4 2.5h4l.4-2.5a7.5 7.5 0 0 0 2.6-1.5l2.4.9 2-3.4-2-1.6Z"/>',
    management: '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M7 16l3-3 2.5 2L17 11"/>',
    medical: '<circle cx="12" cy="12" r="9"/><path d="M12 7.5v9M7.5 12h9"/>',
    specialised: '<circle cx="12" cy="5" r="2"/><path d="M11 6.8 6 20M13 6.8 18 20M8 15h8"/>',
    central: '<path d="M3 9.5 12 4l9 5.5"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20.5h18"/>',
    state: '<path d="M12 6.5c-2-1.6-5-2-8-1.5v13c3-.5 6-.1 8 1.5 2-1.6 5-2 8-1.5V5c-3-.5-6-.1-8 1.5Z"/><path d="M12 6.5v13"/>'
  };
  const icon = (k, c) => `<svg class="ir-ico" viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[k]}</svg>`;
  const gc = g => GCT[GROUPS.indexOf(g)] || '#1a4480';
  const peers = g => D.libraries.filter(l => l.type === g && !l.live).sort((a, b) => a.rank - b.rank || b.TSC - a.TSC || (a.short || a.name).localeCompare(b.short || b.name));
  const medal = r => r <= 3 ? ` ir-rank--m${r}` : '';
  const nm = l => esc(l.short || l.name);

  // slides: real campus library photographs (Wikimedia Commons, credited in the footer)
  const SLIDES = [
    { img: 'kgp', en: ['India Library Rankings ' + YEAR], hi: ['भारत पुस्तकालय रैंकिंग ' + YEAR] },
    { img: 'gndu', ids: ['D1', 'D2'] },
    { img: 'uoh', ids: ['D3', 'D4', 'D5'] },
    { img: 'kgp', ids: ['D6', 'D7', 'D8'] },
    { img: 'gndu', ids: ['D9', 'D10', 'D11'] }
  ];
  const slideText = s => s.ids ? s.ids.map(id => { const d = D.core.find(x => x.id === id); return d ? dn(d) : id; }) : (LANG === 'hi' ? s.hi : s.en);
  function slidesHtml() {
    return `<div class="ir-slides" aria-hidden="true">${SLIDES.map((s, i) => `<div class="ir-slide${i === 0 ? ' is-on' : ''}" style="background-image:linear-gradient(100deg,rgba(20,38,69,.94) 0%,rgba(31,58,104,.84) 46%,rgba(26,48,88,.66) 100%),url(assets/img/slides/${s.img}${window.innerWidth < 760 ? '_720' : ''}.webp)"></div>`).join('')}</div>`;
  }
  function captionHtml() {
    return `<div class="ir-cap" aria-live="off"><p class="ir-cap__t" id="ir-cap-t">${slideText(SLIDES[0]).map(esc).join('<br>')}</p><div class="ir-dots" role="group" aria-label="${tr('Slides', 'स्लाइड')}">${SLIDES.map((s, i) => `<button type="button" class="ir-dot" data-slide="${i}" aria-label="${tr('Slide', 'स्लाइड')} ${i + 1}" aria-pressed="${i === 0}">${i + 1}</button>`).join('')}<button type="button" class="ir-dot ir-dot--pp" id="ir-pp" aria-label="${tr('Pause the slideshow', 'स्लाइड-शो रोकें')}" aria-pressed="false">❚❚</button></div></div>`;
  }
  let timer = null, cur = 0, paused = false;
  function show(i) {
    const sl = $$('.ir-slide'); if (!sl.length) return; cur = (i + SLIDES.length) % SLIDES.length;
    sl.forEach((x, k) => x.classList.toggle('is-on', k === cur));
    $$('.ir-dot[data-slide]').forEach((b, k) => b.setAttribute('aria-pressed', String(k === cur)));
    const t = $('#ir-cap-t'); if (t) { t.classList.remove('is-in'); void t.offsetWidth; t.innerHTML = slideText(SLIDES[cur]).map(esc).join('<br>'); t.classList.add('is-in'); }
  }
  function wireSlides() {
    clearInterval(timer); cur = 0;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    paused = reduce;
    $$('.ir-dot[data-slide]').forEach(b => b.onclick = () => { show(+b.dataset.slide); });
    const pp = $('#ir-pp');
    const setPP = () => { if (!pp) return; pp.setAttribute('aria-pressed', String(paused)); pp.textContent = paused ? '▶' : '❚❚'; pp.setAttribute('aria-label', paused ? tr('Play the slideshow', 'स्लाइड-शो चलाएँ') : tr('Pause the slideshow', 'स्लाइड-शो रोकें')); };
    if (pp) pp.onclick = () => { paused = !paused; setPP(); };
    setPP();
    timer = setInterval(() => { if (!paused && document.visibilityState === 'visible' && $('.ir-slide')) show(cur + 1); else if (!$('.ir-slide')) clearInterval(timer); }, 5200);
  }

  function tilesHtml(compact) {
    return `<div class="ir-tiles">${GROUPS.map(g => { const k = slugOf(g), P = peers(g), s = D.type_summary.find(x => x.type === g) || {}; const c = gc(g); return `<a class="ir-tile" href="#/rankings/${k}" style="--gc:${c}"><span class="ir-tile__ico">${icon(k, c)}</span><span class="ir-tile__name">${groupName(g)}</span><span class="ir-tile__n">${P.length} ${tr('ranked', 'रैंक')} · ${s.listed || ''} ${tr('listed', 'सूचीबद्ध')}</span>${compact ? '' : `<span class="ir-tile__top">${P[0] ? `<b>#1</b> ${nm(P[0])} · ${fmt(P[0].TSC)}` : ''}</span>`}</a>`; }).join('')}</div>`;
  }
  const BCOL = { Exemplary: '#00704f', Strong: '#1f5b94', Developing: '#e0a33a', Emerging: '#c5ccd8' };
  function chooseHtml() {
    const BANDS = ['Exemplary', 'Strong', 'Developing', 'Emerging'];
    const all = GROUPS.reduce((n, g) => n + peers(g).length, 0);
    const cap = new Date(D.captured + 'T00:00:00').toLocaleDateString(LANG === 'hi' ? 'hi-IN' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
    const nChecks = D.core.reduce((n, d) => n + d.items.length, 0) + ((D.modules && D.modules.Academic) || []).length;
    const bn = b => LANG === 'hi' ? (BH[b] || b) : b;
    const cards = GROUPS.map((g, i) => {
      const k = slugOf(g), P = peers(g), s = D.type_summary.find(x => x.type === g) || {}, c = gc(g);
      const v = P.map(l => l.TSC).sort((a, b) => a - b), med = v.length ? (v.length % 2 ? v[(v.length - 1) / 2] : (v[v.length / 2 - 1] + v[v.length / 2]) / 2) : null;
      const cnt = BANDS.map(b => [b, P.filter(l => l.band === b).length]).filter(x => x[1]);
      const cov = s.listed ? Math.round(100 * P.length / s.listed) : null;
      const lab = cnt.map(([b, n]) => `${bn(b)} ${n}`).join(', ');
      return `<a class="ir-ch__c" href="#/rankings/${k}" style="--gc:${c}">
        <span class="ir-ch__top"><span class="ir-ch__ico">${icon(k, '#fff')}</span><span class="ir-ch__no" aria-hidden="true">${String(i + 1).padStart(2, '0')}</span></span>
        <span class="ir-ch__body"><span class="ir-ch__name">${groupName(g)}</span>
        <span class="ir-ch__cov"><span>${LANG === 'hi' ? (s.listed ? `आधिकारिक सूची के ${s.listed} में से <b>${P.length}</b> श्रेणीबद्ध` : `<b>${P.length}</b> श्रेणीबद्ध`) : `<b>${P.length}</b> ranked${s.listed ? ` of ${s.listed} on the official list` : ''}`}</span>${cov != null ? `<span class="ir-ch__covbar" aria-hidden="true"><span style="width:${Math.min(100, cov)}%"></span></span>` : ''}</span>
        <span class="ir-ch__bands" role="img" aria-label="${tr('Bands', 'श्रेणियाँ')}: ${esc(lab)}">${cnt.map(([b, n]) => `<span style="flex:${n};background:${BCOL[b]}" title="${esc(bn(b))}: ${n}"></span>`).join('')}</span>
        <span class="ir-ch__leg" aria-hidden="true">${cnt.map(([b, n]) => `<span><i style="background:${BCOL[b]}"></i>${esc(bn(b))} ${n}</span>`).join('')}</span>
        <span class="ir-ch__fig"><span><b>${P[0] ? fmt(P[0].TSC) : '–'}</b>${tr('highest score', 'सर्वोच्च अंक')}</span><span><b>${med == null ? '–' : fmt(med)}</b>${tr('median score', 'माध्यिका अंक')}</span></span>
        ${P[0] ? `<span class="ir-ch__lead"><span class="ir-ch__medal" aria-hidden="true">1</span><span><span class="tiny">${tr('First place', 'प्रथम स्थान')}</span><b>${esc(nm(P[0]))}</b></span></span>` : ''}</span>
        <span class="ir-ch__go">${tr('View the ranking', 'श्रेणीकरण देखें')} <span aria-hidden="true">→</span></span></a>`;
    }).join('');
    return `<section class="ir-ch" aria-labelledby="ir-ch-h"><div class="wrap">
      <div class="ir-ch__head"><div><p class="ir-ch__k">${tr('India Library Rankings', 'भारत पुस्तकालय श्रेणीकरण')} ${YEAR}</p><h2 id="ir-ch-h">${tr('Choose a ranking', 'श्रेणीकरण चुनें')}</h2><p class="ir-ch__lede">${tr('Six peer groups, each ranked only against libraries of its own kind. Choose a group to see every place, band and score, and the evidence behind it.', 'छह सहकर्मी समूह, प्रत्येक केवल अपने प्रकार के पुस्तकालयों के बीच श्रेणीबद्ध। प्रत्येक स्थान, श्रेणी, अंक और उनके पीछे का साक्ष्य देखने हेतु एक समूह चुनें।')}</p></div>
      <dl class="ir-ch__stats"><div><dt>${tr('libraries ranked', 'श्रेणीबद्ध पुस्तकालय')}</dt><dd>${all}</dd></div><div><dt>${tr('peer groups', 'सहकर्मी समूह')}</dt><dd>${GROUPS.length}</dd></div><div><dt>${tr('checks, one rule for all', 'जाँचें, सभी हेतु एक नियम')}</dt><dd>${nChecks}</dd></div><div><dt>${tr('evidence captured', 'साक्ष्य संग्रह तिथि')}</dt><dd class="ir-ch__date">${esc(cap)}</dd></div></dl></div>
      <div class="ir-chs">${cards}</div>
      <div class="ir-ch__foot"><a class="btn btn--amb" href="#/rankings">${tr('Open all rankings', 'सभी श्रेणीकरण खोलें')}</a><a class="ir-ch__ln" href="#/compare">${tr('Compare libraries', 'पुस्तकालयों की तुलना')}</a><a class="ir-ch__ln" href="#/checks">${tr('How the scores are made', 'अंक कैसे बनते हैं')}</a><span class="ir-ch__note">${tr('Scores are comparable only within a peer group.', 'अंकों की तुलना केवल एक सहकर्मी समूह के भीतर ही मान्य है।')}</span></div>
    </div></section>`;
  }
  const DICO = {
    D1: '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>',
    D2: '<path d="M4 19c0-3.3 3.6-6 8-6s8 2.7 8 6"/><circle cx="12" cy="7.5" r="3.5"/>',
    D3: '<path d="M12 3 2 8l10 5 10-5-10-5Z"/><path d="M6 10.5V16c3.5 2.5 8.5 2.5 12 0v-5.5"/>',
    D4: '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3"/><path d="M7.5 14h9"/>',
    D5: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    D6: '<path d="M3 10v4h4l6 4V6L7 10H3Z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/>',
    D7: '<rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    D8: '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    D9: '<circle cx="12" cy="4.5" r="1.8"/><path d="M5 8.5l7 1.5 7-1.5M12 10v5l-3 6M12 15l3 6"/>',
    D10: '<path d="M12 2.5 4 6v6c0 4.6 3.4 8.4 8 9.5 4.6-1.1 8-4.9 8-9.5V6l-8-3.5Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    D11: '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 19c0-3 2.7-5 6-5s6 2 6 5M15 14.5c3 0 5.5 1.6 5.5 4.5"/>',
    MOD: '<path d="M4 20V9l8-5 8 5v11"/><path d="M9 20v-6h6v6M3 20h18"/>'
  };
  const dico = k => `<svg class="ir-dc__ico" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${DICO[k]}</svg>`;
  function contribHtml() {
    const A = D.libraries.filter(l => l.module === 'Academic' && !l.live), N = A.length;
    const avg = id => N ? A.reduce((a, l) => a + (l.dims[id] || 0), 0) / N : 0;
    const prev = id => N ? Math.round(100 * A.filter(l => l.marks[id]).length / N) : 0;
    const di = id => D.core.findIndex(d => d.id === id);
    const STAGE = { D1: tr('Collections and access', 'संग्रह एवं पहुँच'), D2: tr('Services to readers', 'पाठक सेवाएँ'), D3: tr('Learning', 'अधिगम'), D4: tr('Research', 'शोध'), D5: tr('Visibility', 'दृश्यता') };
    const flow = ['D1', 'D2', 'D3', 'D4', 'D5'].map((id, k) => { const d = D.core[di(id)], v = avg(id); return `<li class="ir-cf__s" style="--dc:${CO[di(id)]}"><span class="ir-cf__n" aria-hidden="true">${k + 1}</span><span class="ir-cf__ico">${dico(id)}</span><span class="ir-cf__st">${STAGE[id]}</span><b class="ir-cf__dn">${esc(dn(d))}</b><span class="ir-cf__v"><b>${fmt(v, 0)}</b>/100</span><span class="ir-cf__bar" aria-hidden="true"><span style="width:${v}%"></span></span></li>`; }).join('');
    const TXT = {
      D3: tr('Orientation, tutorials, subject guides, database training and literacy programmes: the library as a place where people learn to find and judge information.', 'अभिविन्यास, ट्यूटोरियल, विषय मार्गदर्शिकाएँ, डेटाबेस प्रशिक्षण और साक्षरता कार्यक्रम: पुस्तकालय एक ऐसा स्थान जहाँ लोग सूचना खोजना और परखना सीखते हैं।'),
      D4: tr('Research integrity, reference management, publishing advice, research data and bibliometrics: the library as a partner in the research cycle.', 'शोध सत्यनिष्ठा, संदर्भ प्रबंधन, प्रकाशन परामर्श, शोध डेटा और ग्रंथमिति: शोध चक्र में सहभागी के रूप में पुस्तकालय।'),
      D5: tr('Repositories, theses, faculty publications, researcher profiles and open-access policy: the library as the keeper and showcase of the campus\'s research.', 'रिपॉज़िटरी, शोध-प्रबंध, संकाय प्रकाशन, शोधकर्ता प्रोफ़ाइल और मुक्त अभिगम नीति: परिसर के शोध के संरक्षक और प्रदर्शक के रूप में पुस्तकालय।')
    };
    const GP = { D3: '#/improve', D4: '#/practice?t=fv', D5: '#/practice?t=os' };
    const C = 2 * Math.PI * 40;
    const cards = ['D3', 'D4', 'D5'].map(id => {
      const i = di(id), d = D.core[i], v = avg(id), full = A.filter(l => (l.dims[id] || 0) >= 99.95).length;
      const top = A.slice().sort((a, b) => (b.dims[id] || 0) - (a.dims[id] || 0) || b.TSC - a.TSC).slice(0, 3);
      return `<article class="ir-cb" style="--dc:${CO[i]}"><header class="ir-cb__top"><span class="ir-cb__ico">${dico(id)}</span><span class="ir-cb__id">${id}</span><span class="ir-cb__w">${tr('weight', 'भार')} ${d.weight}</span></header>
        <div class="ir-cb__body"><h3>${esc(dn(d))}</h3><p class="ir-cb__txt">${TXT[id]}</p>
        <div class="ir-cb__g"><svg class="ir-cb__ring" viewBox="0 0 100 100" role="img" aria-label="${tr(`Average coverage ${fmt(v, 1)} out of 100`, `औसत आवरण 100 में से ${fmt(v, 1)}`)}"><circle cx="50" cy="50" r="40" class="ir-cb__trk"/><circle cx="50" cy="50" r="40" class="ir-cb__arc" stroke-dasharray="${(C * v / 100).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 50 50)"/><text x="50" y="49" text-anchor="middle" class="ir-cb__rv">${fmt(v, 0)}</text><text x="50" y="64" text-anchor="middle" class="ir-cb__rl">/ 100</text></svg>
        <p class="small"><b>${tr('Average evidence coverage', 'औसत साक्ष्य आवरण')}</b><br>${tr(`across ${N} academic libraries. ${full} meet every check in this dimension.`, `${N} शैक्षणिक पुस्तकालयों में। ${full} इस आयाम की प्रत्येक जाँच पूरी करते हैं।`)}</p></div>
        <ul class="ir-cb__items">${d.items.map(it => { const p = prev(it.id); return `<li><a href="#/item/${it.id}"><span>${esc(il(it))}</span><span class="ir-cb__ib" aria-hidden="true"><span style="width:${p}%"></span></span><b>${p}%</b></a></li>`; }).join('')}</ul>
        <div class="ir-cb__lead"><p class="tiny">${tr('Highest in this dimension', 'इस आयाम में सर्वोच्च')}</p><ol>${top.map(l => `<li><a href="#/library/${esc(l.key)}">${esc(l.short || l.name)}</a><span>${fmt(l.dims[id], 0)}</span></li>`).join('')}</ol></div></div>
        <footer class="ir-cb__act"><a href="#/guide">${tr('Criteria', 'मानदंड')}</a><a href="${GP[id]}">${id === 'D3' ? tr('How to improve', 'सुधार कैसे करें') : tr('Good practice', 'उत्तम प्रथा')}</a></footer></article>`;
    }).join('');
    return `<section class="sec ir-cv" aria-labelledby="ir-cv-h"><div class="ir-cv__head"><div><p class="kicker">${tr('A clearer view of library contribution', 'पुस्तकालय के योगदान का स्पष्ट दृष्टिकोण')}</p><h2 id="ir-cv-h">${tr('From collections to research and learning', 'संग्रह से शोध एवं शिक्षण तक')}</h2><p class="muted">${tr(`A library's work runs from the books and databases it holds to the learning and research it makes possible. The figures are average evidence coverage (0 to 100) across ${N} academic libraries.`, `पुस्तकालय का कार्य उसके पास उपलब्ध पुस्तकों और डेटाबेस से लेकर उस अधिगम और शोध तक जाता है जिसे वह संभव बनाता है। आँकड़े ${N} शैक्षणिक पुस्तकालयों में औसत साक्ष्य आवरण (0 से 100) हैं।`)}</p></div><a class="ir-cv__more" href="#/guide">${tr('See the criteria', 'मानदंड देखें')} →</a></div>
      <ol class="ir-cf" aria-label="${tr('From collections to research', 'संग्रह से शोध तक')}">${flow}</ol>
      <div class="ir-cbs">${cards}</div></section>`;
  }
  function paramsHtml() {
    const L = D.libraries.filter(l => !l.live), N = L.length;
    const prev = id => N ? Math.round(100 * L.filter(l => l.marks[id]).length / N) : 0;
    const mean = id => N ? L.reduce((a, l) => a + (l.dims[id] || 0), 0) / N : 0;
    const full = id => L.filter(l => (l.dims[id] || 0) >= 100).length;
    const modItems = D.modules.Academic || [];
    const modMean = N ? L.reduce((a, l) => a + (l.TMI || 0), 0) / N : 0;
    const cs = Math.round(100 * D.framework.core_share), ms = Math.round(100 * D.framework.module_share);
    const strip = `<div class="ir-wt" role="img" aria-label="${tr(`Weights: core dimensions ${cs}% of the score, Academic module ${ms}%`, `भार: कोर आयाम अंक का ${cs}%, शैक्षणिक मॉड्यूल ${ms}%`)}">${D.core.map((d, i) => `<span style="flex:${d.weight * cs / 100};--dc:${CO[i]}" title="${esc(d.id + ' ' + dn(d))}: ${d.weight}"><b>${d.id}</b></span>`).join('')}<span class="ir-wt__m" style="flex:${ms}"><b>${tr('Module', 'मॉड्यूल')} ${ms}%</b></span></div><p class="tiny muted ir-wt__cap">${tr(`Each block is drawn to its share of the score: the eleven dimensions together make up ${cs}% (their weights add to 100 within the core) and the Academic module ${ms}%.`, `प्रत्येक खंड अंक में अपने अंश के अनुपात में है: ग्यारह आयाम मिलकर ${cs}% (कोर में उनके भार का योग 100) तथा शैक्षणिक मॉड्यूल ${ms}%।`)}</p>`;
    const card = (key, idx, title, wlabel, items, m, f, std) => `<article class="ir-dc" style="--dc:${idx < 0 ? '#1a4480' : CO[idx]}">
<header class="ir-dc__top">${dico(key)}<span class="ir-dc__id">${key === 'MOD' ? tr('Module', 'मॉड्यूल') : key}</span><span class="ir-dc__w">${wlabel}</span></header>
<div class="ir-dc__body"><h3>${title}</h3>
<div class="ir-dc__nat"><span class="ir-dc__pct">${fmt(m, 0)}<small>%</small></span><span class="tiny">${tr('national average across', 'राष्ट्रीय औसत,')} ${N} ${tr('libraries', 'पुस्तकालय')}${f !== null ? `<br>${tr(`${f} libraries meet every check`, `${f} पुस्तकालय सभी जाँचें पूरी करते हैं`)}` : ''}</span></div>
<ul class="ir-dc__items">${items.map(it => { const v = prev(it.id); return `<li><a href="#/item/${it.id}"><span class="ir-dc__in">${esc(il(it))}</span><span class="ir-dc__ib" aria-hidden="true"><span style="width:${v}%"></span></span><span class="ir-dc__iv">${v}%</span></a></li>`; }).join('')}</ul>
${std ? `<p class="ir-dc__std tiny muted">${tr('Basis', 'आधार')}: ${esc(std)}</p>` : ''}</div>
<footer class="ir-dc__act"><a href="#/guide">${tr('Criteria', 'मानदंड')}</a><a href="#/improve">${tr('How to improve', 'सुधार कैसे करें')}</a></footer></article>`;
    return `<section class="sec ir-params"><div class="sec__head"><div><p class="kicker">${tr('Parameters', 'मापदंड')}</p><h2>${tr('Eleven dimensions of library service', 'पुस्तकालय सेवा के ग्यारह आयाम')}</h2><p class="small muted" style="margin:4px 0 0">${tr(`${D.core.reduce((a, d) => a + d.items.length, 0) + modItems.length} checks, each read on the library's own public pages by the same rule for every library. The percentage beside each check is the share of the ${N} scored libraries where it is found.`, `${D.core.reduce((a, d) => a + d.items.length, 0) + modItems.length} जाँचें, प्रत्येक पुस्तकालय के अपने सार्वजनिक पृष्ठों पर सभी हेतु एक ही नियम से पढ़ी गईं। प्रत्येक जाँच के पास का प्रतिशत ${N} अंकित पुस्तकालयों में उसके मिलने का अंश है।`)}</p></div><div class="ir-lead__btns">${link('guide', tr('See every check', 'प्रत्येक जाँच देखें'))}</div></div>${strip}<div class="ir-dcs">${D.core.map((d, i) => card(d.id, i, esc(dn(d)), tr(`weight ${d.weight}`, `भार ${d.weight}`), d.items, mean(d.id), full(d.id), d.std)).join('')}${card('MOD', -1, tr('Academic library module', 'शैक्षणिक पुस्तकालय मॉड्यूल'), tr(`${ms}% of the score`, `अंक का ${ms}%`), modItems, modMean, null, '')}</div></section>`;
  }

  function leadersHtml() {
    const ALL = (D.core || []).flatMap(d => d.items).concat(D.modules.Academic || []);
    const medal = `<svg class="ir-lc__medal" viewBox="0 0 48 60" aria-hidden="true"><path d="M14 2h8l6 16h-8z" fill="#1a4480"/><path d="M34 2h-8l-6 16h8z" fill="#a2482a"/><circle cx="24" cy="36" r="18" fill="#d08a2e"/><circle cx="24" cy="36" r="14" fill="none" stroke="#fff7e0" stroke-width="1.5" stroke-dasharray="2.2 2.2"/><text x="24" y="42.5" text-anchor="middle" font-family="Source Serif 4,Georgia,serif" font-weight="700" font-size="18" fill="#3a2606">1</text></svg>`;
    const card = g => {
      const P = peers(g), L = P[0]; if (!L) return '';
      const k = slugOf(g), c = gc(g), second = P[1], tie = second && second.rank === L.rank;
      const met = ALL.filter(i => L.marks[i.id]).length;
      const top = (D.core || []).map(d => ({ d, v: L.dims[d.id] || 0 })).sort((a, b) => b.v - a.v || b.d.weight - a.d.weight).slice(0, 3);
      const nO = (L.nirf || []).find(x => x.list === 'Overall');
      const ids = P.slice(0, 3).map(x => x.key).join(',');
      return `<article class="ir-lc" style="--gc:${c}">
<header class="ir-lc__top"><span class="ir-lc__g">${icon(k, '#fff')}<span>${groupName(g)}</span></span><span class="ir-lc__of">${tr(`${P.length} libraries`, `${P.length} पुस्तकालय`)}</span></header>
<div class="ir-lc__body">${medal}<div class="ir-lc__who"><h3><a href="#/library/${L.key}">${nm(L)}</a></h3><p class="tiny muted">${esc(L.library || '')}${L.library ? ' · ' : ''}${esc(L.state)}</p>${tie ? `<p class="tiny"><b>${tr('Shared first place with', 'प्रथम स्थान साझा')}: ${nm(second)}</b></p>` : ''}</div></div>
<div class="ir-lc__score">${ring(L, 92)}<div>${band(L.band)}<p class="tiny ir-lc__cm">${tr('Core', 'कोर')} <b>${fmt(L.CSI)}</b> · ${tr('Module', 'मॉड्यूल')} <b>${fmt(L.TMI)}</b></p>${second && !tie ? `<p class="tiny muted ir-lc__lead">${tr(`${fmt(L.TSC - second.TSC)} ahead of ${second.short || second.name}`, `${second.short || second.name} से ${fmt(L.TSC - second.TSC)} आगे`)}</p>` : ''}</div></div>
<div class="ir-lc__str"><p class="ir-lc__lab">${tr('Strongest dimensions', 'सबसे सशक्त आयाम')}</p>${top.map(t => `<div class="ir-lc__bar"><span class="ir-lc__bn">${esc(dn(t.d))}</span><span class="ir-lc__bt"><span style="width:${t.v}%"></span></span><span class="ir-lc__bv">${fmt(t.v, 0)}</span></div>`).join('')}</div>
<dl class="ir-lc__facts"><div><dt>${tr('Checks met', 'मिली जाँचें')}</dt><dd>${met}<span>/${ALL.length}</span></dd></div><div><dt>${tr('Engagement', 'सहभागिता')}</dt><dd>${L.engagement ? fmt(L.engagement.EOI) : '–'}</dd></div><div><dt>NIRF 2025</dt><dd>${nO ? '#' + nO.rank + `<span class="ir-lc__nl">${tr('Overall', 'समग्र')}</span>` : (L.nirf || []).length ? '#' + L.nirf[0].rank + `<span class="ir-lc__nl">${esc(L.nirf[0].list)}</span>` : '–'}</dd></div></dl>
<footer class="ir-lc__act"><a href="#/library/${L.key}">${tr('Profile', 'प्रोफ़ाइल')}</a><a href="#/compare?ids=${ids}">${tr('Compare with 2nd and 3rd', 'द्वितीय व तृतीय से तुलना')}</a><a href="#/rankings/${k}">${tr('Full ranking', 'पूर्ण श्रेणीकरण')}</a></footer>
</article>`;
    };
    const leadIds = GROUPS.map(g => (peers(g)[0] || {}).key).filter(Boolean).join(',');
    return `<section class="sec ir-lead"><div class="sec__head"><div><p class="kicker">${tr('Leading the way', 'अग्रणी पुस्तकालय')}</p><h2>${tr('First place in each peer group', 'प्रत्येक समकक्ष समूह में प्रथम स्थान')}</h2><p class="small muted" style="margin:4px 0 0">${tr('Six libraries, one from each group, that show the widest range of services on their public pages in this capture.', 'छह पुस्तकालय, प्रत्येक समूह से एक, जो इस संग्रह में अपने सार्वजनिक पृष्ठों पर सेवाओं की सबसे व्यापक श्रृंखला दिखाते हैं।')}</p></div><div class="ir-lead__btns"><a class="btn btn--amb" href="#/compare?ids=${leadIds}">${tr('Compare the six leaders', 'छह अग्रणियों की तुलना करें')}</a>${link('rankings', tr('All rankings', 'सभी रैंकिंग'))}</div></div><div class="ir-lcs">${GROUPS.map(card).join('')}</div><p class="tiny muted" style="margin-top:12px">${tr('A place records the library services published on the web, compared only with libraries of the same kind. It is not a judgement of staff skill. Engagement and NIRF are context and do not enter the score.', 'स्थान वेब पर प्रकाशित पुस्तकालय सेवाओं को दर्शाता है, केवल समान प्रकार के पुस्तकालयों से तुलना में। यह कर्मियों के कौशल का निर्णय नहीं है। सहभागिता और NIRF संदर्भ हैं और अंक में शामिल नहीं होते।')}</p></section>`;
  }


  // home: add the slideshow to the hero, then the rankings tiles, leaders and parameters
  const baseHome = viewHome;
  function viewHome2() {
    let h = baseHome();
    h = h.replace('<section class="hero">', '<section class="hero hero--slides">' + slidesHtml()).replace('<div class="wrap hero__in"><div>', '<div class="wrap hero__in"><div>' + captionHtml());
    const at = h.indexOf('</section>') + '</section>'.length;
    { const kd = h.indexOf('card dimcard'), k0 = kd >= 0 ? h.lastIndexOf('<section class="sec">', kd) : -1;
      if (k0 >= 0) { const k1 = h.indexOf('</section>', k0) + '</section>'.length; h = h.slice(0, k1).replace(h.slice(k0, k1), contribHtml()) + h.slice(k1).replace('<div class="note">', '<div class="note ir-note">'); } }
    const block = `${chooseHtml()}<div class="wrap">${leadersHtml()}${paramsHtml()}</div>`;
    return h.slice(0, at) + block + h.slice(at);
  }

  function viewRankings(slug) {
    if (!slug || !SLUG[slug]) {
      return page(tr('India Library Rankings', 'भारत पुस्तकालय रैंकिंग') + ' ' + YEAR, tr(`India Library Rankings ${YEAR}`, `भारत पुस्तकालय रैंकिंग ${YEAR}`), tr(`Service-quality places for ${D.libraries.length} academic libraries of central and state government institutions, in six peer groups. Each library is placed only among libraries of the same kind. Evidence captured ${D.captured}.`, `केंद्रीय एवं राज्य सरकारी संस्थानों के ${D.libraries.length} शैक्षणिक पुस्तकालयों के सेवा-गुणवत्ता स्थान, छह समकक्ष समूहों में। प्रत्येक पुस्तकालय को केवल समान प्रकार के पुस्तकालयों में स्थान दिया गया है। साक्ष्य संग्रह ${D.captured}।`),
        `${tilesHtml(false)}<div class="ir-more"><a class="ir-more__a" href="#/dashboard"><b>${tr('Dashboard', 'डैशबोर्ड')}</b><span>${tr('Dimension profiles and your own weights', 'आयाम प्रोफ़ाइल और अपने भार')}</span></a><a class="ir-more__a" href="#/map"><b>${tr('By state', 'राज्यवार')}</b><span>${tr('The libraries of each state on the map', 'मानचित्र पर प्रत्येक राज्य के पुस्तकालय')}</span></a><a class="ir-more__a" href="data/downloads/LIBRA_India_Findings_and_Data_Report.docx"><b>${tr('Ranking report', 'रैंकिंग प्रतिवेदन')}</b><span>${tr('Findings and data report (Word)', 'निष्कर्ष एवं डेटा प्रतिवेदन (Word)')}</span></a><a class="ir-more__a" href="#/reply"><b>${tr('Right of reply', 'उत्तर का अधिकार')}</b><span>${tr('Submit evidence a reading missed', 'छूटे प्रमाण प्रस्तुत करें')}</span></a></div>${basis()}`);
    }
    const g = SLUG[slug], P = peers(g), s = D.type_summary.find(x => x.type === g) || {}, p = QS();
    const q = (p.get('q') || '').trim(), per = Math.max(10, +(p.get('per') || 25)), rb = p.get('rb') || '', bd = p.get('band') || '';
    const bands = P.length > 100 ? [[1, 100]].concat(Array.from({ length: Math.ceil((P.length - 100) / 50) }, (_, i) => [101 + 50 * i, Math.min(150 + 50 * i, P.length)])) : [];
    let rows = P.filter(l => (!q || (l.name + ' ' + (l.short || '') + ' ' + l.library + ' ' + l.state).toLowerCase().includes(q.toLowerCase())) && (!bd || l.band === bd));
    if (rb) { const [a, b] = rb.split('-').map(Number); rows = rows.filter(l => l.rank >= a && l.rank <= b); }
    const pg = Math.max(1, +(p.get('page') || 1)), N = Math.max(1, Math.ceil(rows.length / per)), slice = rows.slice((pg - 1) * per, pg * per);
    window._irRows = rows;
    const c = gc(g);
    const sc = l => `<div class="ir-card"><div class="ir-card__bars">${D.core.map((d, i) => { const v = l.dims[d.id]; return `<div class="ir-card__row"><span>${dn(d)}</span><span class="bar"><i style="width:${v || 0}%;background:${CO[i]}"></i></span><b class="num">${v == null ? '–' : fmt(v, 0)}</b></div>`; }).join('')}</div><div class="ir-card__sum"><div><b>${fmt(l.CSI)}</b><span>${tr('Core × 75%', 'मुख्य × 75%')}</span></div><div><b>${fmt(l.TMI)}</b><span>${tr('Module × 25%', 'मॉड्यूल × 25%')}</span></div><div><b>${(l.pages_read || [l.url]).length}</b><span>${tr('pages read', 'पढ़े गए पृष्ठ')}</span></div></div>${window.LIBRAParams ? window.LIBRAParams.card(l) : ''}</div>`;
    const tbl = `<div class="tblwrap ir-tblwrap"><table class="tbl ir-tbl"><caption class="sr">${tr('India Library Rankings', 'भारत पुस्तकालय रैंकिंग')} ${YEAR}: ${groupName(g)}</caption><thead><tr><th scope="col">${tr('LIBRA ID', 'LIBRA ID')}</th><th scope="col">${tr('Library', 'पुस्तकालय')}</th><th scope="col">${tr('State', 'राज्य')}</th><th scope="col" class="num">${tr('Score', 'अंक')}</th><th scope="col">${tr('Band', 'श्रेणी')}</th><th scope="col" class="num">${tr('Rank', 'रैंक')}</th><th scope="col" class="num">${tr('Engagement', 'सहभागिता')}</th><th scope="col">${tr('NIRF 2025 (institution)', 'NIRF 2025 (संस्थान)')}</th></tr></thead><tbody>${slice.map(l => `<tr><td class="tiny muted">${esc(l.key)}</td><td><a class="ir-name" href="#/library/${l.key}">${nm(l)}</a><div class="tiny muted">${esc(l.library && l.library !== l.name ? l.library : '')}<span class="ir-mstate"> · ${esc(l.state)}</span></div><div class="ir-links"><a href="#/library/${l.key}">${tr('More details', 'अधिक विवरण')}</a> · <button type="button" class="ir-sc" data-sc="${l.key}" aria-expanded="false" aria-controls="sc-${l.key}">${tr('Score card', 'अंक पत्र')}</button> · <a href="#/library/${l.key}?tab=params">${tr('Parameters', 'मापदंड')}</a> · <a href="#/library/${l.key}?tab=pages">${tr('Pages read', 'पढ़े गए पृष्ठ')}</a> · <a href="#/library/${l.key}?tab=engage">${tr('Engagement', 'सहभागिता')}</a></div><div id="sc-${l.key}" hidden>${sc(l)}</div></td><td>${esc(l.state)}</td><td class="num"><b>${fmt(l.TSC)}</b></td><td>${band(l.band)}</td><td class="num"><span class="ir-rank${medal(l.rank)}">${l.rank}</span></td><td class="num"><a href="#/library/${l.key}?tab=engage">${fmt((l.engagement || {}).EOI)}</a></td><td class="tiny">${(l.nirf || []).length ? l.nirf.map(n => `${esc(n.list)} #${n.rank}`).join('<br>') : '<span class="muted">—</span>'}</td></tr>`).join('') || `<tr><td colspan="8">${tr('No library matches.', 'कोई पुस्तकालय मेल नहीं खाता।')}</td></tr>`}</tbody></table></div>`;
    const pager = N > 1 ? `<nav class="pager" aria-label="${tr('Pages', 'पृष्ठ')}">${Array.from({ length: N }, (_, i) => i + 1).map(i => i === pg ? `<span aria-current="page">${i}</span>` : `<a href="${href('rankings/' + slug, Object.assign(Object.fromEntries(p), { page: i }))}">${i}</a>`).join('')}</nav>` : '';
    const opt = (v, t, cur) => `<option value="${v}"${v === cur ? ' selected' : ''}>${t}</option>`;
    return `<div class="ir-head" style="--gc:${c}"><div class="wrap"><p class="small"><a href="#/rankings">${tr('India Library Rankings', 'भारत पुस्तकालय रैंकिंग')} ${YEAR}</a> / ${groupName(g)}</p><div class="ir-head__in"><span class="ir-head__ico">${icon(slug, '#fff')}</span><div><h1>${tr(`India Library Rankings ${YEAR}: ${g}`, `भारत पुस्तकालय रैंकिंग ${YEAR}: ${groupName(g)}`)}</h1><p>${tr(`${P.length} libraries ranked of ${s.listed} institutions listed · mean score ${fmt(s.mean_TSC)} · highest ${fmt(s.max_TSC)}`, `${s.listed} सूचीबद्ध संस्थानों में ${P.length} पुस्तकालय रैंक · औसत अंक ${fmt(s.mean_TSC)} · सर्वोच्च ${fmt(s.max_TSC)}`)}</p></div></div><nav class="ir-tabs" aria-label="${tr('Peer groups', 'समकक्ष समूह')}">${GROUPS.map(x => `<a href="#/rankings/${slugOf(x)}"${x === g ? ' aria-current="page"' : ''}>${groupName(x)}</a>`).join('')}</nav></div></div>
      <div class="wrap pad" style="padding-top:18px">${bands.length ? `<p class="ir-rb small"><a href="${href('rankings/' + slug, {})}"${!rb ? ' aria-current="true"' : ''}>${tr('All ranks', 'सभी रैंक')}</a>${bands.map(([a, b]) => ` | <a href="${href('rankings/' + slug, { rb: a + '-' + b })}"${rb === a + '-' + b ? ' aria-current="true"' : ''}>${tr('Rank-band', 'रैंक-बैंड')}: ${a}–${b}</a>`).join('')} | <a href="${href('register', { group: g })}">${tr('List of all listed institutions', 'सभी सूचीबद्ध संस्थानों की सूची')}</a></p>` : `<p class="ir-rb small"><a href="${href('register', { group: g })}">${tr('List of all listed institutions', 'सभी सूचीबद्ध संस्थानों की सूची')}</a></p>`}
      <form class="ir-tools" id="ir-form"><label>${tr('Show', 'दिखाएँ')} <select id="ir-per">${[10, 25, 50, 100].map(v => opt(String(v), v, String(per))).join('')}</select> ${tr('entries', 'प्रविष्टियाँ')}</label><label>${tr('Band', 'श्रेणी')} <select id="ir-band">${opt('', tr('All', 'सभी'), bd)}${['Exemplary', 'Strong', 'Developing', 'Emerging'].map(b => opt(b, LANG === 'hi' ? BH[b] : b, bd)).join('')}</select></label><label class="ir-tools__q">${tr('Search', 'खोजें')} <input id="ir-q" type="search" value="${esc(q)}" placeholder="${tr('Library or state', 'पुस्तकालय या राज्य')}"></label><button class="btn btn--sm" type="submit">${tr('Apply', 'लागू करें')}</button> <button class="btn btn--sm" type="button" id="ir-csv">${tr('Download (CSV)', 'डाउनलोड (CSV)')}</button></form>
      ${tbl}<p class="small muted">${tr(`Showing ${rows.length ? (pg - 1) * per + 1 : 0} to ${Math.min(pg * per, rows.length)} of ${rows.length} entries`, `${rows.length} में से ${rows.length ? (pg - 1) * per + 1 : 0} से ${Math.min(pg * per, rows.length)} तक`)}. ${tr('Competition ranks; ties share a place.', 'प्रतियोगी रैंक; बराबरी पर समान स्थान।')}</p>${pager}
      <div style="margin-top:18px">${basis()}</div></div>`;
  }
  function wireRankings(slug) {
    const f = $('#ir-form'); if (!f) return; const ct = $('.ir-tabs [aria-current]'); if (ct && ct.scrollIntoView) ct.scrollIntoView({ inline: 'center', block: 'nearest' });
    f.onsubmit = e => { e.preventDefault(); const pr = {}; const q = $('#ir-q').value.trim(), per = $('#ir-per').value, b = $('#ir-band').value, rb = QS().get('rb'); if (q) pr.q = q; if (per !== '25') pr.per = per; if (b) pr.band = b; if (rb) pr.rb = rb; location.hash = href('rankings/' + slug, pr); };
    $('#ir-per').onchange = $('#ir-band').onchange = () => f.requestSubmit();
    $$('.ir-sc').forEach(b => b.onclick = () => { const el = $('#sc-' + b.dataset.sc), o = el.hidden; el.hidden = !o; b.setAttribute('aria-expanded', String(o)); });
    $('#ir-csv').onclick = () => download(`libra_india_rankings_${YEAR}_${slug}.csv`, [['LIBRA ID', 'Institution', 'Library', 'State', 'Score', 'Band', 'Rank', 'Of', ...D.core.map(d => d.id + ' ' + d.name)], ...(window._irRows || []).map(l => [l.key, l.name, l.library, l.state, l.TSC, l.band, l.rank, l.n, ...D.core.map(d => l.dims[d.id])])]);
  }

  ROUTES[''] = [() => viewHome2(), () => { wireHome(); wireSlides(); }, 'Home'];
  ROUTES.rankings = [a => viewRankings(a), a => wireRankings(a), 'India Library Rankings'];
  delete ALIAS.rankings; ALIAS['india-rankings'] = 'rankings'; ALIAS.ranks = 'rankings';
  const ni = NAV.findIndex(n => n[0] === 'dashboard');
  if (ni >= 0) NAV.splice(ni, 1, ['rankings', 'Rankings', 'रैंकिंग']);
  window.LIBRARankings = { SLUG, peers };
})();
