/* LIBRA India: compare libraries side by side (#/compare?ids=a,b,c).
   All figures are read from libra.json as published. The only calculation made here is the
   "could adopt" gain, which uses the same published rule as the score planner. */
(function () {
  'use strict';
  const MAX = 6;
  const SC = ['#0072B2', '#D55E00', '#009E73', '#CC79A7', '#E69F00', '#56B4E9'];   // Okabe-Ito
  const ST = ['#005a8c', '#a04400', '#00704f', '#8f4673', '#7a5000', '#1d6790'];   // darker text tones
  const LET = 'ABCDEF';
  const nm = l => l.short || l.name;
  const its = () => LIBRAExport.allItems();
  const met = l => its().filter(i => l.marks[i.id]).length;
  const nirfO = l => { const o = (l.nirf || []).find(x => x.list === 'Overall'); return o ? o.rank : null; };
  const idsFromUrl = () => (QS().get('ids') || '').split(',').map(s => s.trim()).filter(k => LIB[k] && !LIB[k].live).filter((k, i, a) => a.indexOf(k) === i).slice(0, MAX);
  const go = ids => { location.hash = href('compare', { ids: ids.join(',') }); };
  const tag = (i) => `<span class="cmp-tag" style="background:${ST[i]}" aria-hidden="true">${LET[i]}</span>`;
  const gainOf = (l, id) => { const m = Object.assign({}, l.marks, { [id]: 1 }); return LIBRAPlan.score(m, l.module).raw - LIBRAPlan.score(l.marks, l.module).raw; };
  const leaders = () => GROUPS.map(g => LIBRARankings.peers(g)[0]).filter(Boolean).map(l => l.key);

  function picker(ids) {
    const opts = D.libraries.filter(l => !l.live).slice().sort((a, b) => nm(a).localeCompare(nm(b))).map(l => `<option value="${esc(nm(l) + ' · ' + l.state + ' · ' + l.key)}"></option>`).join('');
    return `<div class="card cmp-pick"><form id="cmp-add" class="cmp-pick__row"><label class="cmp-pick__f"><span>${tr('Add a library (name, state or ID)', 'पुस्तकालय जोड़ें (नाम, राज्य या ID)')}</span><input id="cmp-q" list="cmp-list" autocomplete="off" placeholder="${tr('Start typing, e.g. IIT Bombay', 'टाइप करें, जैसे IIT Bombay')}"></label><datalist id="cmp-list">${opts}</datalist><button class="btn btn--amb" id="cmp-addbtn" type="submit" ${ids.length >= MAX ? 'disabled' : ''}>${tr('Add', 'जोड़ें')}</button></form>
<div class="cmp-pick__row cmp-pick__quick"><span class="small muted">${tr('Quick sets:', 'त्वरित समूह:')}</span><button type="button" class="chip" id="cmp-leaders">${tr('First place in each peer group', 'प्रत्येक समकक्ष समूह में प्रथम')}</button><label class="cmp-pick__g"><span class="sr">${tr('Peer group for the top three', 'शीर्ष तीन हेतु समकक्ष समूह')}</span><select id="cmp-grp">${GROUPS.map(g => `<option value="${esc(g)}">${esc(groupName(g))}</option>`).join('')}</select></label><button type="button" class="chip" id="cmp-top3">${tr('Top three of this group', 'इस समूह के शीर्ष तीन')}</button>${ids.length ? `<button type="button" class="chip" id="cmp-clear">${tr('Clear all', 'सब हटाएँ')}</button>` : ''}</div>
<p class="tiny muted" id="cmp-msg" aria-live="polite">${tr(`Up to ${MAX} libraries. The address of this page keeps your selection, so it can be shared.`, `अधिकतम ${MAX} पुस्तकालय। इस पृष्ठ का पता आपका चयन रखता है, अतः इसे साझा किया जा सकता है।`)}</p>
${ids.length ? `<ul class="cmp-sel">${ids.map((k, i) => `<li style="--c:${ST[i]}">${tag(i)}<span>${esc(nm(LIB[k]))}</span><button type="button" class="cmp-x" data-rm="${k}" aria-label="${tr('Remove', 'हटाएँ')} ${esc(nm(LIB[k]))}">×</button></li>`).join('')}</ul>` : ''}</div>`;
  }

  function cards(L) {
    return `<h2 class="sr">${tr('Libraries compared', 'तुलना में पुस्तकालय')}</h2><div class="cmp-cards">${L.map((l, i) => `<article class="cmp-card" style="--c:${SC[i]};--ct:${ST[i]}"><header>${tag(i)}<div><h3><a href="#/library/${l.key}">${esc(nm(l))}</a></h3><p class="tiny muted">${esc(l.library || '')}${l.library ? ' · ' : ''}${esc(l.state)}</p></div></header><div class="cmp-card__mid">${ring(l, 84)}<div>${band(l.band)}<p class="tiny muted" style="margin:6px 0 0">${tr('Core', 'कोर')} <b>${fmt(l.CSI)}</b><br>${tr('Module', 'मॉड्यूल')} <b>${fmt(l.TMI)}</b></p></div></div><dl class="cmp-dl"><div><dt>${tr('Place', 'स्थान')}</dt><dd>${l.rank} / ${l.n}</dd></div><div><dt>${tr('Checks met', 'मिली जाँचें')}</dt><dd>${met(l)} / ${its().length}</dd></div><div><dt>EOI</dt><dd>${l.engagement ? fmt(l.engagement.EOI) : '–'}</dd></div><div><dt>NIRF 2025</dt><dd>${nirfO(l) ? tr('Overall ', 'समग्र ') + nirfO(l) : (l.nirf || []).length ? esc(l.nirf[0].list + ' ' + l.nirf[0].rank) : tr('not listed', 'सूची में नहीं')}</dd></div></dl><p class="tiny"><span class="pill">${esc(groupName(l.type))}</span></p><p class="cmp-card__links"><a href="#/library/${l.key}?tab=planner">${tr('Score planner', 'स्कोर योजनाकार')}</a> · <a href="${href('improve', { lib: l.key })}">${tr('How to improve', 'सुधार कैसे करें')}</a></p></article>`).join('')}</div>`;
  }

  function keyTable(L) {
    const rows = [
      [tr('Score (0 to 100)', 'अंक (0 से 100)'), l => l.TSC, 'hi', null, 1],
      [tr('Core (11 dimensions)', 'कोर (11 आयाम)'), l => l.CSI, 'hi', null, 1],
      [tr('Academic module', 'शैक्षणिक मॉड्यूल'), l => l.TMI, 'hi', null, 1],
      [tr('Checks met', 'मिली जाँचें'), l => met(l), 'hi'],
      [tr('Place in own peer group', 'अपने समकक्ष समूह में स्थान'), l => l.rank, 'lo', l => `${l.rank} / ${l.n}`],
      [tr('Percentile in own group', 'अपने समूह में शततमक'), l => l.pct, 'hi', null, 1],
      [tr('Engagement and Outreach Index', 'सहभागिता एवं आउटरीच सूचकांक'), l => l.engagement ? l.engagement.EOI : null, 'hi', null, 1],
      [tr('NIRF 2025 Overall rank of institution (context)', 'संस्थान का NIRF 2025 समग्र स्थान (संदर्भ)'), l => nirfO(l), 'lo']
    ];
    const cell = (r, l) => { const v = r[1](l); return v === null || v === undefined ? '–' : r[3] ? r[3](l) : r[4] ? fmt(v) : v; };
    return `<div class="tblwrap card" style="padding:0" tabindex="0" role="region" aria-label="${tr('Key figures', 'मुख्य आँकड़े')}"><table class="tbl cmp-tbl"><caption class="sr">${tr('Key figures', 'मुख्य आँकड़े')}</caption><thead><tr><th scope="col">${tr('Measure', 'माप')}</th>${L.map((l, i) => `<th scope="col">${tag(i)} ${esc(nm(l))}</th>`).join('')}</tr></thead><tbody>${rows.map(r => { const vs = L.map(l => r[1](l)).filter(v => v !== null && v !== undefined); const best = vs.length > 1 ? (r[2] === 'hi' ? Math.max(...vs) : Math.min(...vs)) : null; return `<tr><th scope="row">${r[0]}</th>${L.map(l => { const v = r[1](l); const b = best !== null && v === best && new Set(vs).size > 1; return `<td class="${b ? 'cmp-best' : ''}">${cell(r, l)}${b ? ` <span class="cmp-star" title="${tr('Highest in this comparison', 'इस तुलना में सर्वोच्च')}">▲</span>` : ''}</td>`; }).join('')}</tr>`; }).join('')}<tr><th scope="row">${tr('Band', 'श्रेणी')}</th>${L.map(l => `<td>${band(l.band)}</td>`).join('')}</tr></tbody></table></div><p class="tiny muted">${tr('▲ marks the highest value in this comparison (for places, the lowest number). A place is counted only within the library\'s own peer group.', '▲ इस तुलना में सर्वोच्च मान दर्शाता है (स्थान हेतु सबसे छोटी संख्या)। स्थान केवल पुस्तकालय के अपने समकक्ष समूह में गिना जाता है।')}</p>`;
  }

  function dimChart(L) {
    const rows = D.core, bh = 9, gap = 2, gh = L.length * (bh + gap) + 12, W = 720, lx = 210, cw = W - lx - 60, H = rows.length * gh + 30;
    let s = `<svg class="cmp-svg" viewBox="0 0 ${W} ${H}" role="img" aria-labelledby="cmp-dim-t"><title id="cmp-dim-t">${tr('Dimension percentages for each library compared', 'तुलना में प्रत्येक पुस्तकालय के आयाम प्रतिशत')}</title>`;
    [0, 25, 50, 75, 100].forEach(t => { const x = lx + cw * t / 100; s += `<line x1="${x}" y1="18" x2="${x}" y2="${H - 4}" stroke="#e4e9f0"/><text x="${x}" y="12" font-size="10" text-anchor="middle" fill="#5b6575">${t}</text>`; });
    rows.forEach((d, r) => {
      const y0 = 22 + r * gh;
      s += `<text x="${lx - 8}" y="${y0 + gh / 2 - 2}" font-size="11.5" text-anchor="end" fill="#1d2633">${esc(d.id + ' ' + dn(d))}</text>`;
      L.forEach((l, i) => { const v = l.dims[d.id] || 0, y = y0 + i * (bh + gap); s += `<rect x="${lx}" y="${y}" width="${Math.max(cw * v / 100, 1.5)}" height="${bh}" rx="2" fill="${SC[i]}"/><text x="${lx + cw * v / 100 + 4}" y="${y + bh - 1}" font-size="9.5" fill="${ST[i]}">${LET[i]} ${fmt(v, 0)}</text>`; });
      if (r) s += `<line x1="8" y1="${y0 - 5}" x2="${W - 8}" y2="${y0 - 5}" stroke="#f0f2f6"/>`;
    });
    s += '</svg>';
    const tbl = `<details class="cmp-det"><summary>${tr('Show these values as a table', 'ये मान तालिका रूप में देखें')}</summary><div class="tblwrap" tabindex="0" role="region" aria-label="${tr('Dimension values', 'आयाम मान')}"><table class="tbl tbl--mini"><thead><tr><th scope="col">${tr('Dimension (weight)', 'आयाम (भार)')}</th>${L.map((l, i) => `<th scope="col">${LET[i]} ${esc(nm(l))}</th>`).join('')}</tr></thead><tbody>${D.core.map(d => `<tr><th scope="row">${esc(d.id + ' ' + dn(d))} (${d.weight})</th>${L.map(l => `<td>${fmt(l.dims[d.id])}</td>`).join('')}</tr>`).join('')}</tbody></table></div></details>`;
    return `<div class="card cmp-chart" tabindex="0" role="region" aria-label="${tr('Dimension chart', 'आयाम चार्ट')}"><div class="cmp-legend">${L.map((l, i) => `<span>${tag(i)} ${esc(nm(l))}</span>`).join('')}</div>${s}${tbl}</div>`;
  }

  function headsTable(L) {
    const H = D.heads || []; if (!H.length) return '';
    return `<div class="tblwrap card" style="padding:0" tabindex="0" role="region" aria-label="${tr('Parameter heads', 'मानदंड शीर्ष')}"><table class="tbl cmp-tbl"><caption class="sr">${tr('Parameter heads', 'मानदंड शीर्ष')}</caption><thead><tr><th scope="col">${tr('Parameter head (weight)', 'मानदंड शीर्ष (भार)')}</th>${L.map((l, i) => `<th scope="col">${tag(i)} ${esc(nm(l))}</th>`).join('')}</tr></thead><tbody>${H.map(h => `<tr><th scope="row">${esc(h.id)} · ${esc(LANG === 'hi' ? h.hi : h.name)} (${h.weight})</th>${L.map((l, i) => { const v = l.heads ? l.heads[h.id] : null; return `<td><span class="cmp-hb"><span style="width:${v || 0}%;background:${SC[i]}"></span></span> ${v === null || v === undefined ? '–' : fmt(v)}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div>`;
  }

  function matrix(L, mode) {
    const prev = id => { const P = D.libraries.filter(l => !l.live); return Math.round(100 * P.filter(l => l.marks[id]).length / P.length); };
    const blocks = D.core.map(d => ({ id: d.id, name: dn(d), items: d.items })).concat([{ id: 'M', name: tr('Academic module', 'शैक्षणिक मॉड्यूल'), items: D.modules.Academic || [] }]);
    let shown = 0;
    const body = blocks.map(b => {
      const rows = b.items.filter(it => { const v = L.map(l => !!l.marks[it.id]); const all = v.every(x => x), none = v.every(x => !x); return mode === 'diff' ? !all && !none : mode === 'none' ? none : mode === 'allmet' ? all : true; });
      if (!rows.length) return ''; shown += rows.length;
      return `<tr class="cmp-mx__dim"><th scope="rowgroup" colspan="${L.length + 2}">${esc(b.id === 'M' ? b.name : b.id + ' ' + b.name)}</th></tr>` + rows.map(it => { const v = L.map(l => !!l.marks[it.id]); const diff = v.some(x => x) && v.some(x => !x); return `<tr class="${diff ? 'cmp-mx--diff' : ''}"><th scope="row"><a href="#/item/${it.id}">${esc(it.id)}</a> ${esc(il(it))}</th>${L.map((l, i) => `<td class="cmp-mx__c">${l.marks[it.id] ? `<span class="cmp-y" style="background:${ST[i]}" title="${tr('Public evidence found', 'सार्वजनिक साक्ष्य मिला')}">✓</span>` : `<span class="cmp-n" title="${tr('Not found on the pages read', 'पढ़े गए पृष्ठों पर नहीं मिला')}">·</span>`}</td>`).join('')}<td class="tiny muted">${prev(it.id)}%</td></tr>`; }).join('');
    }).join('');
    return { html: `<div class="tblwrap card cmp-mx" style="padding:0" tabindex="0" role="region" aria-label="${tr('Check-by-check comparison', 'जाँच-दर-जाँच तुलना')}"><table class="tbl"><caption class="sr">${tr('Check-by-check comparison', 'जाँच-दर-जाँच तुलना')}</caption><thead><tr><th scope="col">${tr('Check', 'जाँच')}</th>${L.map((l, i) => `<th scope="col" class="cmp-mx__c">${tag(i)}<span class="sr"> ${esc(nm(l))}</span></th>`).join('')}<th scope="col" class="tiny">${tr('All 423 libraries', 'सभी 423 पुस्तकालय')}</th></tr></thead><tbody>${body || `<tr><td colspan="${L.length + 2}">${tr('No check matches this filter.', 'इस छन्नी से कोई जाँच मेल नहीं खाती।')}</td></tr>`}</tbody></table></div>`, shown };
  }

  function adopt(L) {
    return `<div class="cmp-adopt">${L.map((l, i) => {
      const others = L.filter(x => x.key !== l.key);
      const cand = its().filter(it => !l.marks[it.id] && others.some(o => o.marks[it.id])).map(it => ({ it, g: gainOf(l, it.id), by: others.filter(o => o.marks[it.id]).map(o => LET[L.indexOf(o)]) })).sort((a, b) => b.g - a.g || a.it.id.localeCompare(b.it.id));
      const m = Object.assign({}, l.marks); cand.forEach(c => m[c.it.id] = 1);
      const proj = LIBRAPlan.score(m, l.module).TSC;
      return `<article class="card cmp-adopt__c" style="--ct:${ST[i]}"><h3>${tag(i)} ${esc(nm(l))}</h3>${cand.length ? `<p class="small">${tr(`${cand.length} checks shown by the others are not yet found here. If all were published, the score would be ${fmt(proj)} instead of ${fmt(l.TSC)}.`, `${cand.length} जाँचें जो अन्य दिखाते हैं, यहाँ अभी नहीं मिलीं। यदि सभी प्रकाशित हों तो अंक ${fmt(l.TSC)} के स्थान पर ${fmt(proj)} होगा।`)}</p><ol class="cmp-adopt__l">${cand.slice(0, 8).map(c => `<li><a href="#/item/${c.it.id}">${esc(il(c.it))}</a> <span class="tiny muted">+${fmt(c.g, 2)} · ${tr('shown by', 'दिखाते हैं')} ${c.by.join(', ')}</span></li>`).join('')}</ol>${cand.length > 8 ? `<p class="tiny muted">${tr(`and ${cand.length - 8} more in the matrix above`, `और ${cand.length - 8} ऊपर की तालिका में`)}</p>` : ''}` : `<p class="small">${tr('Every check found at the other libraries in this comparison is already found here.', 'इस तुलना के अन्य पुस्तकालयों में मिली प्रत्येक जाँच यहाँ पहले से मिली है।')}</p>`}<p class="tiny"><a href="${href('improve', { lib: l.key })}">${tr('Guidance for this library', 'इस पुस्तकालय हेतु मार्गदर्शन')}</a></p></article>`;
    }).join('')}</div><p class="tiny muted">${tr('Gains use the published rule (Score = 0.75 × Core + 0.25 × Module) with the other libraries held where they are. They show where effort counts; they are not scores, and a mark is given only when the service is visible on the library\'s own public pages.', 'लाभ प्रकाशित नियम (अंक = 0.75 × कोर + 0.25 × मॉड्यूल) से, अन्य पुस्तकालयों को यथावत मानकर, निकाले गए हैं। ये बताते हैं कि प्रयास कहाँ गिना जाता है; ये अंक नहीं हैं, और चिह्न तभी मिलता है जब सेवा पुस्तकालय के अपने सार्वजनिक पृष्ठों पर दिखे।')}</p>`;
  }

  function rowsFor(L) {
    const h = ['Measure'].concat(L.map(l => l.key + ' ' + nm(l)));
    const r = [h, ['Institution'].concat(L.map(l => l.name)), ['Peer group'].concat(L.map(l => l.type)), ['State'].concat(L.map(l => l.state)), ['Score (TSC)'].concat(L.map(l => l.TSC)), ['Core (CSI)'].concat(L.map(l => l.CSI)), ['Module (TMI)'].concat(L.map(l => l.TMI)), ['Band'].concat(L.map(l => l.band)), ['Place in peer group'].concat(L.map(l => l.rank)), ['Scored peers'].concat(L.map(l => l.n)), ['Checks met'].concat(L.map(met)), ['EOI'].concat(L.map(l => l.engagement ? l.engagement.EOI : '')), ['NIRF 2025 Overall rank'].concat(L.map(l => nirfO(l) || ''))];
    D.core.forEach(d => r.push([d.id + ' ' + d.name + ' (%)'].concat(L.map(l => l.dims[d.id]))));
    (D.heads || []).forEach(hd => r.push([hd.id + ' ' + hd.name].concat(L.map(l => l.heads ? l.heads[hd.id] : ''))));
    its().forEach(it => r.push([it.id + ' ' + it.label].concat(L.map(l => l.marks[it.id] ? 1 : 0))));
    return r;
  }

  function view() {
    const ids = idsFromUrl(), L = ids.map(k => LIB[k]), mode = QS().get('show') || 'all';
    const mixed = new Set(L.map(l => l.type)).size > 1;
    const mx = L.length >= 2 ? matrix(L, mode) : null;
    const filt = [['all', tr('All checks', 'सभी जाँचें')], ['diff', tr('Only where they differ', 'केवल जहाँ भिन्न')], ['none', tr('Found at none', 'किसी में नहीं')], ['allmet', tr('Found at all', 'सभी में')]];
    return page(tr('Compare', 'तुलना'), tr('Compare libraries side by side', 'पुस्तकालयों की साथ-साथ तुलना'), tr('Choose two to six libraries from any peer group. Every figure is taken from the published record of each library, and every check links to its definition.', 'किसी भी समकक्ष समूह से दो से छह पुस्तकालय चुनें। प्रत्येक आँकड़ा प्रत्येक पुस्तकालय के प्रकाशित अभिलेख से लिया गया है और प्रत्येक जाँच अपनी परिभाषा से जुड़ी है।'),
      picker(ids) + (L.length < 2 ? `<div class="note" style="margin-top:16px">${tr('Add at least two libraries to see the comparison, or start with a quick set above.', 'तुलना देखने हेतु कम से कम दो पुस्तकालय जोड़ें, या ऊपर के त्वरित समूह से आरंभ करें।')}</div>` :
        `${mixed ? `<p class="note" style="margin-top:14px">${tr('These libraries belong to different peer groups. Scores share one scale, but places are counted within each group, so a place in one group is not comparable with a place in another.', 'ये पुस्तकालय भिन्न समकक्ष समूहों के हैं। अंक एक ही पैमाने पर हैं, परंतु स्थान प्रत्येक समूह में गिने जाते हैं, अतः एक समूह का स्थान दूसरे समूह के स्थान से तुलनीय नहीं है।')}</p>` : ''}
<div class="cmp-tools"><button type="button" class="btn" id="cmp-x-xlsx">${tr('Download comparison (Excel)', 'तुलना डाउनलोड करें (Excel)')}</button><button type="button" class="btn" id="cmp-x-csv">CSV</button><button type="button" class="btn" id="cmp-x-json">JSON</button><button type="button" class="btn" id="cmp-copy">${tr('Copy link', 'लिंक कॉपी करें')}</button><button type="button" class="btn" id="cmp-print">${tr('Print', 'मुद्रित करें')}</button></div>
${cards(L)}
<section class="sec"><h2>${tr('Key figures', 'मुख्य आँकड़े')}</h2>${keyTable(L)}</section>
<section class="sec"><h2>${tr('Eleven dimensions', 'ग्यारह आयाम')}</h2><p class="small muted">${tr('Share of the checks in each dimension that are found on the library pages read. Letters beside the bars name the library, so the chart does not rely on colour alone.', 'प्रत्येक आयाम की जाँचों का वह अंश जो पढ़े गए पुस्तकालय पृष्ठों पर मिला। पट्टियों के पास के अक्षर पुस्तकालय बताते हैं, अतः चार्ट केवल रंग पर निर्भर नहीं है।')}</p>${dimChart(L)}</section>
<section class="sec"><h2>${tr('Parameter heads', 'मानदंड शीर्ष')}</h2>${headsTable(L)}</section>
<section class="sec" id="cmp-mx"><div class="sec__head"><h2>${tr('Check by check', 'जाँच-दर-जाँच')}</h2><div class="cmp-filt" role="group" aria-label="${tr('Filter the checks', 'जाँचें छाँटें')}">${filt.map(([k, t]) => `<button type="button" class="chip" data-show="${k}" aria-pressed="${k === mode}">${t}</button>`).join('')}</div></div><p class="small muted">${tr(`${mx.shown} checks shown. Shaded rows are those where the libraries differ. The last column is the share of all 423 scored libraries where the check is found.`, `${mx.shown} जाँचें दिखाई गईं। छायांकित पंक्तियाँ वे हैं जहाँ पुस्तकालय भिन्न हैं। अंतिम स्तंभ सभी 423 पुस्तकालयों में उस जाँच के मिलने का अंश है।`)}</p>${mx.html}</section>
<section class="sec"><h2>${tr('What each library could take from the others', 'प्रत्येक पुस्तकालय दूसरों से क्या अपना सकता है')}</h2>${adopt(L)}</section>`));
  }
  function wire() {
    const ids = idsFromUrl();
    const msg = t => { const m = $('#cmp-msg'); if (m) m.textContent = t; };
    const add = () => {
      const v = ($('#cmp-q').value || '').trim(); if (!v) return;
      const k = (v.match(/in\d{4}$/) || [])[0] || (D.libraries.find(l => !l.live && (nm(l).toLowerCase() === v.toLowerCase() || l.name.toLowerCase() === v.toLowerCase() || l.key === v)) || {}).key
        || (D.libraries.filter(l => !l.live && (l.name + ' ' + (l.short || '')).toLowerCase().includes(v.toLowerCase())).sort((a, b) => b.TSC - a.TSC)[0] || {}).key;
      if (!k) return msg(tr('No scored library matches that text.', 'उस पाठ से कोई अंकित पुस्तकालय मेल नहीं खाता।'));
      if (ids.includes(k)) return msg(tr('That library is already in the comparison.', 'वह पुस्तकालय पहले से तुलना में है।'));
      if (ids.length >= MAX) return msg(tr(`At most ${MAX} libraries can be compared.`, `अधिकतम ${MAX} पुस्तकालयों की तुलना हो सकती है।`));
      go(ids.concat(k));
    };
    const f = $('#cmp-add'); if (f) f.onsubmit = e => { e.preventDefault(); add(); };
    $$('[data-rm]').forEach(b => b.onclick = () => go(ids.filter(k => k !== b.dataset.rm)));
    const c = $('#cmp-clear'); if (c) c.onclick = () => go([]);
    $('#cmp-leaders').onclick = () => go(leaders());
    const g = $('#cmp-grp'); if (ids.length && LIB[ids[0]]) g.value = LIB[ids[0]].type;
    $('#cmp-top3').onclick = () => go(LIBRARankings.peers(g.value).slice(0, 3).map(l => l.key));
    $$('[data-show]').forEach(b => b.onclick = () => { const p = { ids: ids.join(',') }; if (b.dataset.show !== 'all') p.show = b.dataset.show; history.replaceState(null, '', href('compare', p)); render(false); const s = $('#cmp-mx'); if (s) s.scrollIntoView({ block: 'start' }); });
    if (ids.length < 2) return;
    const L = ids.map(k => LIB[k]), rows = rowsFor(L), about = LIBRAExport.aboutOf({ Libraries: ids.join(', ') });
    $('#cmp-x-xlsx').onclick = () => LIBRAExport.write('xlsx', 'libra_india_comparison', rows, about);
    $('#cmp-x-csv').onclick = () => LIBRAExport.write('csv', 'libra_india_comparison', rows, about);
    $('#cmp-x-json').onclick = () => LIBRAExport.write('json', 'libra_india_comparison', rows, about);
    $('#cmp-print').onclick = () => window.print();
    $('#cmp-copy').onclick = () => { const u = location.href; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => { $('#cmp-copy').textContent = tr('Link copied', 'लिंक कॉपी हुआ'); }).catch(() => { window.prompt(tr('Copy this link', 'यह लिंक कॉपी करें'), u); }); };
  }
  ROUTES.compare = [() => view(), () => wire(), 'Compare libraries'];
  window.LIBRACompare = { leaders, SC, ST, LET };
})();
