/* LIBRA India: score planner on each library profile.
   The score is recalculated in the browser with the published rule:
   dimension % = checks met / checks in the dimension; Core = weighted mean of the 11 dimensions;
   Module = checks met / module checks; Score = 0.75 x Core + 0.25 x Module, rounded to one decimal.
   Other libraries are held at their published scores, so a projected place is an estimate, not a result. */
(function () {
  'use strict';
  const r1 = v => Math.floor(v * 10 + 0.5 + 1e-9) / 10;
  const FW = () => D.framework;
  const modItems = L => (D.modules[L.module] || []);
  const lab = it => LANG === 'hi' && it.hi ? it.hi : it.label;
  const dimName = d => LANG === 'hi' && d.hi ? d.hi : d.name;

  function score(marks, module) {
    const core = D.core, mod = D.modules[module] || [];
    const dims = {};
    core.forEach(d => { dims[d.id] = 100 * d.items.reduce((a, i) => a + (marks[i.id] ? 1 : 0), 0) / d.items.length; });
    const wsum = core.reduce((a, d) => a + d.weight, 0);
    const csi = core.reduce((a, d) => a + dims[d.id] * d.weight, 0) / wsum;
    const tmi = mod.length ? 100 * mod.reduce((a, i) => a + (marks[i.id] ? 1 : 0), 0) / mod.length : 0;
    const tsc = FW().core_share * csi + FW().module_share * tmi;
    return { dims, CSI: r1(csi), TMI: r1(tmi), TSC: r1(tsc), raw: tsc };
  }
  const bandOf = v => (FW().bands.slice().sort((a, b) => b[0] - a[0]).find(b => v >= b[0]) || [0, 'Emerging'])[1];
  const peers = L => D.libraries.filter(x => x.type === L.type);
  const placeOf = (L, v) => 1 + peers(L).filter(x => x.key !== L.key && x.TSC > v).length;

  function allItems(L) {
    const out = [];
    D.core.forEach(d => d.items.forEach(i => out.push({ id: i.id, label: i.label, hi: i.hi, dim: d.id, gain: FW().core_share * d.weight / D.core.reduce((a, x) => a + x.weight, 0) * 100 / d.items.length })));
    modItems(L).forEach(i => out.push({ id: i.id, label: i.label, hi: i.hi, dim: 'MOD', gain: FW().module_share * 100 / modItems(L).length }));
    const P = peers(L);
    out.forEach(it => { it.peer = P.filter(x => x.marks && x.marks[it.id]).length / P.length; });
    return out;
  }
  const dimLabel = id => id === 'MOD' ? tr('Academic library module', 'शैक्षणिक पुस्तकालय मॉड्यूल') : dimName(D.core.find(d => d.id === id));

  function readAdd() {
    const q = new URLSearchParams((location.hash.split('?')[1] || ''));
    return (q.get('add') || '').split(',').filter(Boolean);
  }

  function strip(L, now, proj) {
    const P = peers(L), W = 640, H = 92, x = v => 20 + (W - 40) * v / 100;
    const zones = [[0, 45, 'Emerging'], [45, 60, 'Developing'], [60, 75, 'Strong'], [75, 100, 'Exemplary']];
    const dots = P.filter(p => p.key !== L.key).map((p, i) => `<circle cx="${x(p.TSC).toFixed(1)}" cy="${(46 + ((i * 7) % 15) - 7).toFixed(1)}" r="3" fill="#8a8579" fill-opacity=".55"/>`).join('');
    const moved = proj !== now;
    return `<svg class="pl-strip" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(tr(`Scores of the ${P.length} libraries in the peer group. This library: ${fmt(now)} now${moved ? ', ' + fmt(proj) + ' projected' : ''}.`, `समूह के ${P.length} पुस्तकालयों के स्कोर। यह पुस्तकालय: अभी ${fmt(now)}${moved ? ', अनुमानित ' + fmt(proj) : ''}।`))}">
      ${zones.map(z => `<rect x="${x(z[0])}" y="22" width="${x(z[1]) - x(z[0])}" height="48" fill="${BCOL[z[2]]}" fill-opacity=".10"/><text x="${(x(z[0]) + x(z[1])) / 2}" y="16" text-anchor="middle" class="pl-zt">${LANG === 'hi' ? BH[z[2]] : z[2]}</text>`).join('')}
      ${[45, 60, 75].map(t => `<line x1="${x(t)}" x2="${x(t)}" y1="22" y2="70" stroke="#aeb5c2" stroke-dasharray="3 3"/>`).join('')}
      ${dots}
      ${moved ? `<line x1="${x(now)}" x2="${x(proj)}" y1="46" y2="46" stroke="#D08A2E" stroke-width="2.5" marker-end="url(#pl-arr)"/>` : ''}
      <defs><marker id="pl-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#D08A2E"/></marker></defs>
      <circle cx="${x(now)}" cy="46" r="7" fill="#fff" stroke="#1a4480" stroke-width="3"/>
      ${moved ? `<circle cx="${x(proj)}" cy="46" r="7" fill="#D08A2E" stroke="#7a4d12" stroke-width="1.5"/>` : ''}
      ${[0, 25, 50, 75, 100].map(t => `<text x="${x(t)}" y="86" text-anchor="middle" class="pl-ax">${t}</text>`).join('')}
    </svg>`;
  }

  function tab(L) {
    return `<div class="pl" data-plan="${esc(L.key)}">
    <div class="card pl-head"><h2>${tr('Score planner', 'स्कोर योजनाकार')}</h2>
      <p class="small">${tr('Tick a service the library already offers or plans to publish. The score, band and place below are worked out again at once with the published rule; every other library is held at its current score.', 'वह सेवा चुनें जो पुस्तकालय पहले से देता है या प्रकाशित करने वाला है। नीचे स्कोर, श्रेणी और स्थान प्रकाशित नियम से तुरंत फिर निकाले जाते हैं; अन्य सभी पुस्तकालय अपने वर्तमान स्कोर पर रखे जाते हैं।')}</p>
      <div class="pl-tiles" aria-live="polite" data-pl="tiles"></div>
      <div data-pl="strip"></div>
      <div class="pl-legend tiny muted"><span><i class="pl-k pl-k--now"></i>${tr('now', 'अभी')}</span><span><i class="pl-k pl-k--proj"></i>${tr('projected', 'अनुमानित')}</span><span><i class="pl-k pl-k--peer"></i>${tr('other libraries in the group', 'समूह के अन्य पुस्तकालय')}</span></div>
      <div class="pl-actions"><button type="button" class="btn btn--sm btn--pri" data-pl="route">${tr('Show the shortest route to the next band', 'अगली श्रेणी का सबसे छोटा मार्ग दिखाएँ')}</button><button type="button" class="btn btn--sm" data-pl="reset">${tr('Clear', 'साफ़ करें')}</button><button type="button" class="btn btn--sm" data-pl="copy">${tr('Copy link to this plan', 'इस योजना का लिंक कॉपी करें')}</button><span class="tiny muted" data-pl="msg" role="status"></span></div>
    </div>
    <div class="grid g2 pl-grid">
      <div class="card"><h2>${tr('Checks not yet found', 'अभी तक न मिली जाँचें')} <span class="tiny muted" data-pl="count"></span></h2>
        <label class="small pl-sort">${tr('Order', 'क्रम')} <select data-pl="sort"><option value="gain">${tr('Most points first', 'सबसे अधिक अंक पहले')}</option><option value="peer">${tr('Most common among peers first', 'समूह में सबसे सामान्य पहले')}</option><option value="dim">${tr('By dimension', 'आयाम के अनुसार')}</option></select></label>
        <ul class="pl-list" data-pl="list"></ul></div>
      <div>
        <div class="card"><h2>${tr('Dimension profile', 'आयाम प्रोफ़ाइल')}</h2><p class="tiny muted">${tr('Bar: this library (gold part = projected gain). Tick: median of the peer group.', 'पट्टी: यह पुस्तकालय (सुनहरा भाग = अनुमानित वृद्धि)। चिह्न: समूह की माध्यिका।')}</p><div data-pl="dims"></div></div>
        <div class="card"><h2>${tr('Libraries just above', 'ठीक ऊपर के पुस्तकालय')}</h2><p class="tiny muted">${tr('Checks they show that this library does not. Select one to add it to the plan.', 'वे जाँचें जो उनके पृष्ठों पर हैं पर इस पुस्तकालय पर नहीं। योजना में जोड़ने के लिए चुनें।')}</p><div data-pl="above"></div></div>
      </div>
    </div>
    <p class="small muted pl-note">${tr('A projection is not a score. A mark is given only when the service is shown on the library\'s own public pages at the next reading, under the same rule for every library. To have a page read sooner, send it through', 'अनुमान स्कोर नहीं है। अंक तभी मिलता है जब सेवा अगली रीडिंग में पुस्तकालय के अपने सार्वजनिक पृष्ठों पर दिखे, हर पुस्तकालय पर एक ही नियम से। पृष्ठ जल्दी पढ़वाने के लिए उसे भेजें:')} <a href="#/reply?lib=${esc(L.key)}">${tr('the reply form', 'उत्तर प्रपत्र')}</a>. ${tr('To read a page now, use', 'अभी कोई पृष्ठ पढ़ने के लिए उपयोग करें:')} <a href="#/measure">${tr('Live measure', 'तत्काल मापन')}</a>.</p>
    </div>`;
  }

  function wire(L) {
    const root = document.querySelector(`[data-plan="${L.key}"]`); if (!root) return;
    const q = s => root.querySelector(`[data-pl="${s}"]`);
    const items = allItems(L), miss = items.filter(i => !L.marks[i.id]);
    const valid = new Set(miss.map(i => i.id));
    let sel = new Set(readAdd().filter(i => valid.has(i)));
    const P = peers(L);
    const med = id => { const v = P.map(p => p.dims[id]).sort((a, b) => a - b); const n = v.length; return n % 2 ? v[(n - 1) / 2] : (v[n / 2 - 1] + v[n / 2]) / 2; };
    const base = score(L.marks, L.module);
    const total = items.length;

    function marks() { const m = Object.assign({}, L.marks); sel.forEach(i => { m[i] = 1; }); return m; }
    function syncUrl() {
      const p = new URLSearchParams((location.hash.split('?')[1] || '')); p.set('tab', 'planner');
      if (sel.size) p.set('add', [...sel].join(',')); else p.delete('add');
      history.replaceState(null, '', '#/library/' + L.key + '?' + p.toString().replace(/%2C/g, ','));
    }
    function list() {
      const s = q('sort').value; const order = D.core.map(d => d.id).concat(['MOD']);
      const arr = miss.slice().sort((a, b) => s === 'peer' ? (b.peer - a.peer || b.gain - a.gain) : s === 'dim' ? (order.indexOf(a.dim) - order.indexOf(b.dim) || b.gain - a.gain) : (b.gain - a.gain || b.peer - a.peer));
      let last = '';
      q('list').innerHTML = arr.map(it => {
        const h = s === 'dim' && it.dim !== last ? `<li class="pl-dh">${esc(dimLabel(it.dim))}</li>` : ''; last = it.dim;
        return h + `<li class="pl-it${sel.has(it.id) ? ' is-on' : ''}"><label><input type="checkbox" value="${it.id}"${sel.has(it.id) ? ' checked' : ''}><span class="pl-lab"><b>${esc(lab(it))}</b><span class="tiny muted">${it.id} · ${esc(dimLabel(it.dim))}</span></span><span class="pl-gain">+${it.gain.toFixed(2)}</span></label><span class="pl-peer" title="${esc(tr('Share of peer libraries showing this check', 'यह जाँच दिखाने वाले समूह पुस्तकालयों का अनुपात'))}"><span style="width:${Math.round(it.peer * 100)}%"></span></span><span class="tiny muted pl-pp">${Math.round(it.peer * 100)}% ${tr('of peers', 'समूह में')} · <a href="#/item/${it.id}">${tr('what counts', 'क्या मान्य है')}</a></span></li>`;
      }).join('') || `<li class="small">${tr('Every check was found. Nothing to add.', 'सभी जाँचें मिलीं। जोड़ने को कुछ नहीं।')}</li>`;
      q('count').textContent = `(${miss.length})`;
      q('list').querySelectorAll('input').forEach(c => c.onchange = () => { c.checked ? sel.add(c.value) : sel.delete(c.value); update(); });
    }
    function update() {
      const S = score(marks(), L.module), dv = r1(S.TSC - L.TSC);
      const pNow = L.rank, pNew = placeOf(L, S.TSC), bNow = L.band, bNew = bandOf(S.TSC);
      const met = items.filter(i => L.marks[i.id]).length;
      q('tiles').innerHTML = `
        <div><span>${tr('Score', 'स्कोर')}</span><b>${fmt(L.TSC)}${sel.size ? ` <i>→</i> ${fmt(S.TSC)}` : ''}</b>${sel.size ? `<em class="pl-up">+${fmt(dv)}</em>` : ''}</div>
        <div><span>${tr('Band', 'श्रेणी')}</span><b>${band(bNow)}${bNew !== bNow ? ` <i>→</i> ${band(bNew)}` : ''}</b></div>
        <div><span>${tr('Place in peer group', 'समूह में स्थान')}</span><b>#${pNow}${sel.size && pNew !== pNow ? ` <i>→</i> #${pNew}` : ''}</b><em>${tr(`of ${P.length}`, `${P.length} में`)}</em></div>
        <div><span>${tr('Checks met', 'पूरी जाँचें')}</span><b>${met}${sel.size ? ` <i>→</i> ${met + sel.size}` : ''}</b><em>${tr(`of ${total}`, `${total} में`)}</em></div>`;
      q('strip').innerHTML = strip(L, L.TSC, S.TSC);
      q('dims').innerHTML = D.core.map(d => {
        const a = base.dims[d.id], b = S.dims[d.id], m = med(d.id);
        return `<div class="pl-dim"><span class="small">${esc(dimName(d))}</span><span class="pl-bar" role="img" aria-label="${esc(`${dimName(d)}: ${fmt(a, 0)}%${b > a ? ' → ' + fmt(b, 0) + '%' : ''}; ${tr('peer median', 'समूह माध्यिका')} ${fmt(m, 0)}%`)}"><span class="pl-b0" style="width:${a}%"></span><span class="pl-b1" style="left:${a}%;width:${b - a}%"></span><span class="pl-med" style="left:${m}%"></span></span><span class="tiny pl-v">${fmt(b, 0)}%</span></div>`;
      }).join('');
      const above = P.filter(x => x.key !== L.key && x.TSC > L.TSC).sort((a, b) => a.TSC - b.TSC).slice(0, 3);
      q('above').innerHTML = above.length ? above.map(x => {
        const has = miss.filter(i => x.marks && x.marks[i.id]).sort((a, b) => b.gain - a.gain).slice(0, 8);
        return `<div class="pl-ab"><p class="small"><a href="#/library/${x.key}">${esc(x.short || x.name)}</a> · <b>${fmt(x.TSC)}</b> · #${x.rank}</p><div class="pl-chips">${has.map(i => `<button type="button" class="pl-chip${sel.has(i.id) ? ' is-on' : ''}" data-add="${i.id}" aria-pressed="${sel.has(i.id)}">${esc(lab(i))} +${i.gain.toFixed(2)}</button>`).join('') || `<span class="tiny muted">${tr('No check that this library lacks.', 'ऐसी कोई जाँच नहीं जो इस पुस्तकालय में न हो।')}</span>`}</div></div>`;
      }).join('') : `<p class="small">${tr('This library has the highest score in its peer group.', 'इस पुस्तकालय का स्कोर अपने समूह में सबसे अधिक है।')}</p>`;
      q('above').querySelectorAll('[data-add]').forEach(b => b.onclick = () => { const i = b.dataset.add; sel.has(i) ? sel.delete(i) : sel.add(i); list(); update(); });
      syncUrl();
    }
    q('sort').onchange = list;
    q('reset').onclick = () => { sel = new Set(); list(); update(); q('msg').textContent = ''; };
    q('route').onclick = () => {
      const nb = FW().bands.slice().sort((a, b) => a[0] - b[0]).find(b => b[0] > L.TSC);
      if (!nb) { q('msg').textContent = tr('Already in the top band.', 'पहले से शीर्ष श्रेणी में।'); return; }
      sel = new Set(); const arr = miss.slice().sort((a, b) => b.gain - a.gain || b.peer - a.peer);
      for (const it of arr) { if (score(marks(), L.module).TSC >= nb[0]) break; sel.add(it.id); }
      q('msg').textContent = tr(`${sel.size} ${sel.size === 1 ? 'check' : 'checks'} would reach ${nb[1]} (${nb[0]}).`, `${sel.size} ${sel.size === 1 ? 'जाँच' : 'जाँचें'} ${BH[nb[1]] || nb[1]} (${nb[0]}) तक ${sel.size === 1 ? 'पहुँचाएगी' : 'पहुँचाएँगी'}।`);
      list(); update();
    };
    q('copy').onclick = () => { const u = location.href; (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(() => { q('msg').textContent = tr('Link copied.', 'लिंक कॉपी हुआ।'); }, () => { q('msg').textContent = u; }); };
    list(); update();
  }
  window.LIBRAPlan = { tab, wire, score };
})();
