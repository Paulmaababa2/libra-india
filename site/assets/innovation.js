/* LIBRA India 4.1: Innovation and emerging practices tab of each library profile (#/library/<id>?tab=innov).
   Data: data/innov/<key>.json (one file per library, loaded only when the tab opens) and data/innov/_summary.json
   (lexicon, stage cues and peer counts). Every item is a verbatim excerpt from a page already listed under
   "Pages read", with its URL and retrieval time. Stages are set only by explicit wording in the same sentence.
   Nothing here changes a score, a rank or a check mark. */
(function () {
  'use strict';
  const CACHE = {}; let SUMM = null;
  const ST = ['planned', 'experimental', 'operational', 'integrated', 'impact'];
  const AB = { pla: 'planned', exp: 'experimental', ope: 'operational', int: 'integrated', imp: 'impact' };
  const STL = {
    planned: () => tr('Planned', 'नियोजित'), experimental: () => tr('Experimental', 'प्रायोगिक'),
    operational: () => tr('Operational', 'संचालित'), integrated: () => tr('Integrated', 'एकीकृत'),
    impact: () => tr('Impact demonstrated', 'प्रभाव प्रदर्शित')
  };
  const STD = {
    planned: () => tr('The source states an intention, objective, plan or procurement notice.', 'स्रोत में इरादा, उद्देश्य, योजना या क्रय सूचना दी गई है।'),
    experimental: () => tr('The source describes a pilot, trial or test phase.', 'स्रोत में पायलट, परीक्षण या प्रायोगिक चरण का वर्णन है।'),
    operational: () => tr('The service is described or linked as available.', 'सेवा उपलब्ध रूप में वर्णित या लिंक की गई है।'),
    integrated: () => tr('The source states that it works with other systems, for example single sign-on, institute login or the catalogue.', 'स्रोत के अनुसार यह अन्य प्रणालियों के साथ जुड़ी है, जैसे सिंगल साइन-ऑन, संस्थान लॉगिन या कैटलॉग।'),
    impact: () => tr('The source reports a usage or participation figure for the service.', 'स्रोत में सेवा के उपयोग या सहभागिता का आँकड़ा दिया गया है।')
  };
  const ord = s => ST.indexOf(s);
  const svcName = s => LANG === 'hi' ? s.hi : s.en;
  const date = u => (u || '').slice(0, 10);
  const pill = st => `<span class="inv-st inv-st--${st}">${STL[st]()}</span>`;
  async function getJSON(u) {
    if (CACHE[u]) return CACHE[u];
    const r = await fetch(u); if (!r.ok) throw new Error('HTTP ' + r.status);
    return (CACHE[u] = await r.json());
  }
  function mark(text, term) {
    const t = esc(text), k = esc(term || '');
    if (!k) return t;
    const i = t.toLowerCase().indexOf(k.toLowerCase());
    return i < 0 ? t : t.slice(0, i) + '<mark>' + t.slice(i, i + k.length) + '</mark>' + t.slice(i + k.length);
  }
  const handLbl = h => h === 'correct' ? tr('Checked by hand: confirmed', 'हाथ से जाँचा गया: पुष्ट')
    : h === 'weak' ? tr('Checked by hand: mention only', 'हाथ से जाँचा गया: केवल उल्लेख') : '';
  const ctxLbl = c => c === 'link' ? tr('Link or menu item only', 'केवल लिंक या मेनू प्रविष्टि') : tr('Described in text', 'पाठ में वर्णित');

  function peersOf(L) { return D.libraries.filter(x => x.type === L.type && x.key !== L.key); }
  function bestPeer(L, sid) {
    let best = null;
    for (const p of peersOf(L)) {
      const s = (SUMM.lib[p.key] || {})[sid]; if (!s) continue;
      const o = ord(AB[s]); if (o < 2) continue;
      if (!best || o > best.o || (o === best.o && p.TSC > best.p.TSC)) best = { p, o };
    }
    return best;
  }
  function peerShare(L, sid) {
    const ps = peersOf(L); let k = 0;
    ps.forEach(p => { const s = (SUMM.lib[p.key] || {})[sid]; if (s && ord(AB[s]) >= 2) k++; });
    return { k, n: ps.length };
  }

  function tab(L) {
    return `<div id="innov-root" data-key="${esc(L.key)}" aria-live="polite"><div class="card"><p class="muted">${tr('Loading the innovation profile…', 'नवाचार प्रोफ़ाइल लोड हो रही है…')}</p></div></div>`;
  }

  function matrix(S, R) {
    const areas = S.areas;
    const rows = areas.map(([aid, aen, ahi]) => {
      const list = S.services.filter(s => s.area === aid);
      return `<tr class="inv-area"><th colspan="7" scope="colgroup">${esc(LANG === 'hi' ? ahi : aen)}</th></tr>` + list.map(s => {
        const v = R.services[s.id], st = v ? v.stage : null;
        const cells = ST.map(x => `<td class="inv-cell${st === x ? ' is-on' : ''}">${st === x ? `<span class="inv-dot inv-dot--${x}" aria-hidden="true"></span><span class="vh">${STL[x]()}</span>` : ''}</td>`).join('');
        return `<tr><th scope="row"><button type="button" class="linkbtn" data-inv-svc="${s.id}">${esc(svcName(s))}</button>${s.national ? ` <span class="tiny muted">${tr('national platform', 'राष्ट्रीय मंच')}</span>` : ''}</th>${cells}<td class="inv-cell">${st ? `<span class="tiny">${v.n} · ${v.prose ? tr('text', 'पाठ') : tr('links', 'लिंक')}</span>` : `<span class="tiny muted">${tr('not seen', 'नहीं दिखा')}</span>`}</td></tr>`;
      }).join('');
    }).join('');
    return `<div class="tblwrap"><table class="tbl inv-matrix"><caption class="vh">${tr('Innovation maturity matrix', 'नवाचार परिपक्वता मैट्रिक्स')}</caption><thead><tr><th scope="col">${tr('Service', 'सेवा')}</th>${ST.map(x => `<th scope="col" class="inv-cell"><button type="button" class="linkbtn" data-inv-stage="${x}" title="${esc(STD[x]())}">${STL[x]()}</button></th>`).join('')}<th scope="col" class="inv-cell">${tr('Mentions', 'उल्लेख')}</th></tr></thead><tbody>${rows}</tbody></table></div>`;
  }

  function explorer(S, R, f) {
    const items = [];
    S.services.forEach(s => { const v = R.services[s.id]; if (v) v.ev.forEach(e => items.push({ s, e })); });
    const q = (f.q || '').toLowerCase();
    const shown = items.filter(({ s, e }) => (!f.svc || s.id === f.svc) && (!f.stage || e.stage === f.stage) && (!f.ctx || e.ctx === f.ctx) && (!q || e.text.toLowerCase().includes(q) || svcName(s).toLowerCase().includes(q)));
    const opt = (v, l, cur) => `<option value="${v}"${cur === v ? ' selected' : ''}>${esc(l)}</option>`;
    return `<form class="inv-filter" data-inv-form role="search" aria-label="${esc(tr('Filter the evidence', 'प्रमाण छाँटें'))}">
      <label>${tr('Service', 'सेवा')}<select name="svc">${opt('', tr('All services', 'सभी सेवाएँ'), f.svc || '')}${S.services.filter(s => R.services[s.id]).map(s => opt(s.id, svcName(s), f.svc)).join('')}</select></label>
      <label>${tr('Stage', 'चरण')}<select name="stage">${opt('', tr('All stages', 'सभी चरण'), f.stage || '')}${ST.map(x => opt(x, STL[x](), f.stage)).join('')}</select></label>
      <label>${tr('Evidence type', 'प्रमाण का प्रकार')}<select name="ctx">${opt('', tr('All', 'सभी'), f.ctx || '')}${opt('prose', ctxLbl('prose'), f.ctx)}${opt('link', ctxLbl('link'), f.ctx)}</select></label>
      <label>${tr('Words', 'शब्द')}<input name="q" type="search" maxlength="60" value="${esc(f.q || '')}"></label>
      <button type="button" class="btn btn--sm" data-inv-clear>${tr('Clear', 'साफ़ करें')}</button></form>
      <p class="small muted" role="status">${tr(`${shown.length} of ${items.length} excerpts shown`, `${items.length} में से ${shown.length} अंश दिखाए गए`)}</p>
      ${shown.length ? `<ul class="inv-ev">${shown.map(({ s, e }) => `<li><div class="inv-ev__head"><b>${esc(svcName(s))}</b> ${pill(e.stage)} <span class="tiny muted">${ctxLbl(e.ctx)}${e.hand ? ' · ' + handLbl(e.hand) : ''}</span></div><q>${mark(e.text, e.term)}</q><div class="tiny muted"><a href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${esc(e.url.replace(/^https?:\/\/(www\.)?/, '').slice(0, 80))}</a> · ${esc(e.kind)} · ${tr('retrieved', 'प्राप्त')} ${esc(date(e.utc))}</div></li>`).join('')}</ul>` : `<p class="small">${tr('No excerpt matches these filters.', 'इन फ़िल्टरों से कोई अंश मेल नहीं खाता।')}</p>`}`;
  }

  function body(L, S, R, f) {
    const found = S.services.filter(s => R.services[s.id]);
    const byStage = ST.map(x => found.filter(s => R.services[s.id].stage === x).length);
    const tl = R.timeline.slice().sort((a, b) => a.y - b.y);
    const recent = R.timeline.filter(e => e.recent);
    const impact = [];
    found.forEach(s => R.services[s.id].ev.filter(e => e.stage === 'impact').forEach(e => impact.push({ s, e })));
    const peerRows = S.services.map(s => {
      const v = R.services[s.id], sh = peerShare(L, s.id), bp = bestPeer(L, s.id);
      const pct = sh.n ? Math.round(100 * sh.k / sh.n) : 0;
      return `<tr><th scope="row">${esc(svcName(s))}</th><td>${v ? pill(v.stage) : `<span class="tiny muted">${tr('not seen on the pages read', 'पढ़े गए पृष्ठों पर नहीं दिखा')}</span>`}</td><td class="num">${sh.k} / ${sh.n}</td><td><span class="bar inv-bar"><i style="width:${pct}%"></i></span></td><td class="small">${bp ? `<a href="#/library/${esc(bp.p.key)}?tab=innov">${esc(bp.p.short || bp.p.name)}</a> (${STL[ST[bp.o]]()})` : '–'}</td></tr>`;
    }).join('');
    const opps = S.services.map(s => ({ s, v: R.services[s.id], sh: peerShare(L, s.id), bp: bestPeer(L, s.id) }))
      .filter(x => (!x.v || ord(x.v.stage) < 2) && x.sh.n >= 3 && x.sh.k / x.sh.n >= 0.3)
      .sort((a, b) => b.sh.k / b.sh.n - a.sh.k / a.sh.n).slice(0, 6);
    const checks = [...new Set(S.services.flatMap(s => s.checks))];
    return `
    <div class="card"><h2>${tr('Innovation and emerging practices', 'नवाचार एवं उभरती प्रथाएँ')}</h2>
      <p>${tr(`${found.length} of the ${S.services.length} tracked services have evidence on the ${R.pages.length} pages read for this library.`, `इस पुस्तकालय के लिए पढ़े गए ${R.pages.length} पृष्ठों पर ${S.services.length} ट्रैक की गई सेवाओं में से ${found.length} का प्रमाण मिला।`)} ${ST.map((x, i) => byStage[i] ? `${STL[x]()}: <b>${byStage[i]}</b>` : '').filter(Boolean).join(' · ')}</p>
      <p class="small muted">${tr('Read from the pages already captured for this library. Equivalent wording is grouped under one service (for example MyLOFT, Knimbus, EZproxy, OpenAthens and INFED all count as remote access). A stage is assigned only when the same sentence says so. This profile does not change the LIBRA score, rank or check marks.', 'इस पुस्तकालय के पहले से संगृहीत पृष्ठों से पढ़ा गया। समान अर्थ वाले शब्द एक सेवा में समूहित हैं (जैसे MyLOFT, Knimbus, EZproxy, OpenAthens और INFED सभी दूरस्थ पहुँच गिने जाते हैं)। चरण तभी दिया जाता है जब वही वाक्य ऐसा कहे। यह प्रोफ़ाइल LIBRA अंक, स्थान या जाँच-चिह्न नहीं बदलती।')}</p>
      <details class="small"><summary>${tr('What the stages mean', 'चरणों का अर्थ')}</summary><dl class="inv-dl">${ST.map(x => `<dt>${pill(x)}</dt><dd>${STD[x]()}</dd>`).join('')}</dl><p class="tiny muted">${tr('A service that is not seen is not shown as absent: it may exist without being published on these pages.', 'जो सेवा नहीं दिखी उसे अनुपस्थित नहीं माना गया: वह इन पृष्ठों पर प्रकाशित हुए बिना भी हो सकती है।')}</p></details></div>
    <div class="card"><h2>${tr('Maturity matrix', 'परिपक्वता मैट्रिक्स')}</h2><p class="small muted">${tr('The highest stage with evidence is marked. Select a service or a stage to filter the evidence explorer below.', 'प्रमाण सहित सर्वोच्च चरण चिह्नित है। नीचे प्रमाण-अन्वेषक छाँटने के लिए कोई सेवा या चरण चुनें।')}</p>${matrix(S, R)}</div>
    <div class="grid g2">
      <div class="card"><h2>${tr('Recently introduced', 'हाल में आरंभ')}</h2>${recent.length ? `<ul class="inv-tl">${recent.map(e => `<li><b class="num">${e.y}</b> <span>${esc(svcName(S.services.find(s => s.id === e.sid)))}</span> <span class="tiny muted">(${esc(e.verb)})</span><q>${esc(e.text.slice(0, 220))}</q><a class="tiny" href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${tr('source', 'स्रोत')}</a></li>`).join('')}</ul>` : `<p class="small">${tr('No service introduced in 2024 or later is dated on the pages read.', 'पढ़े गए पृष्ठों पर 2024 या उसके बाद आरंभ की गई किसी सेवा की तिथि नहीं मिली।')}</p>`}</div>
      <div class="card"><h2>${tr('Documented outcomes and service impact', 'प्रलेखित परिणाम एवं सेवा प्रभाव')}</h2>${impact.length ? `<ul class="inv-tl">${impact.map(({ s, e }) => `<li><span>${esc(svcName(s))}</span><q>${mark(e.text, e.term)}</q><a class="tiny" href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${tr('source', 'स्रोत')}</a></li>`).join('')}</ul>` : `<p class="small">${tr('No usage or participation figure for these services was found on the pages read.', 'पढ़े गए पृष्ठों पर इन सेवाओं के उपयोग या सहभागिता का कोई आँकड़ा नहीं मिला।')}</p>`}</div>
    </div>
    <div class="card"><h2>${tr('Implementation timeline', 'कार्यान्वयन समय-रेखा')}</h2><p class="small muted">${tr('Only years that a source ties to a verb such as introduced, launched, installed, since, held or organised. Events (held, organised) are shown as they are stated.', 'केवल वे वर्ष जिन्हें स्रोत ने आरंभ, स्थापित, से, आयोजित जैसी क्रिया से जोड़ा है। कार्यक्रम जैसे लिखे हैं वैसे दिखाए गए हैं।')}</p>${tl.length ? `<ol class="inv-tl inv-tl--line">${tl.map(e => `<li><b class="num">${e.y}</b> <span>${esc(svcName(S.services.find(s => s.id === e.sid)))}</span> <span class="tiny muted">(${esc(e.verb)})</span><q>${esc(e.text.slice(0, 240))}</q><a class="tiny" href="${esc(e.url)}" target="_blank" rel="noopener noreferrer">${tr('source', 'स्रोत')}</a></li>`).join('')}</ol>` : `<p class="small">${tr('No dated implementation was found on the pages read.', 'पढ़े गए पृष्ठों पर कोई दिनांकित कार्यान्वयन नहीं मिला।')}</p>`}</div>
    <div class="card" id="inv-explorer"><h2>${tr('Evidence explorer', 'प्रमाण अन्वेषक')}</h2><div data-inv-ex>${explorer(S, R, f)}</div></div>
    <div class="card"><h2>${tr('Comparison with peer libraries', 'समकक्ष पुस्तकालयों से तुलना')}</h2><p class="small muted">${tr(`Peers are the other scored libraries in ${groupName(L.type)}. A peer is counted when the service is at least operational on its pages read.`, `समकक्ष ${groupName(L.type)} के अन्य अंकित पुस्तकालय हैं। किसी समकक्ष को तब गिना जाता है जब उसके पढ़े गए पृष्ठों पर सेवा कम से कम संचालित हो।`)}</p><div class="tblwrap"><table class="tbl"><caption class="vh">${tr('Peer comparison', 'समकक्ष तुलना')}</caption><thead><tr><th scope="col">${tr('Service', 'सेवा')}</th><th scope="col">${tr('This library', 'यह पुस्तकालय')}</th><th scope="col" class="num">${tr('Peers with evidence', 'प्रमाण वाले समकक्ष')}</th><th scope="col"><span class="vh">${tr('Share', 'अनुपात')}</span></th><th scope="col">${tr('Example peer', 'उदाहरण समकक्ष')}</th></tr></thead><tbody>${peerRows}</tbody></table></div></div>
    <div class="card"><h2>${tr('Opportunities for further development', 'आगे विकास के अवसर')}</h2>${opps.length ? `<ul class="inv-opp">${opps.map(x => `<li><b>${esc(svcName(x.s))}</b><span class="small">${tr(`Seen at ${x.sh.k} of ${x.sh.n} peers; ${x.v ? 'only ' + STL[x.v.stage]().toLowerCase() + ' here' : 'not found on the pages read for this library'}.`, `${x.sh.n} में से ${x.sh.k} समकक्षों पर दिखी; ${x.v ? 'यहाँ केवल ' + STL[x.v.stage]() : 'इस पुस्तकालय के पढ़े गए पृष्ठों पर नहीं मिली'}।`)} ${x.bp ? `${tr('See how', 'देखें')} <a href="#/library/${esc(x.bp.p.key)}?tab=innov">${esc(x.bp.p.short || x.bp.p.name)}</a> ${tr('describes it.', 'इसका वर्णन कैसे करता है।')}` : ''}</span></li>`).join('')}</ul><p class="tiny muted">${tr('Based on what peers publish (at least 30% of peers). If the library already offers the service, publishing it on the library pages is the step that makes it visible.', 'समकक्ष जो प्रकाशित करते हैं उसके आधार पर (कम से कम 30% समकक्ष)। यदि पुस्तकालय यह सेवा पहले से देता है, तो पुस्तकालय पृष्ठों पर इसे प्रकाशित करना ही इसे दृश्य बनाता है।')}</p>` : `<p class="small">${tr('No service is seen at 30% or more of peers without also being seen here.', 'ऐसी कोई सेवा नहीं जो 30% या अधिक समकक्षों पर दिखे और यहाँ न दिखे।')}</p>`}</div>
    <div class="card"><h2>${tr('Retrieval and verification', 'प्राप्ति एवं सत्यापन')}</h2>
      <ul class="small"><li>${tr('Pages read', 'पढ़े गए पृष्ठ')}: <b>${R.pages.length}</b> (<a href="#/library/${esc(L.key)}?tab=pages">${tr('list', 'सूची')}</a>)</li>
      <li>${tr('First and last successful retrieval', 'पहली और अंतिम सफल प्राप्ति')}: <b>${esc(date(R.retrieved_first))}</b> – <b>${esc(date(R.retrieved_last))}</b></li>
      <li>${tr('Extraction run', 'निष्कर्षण')}: <b>${esc(R.extracted)}</b> · ${tr('automated; items marked "checked by hand" were read by a person', 'स्वचालित; "हाथ से जाँचा गया" चिह्नित प्रविष्टियाँ व्यक्ति द्वारा पढ़ी गईं')}</li>
      <li>${tr('Related LIBRA checks', 'संबंधित LIBRA जाँच')}: ${checks.map(c => `${esc(c)} ${L.marks[c] ? '✓' : '–'}`).join(' · ')}</li></ul>
      <p><button type="button" class="btn btn--sm" data-inv-live>${tr('Read the library home page again now', 'पुस्तकालय मुखपृष्ठ अभी फिर से पढ़ें')}</button></p><div data-inv-live-out class="small" role="status"></div>
      <p class="tiny muted">${tr('The live reading uses the same rules on one page through a third-party reader (r.jina.ai or api.allorigins.win). It is shown here only and is not stored.', 'लाइव पठन तृतीय-पक्ष रीडर (r.jina.ai या api.allorigins.win) से एक पृष्ठ पर यही नियम लागू करता है। यह केवल यहाँ दिखता है और संगृहीत नहीं होता।')}</p></div>`;
  }

  // the same rules as india/v42/innov_extract.py, applied in the browser to one live page
  function liveExtract(S, raw, url) {
    const re = (p) => new RegExp(p, 'i');
    let t = raw.replace(/!\[[^\]]*\]\([^)]*\)/g, ' ').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/https?:\/\/\S+/g, ' ').replace(/[#*_`>|]+/g, ' ').replace(/\s+/g, ' ');
    const FW = /\b(the|of|and|to|is|are|was|were|for|with|in|by|on|from|has|have|can|be|this|which|its|their|through|at|an|a)\b/gi;
    const prose = x => { const w = x.match(/[A-Za-z][A-Za-z'-]*/g) || []; return w.length >= 6 && (x.match(FW) || []).length / w.length >= 0.12; };
    const sentence = (a, b) => { let s = a; while (s > 0 && a - s < 320 && !('.!?;'.includes(t[s - 1]) && t[s] === ' ')) s--; let e = b; while (e < t.length && e - b < 320 && !('.!?;'.includes(t[e]) && (t[e + 1] === ' ' || t[e + 1] === undefined))) e++; return t.slice(s, e + 1).trim(); };
    const NAT = S.services.filter(s => s.national).map(s => s.id);
    const out = {};
    for (const s of S.services) {
      const rx = new RegExp(s.rx, 'gi'); let m;
      while ((m = rx.exec(t))) {
        const sen = sentence(m.index, m.index + m[0].length);
        if (re(S.neg).test(sen) || (S.excl[s.id] && re(S.excl[s.id]).test(sen)) || re(S.cite).test(sen)) continue;
        if (!NAT.includes(s.id) && re(S.extdesc).test(sen)) continue;
        if (['ai', 'maker', 'media'].includes(s.id) && !re(S.libctx).test(sen)) continue;
        const near = t.slice(Math.max(0, m.index - 170), m.index + m[0].length + 170);
        if (!(re(S.libctx).test(sen) || (prose(sen) && re(S.liburl).test(url)) || (re(S.libctx).test(near) && re(S.liburl).test(url)))) continue;
        let st = 'operational';
        if (prose(sen)) for (const k of ['impact', 'integrated', 'planned', 'experimental']) { if (k === 'impact' && re(S.impact_excl).test(sen)) continue; if (re(S.cues[k]).test(sen)) { st = k; break; } }
        if (!out[s.id] || ord(st) > ord(out[s.id])) out[s.id] = st;
      }
    }
    return out;
  }

  async function wire(L) {
    const root = document.getElementById('innov-root'); if (!root) return;
    let R;
    try { [SUMM, R] = await Promise.all([getJSON('data/innov/_summary.json'), getJSON('data/innov/' + encodeURIComponent(L.key) + '.json')]); }
    catch (e) { root.innerHTML = `<div class="card"><h2>${tr('Innovation profile not available', 'नवाचार प्रोफ़ाइल उपलब्ध नहीं')}</h2><p>${tr('The innovation data could not be loaded', 'नवाचार डेटा लोड नहीं हो सका')} (${esc(e.message)}). ${tr('Reload the page to try again.', 'फिर से प्रयास के लिए पृष्ठ पुनः लोड करें।')}</p></div>`; return; }
    if (!document.getElementById('innov-root') || root.dataset.key !== L.key) return;
    const f = { svc: '', stage: '', ctx: '', q: '' };
    root.innerHTML = body(L, SUMM, R, f);
    const ex = root.querySelector('[data-inv-ex]');
    const redraw = () => { ex.innerHTML = explorer(SUMM, R, f); bindForm(); };
    function bindForm() {
      const fm = ex.querySelector('[data-inv-form]');
      fm.querySelectorAll('select').forEach(el => el.onchange = () => { f[el.name] = el.value; redraw(); ex.querySelector(`[name=${el.name}]`).focus(); });
      const q = fm.querySelector('[name=q]'); let tm;
      q.oninput = () => { clearTimeout(tm); tm = setTimeout(() => { f.q = q.value.trim(); const pos = q.selectionStart; redraw(); const q2 = ex.querySelector('[name=q]'); q2.focus(); try { q2.setSelectionRange(pos, pos); } catch (e) { } }, 250); };
      fm.querySelector('[data-inv-clear]').onclick = () => { f.svc = f.stage = f.ctx = f.q = ''; redraw(); };
    }
    bindForm();
    const go = () => document.getElementById('inv-explorer').scrollIntoView({ behavior: 'smooth', block: 'start' });
    root.querySelectorAll('[data-inv-svc]').forEach(b => b.onclick = () => { f.svc = b.dataset.invSvc; f.stage = ''; redraw(); go(); });
    root.querySelectorAll('[data-inv-stage]').forEach(b => b.onclick = () => { f.stage = b.dataset.invStage; f.svc = ''; redraw(); go(); });
    const lb = root.querySelector('[data-inv-live]'), lo = root.querySelector('[data-inv-live-out]');
    lb.onclick = async () => {
      lb.disabled = true; lo.textContent = tr('Reading ', 'पढ़ा जा रहा है: ') + L.url + ' …';
      try {
        const T = await LIBRAMeasure.fetchText(L.url); const live = liveExtract(SUMM, T, L.url);
        const ids = Object.keys(live), stored = Object.keys(R.services);
        const newer = ids.filter(i => !stored.includes(i)), up = ids.filter(i => stored.includes(i) && ord(live[i]) > ord(R.services[i].stage));
        const nm = i => esc(svcName(SUMM.services.find(s => s.id === i)));
        lo.innerHTML = `<p>${tr(`Live reading of one page: ${ids.length} services seen.`, `एक पृष्ठ का लाइव पठन: ${ids.length} सेवाएँ दिखीं।`)} ${newer.length ? tr('Not in the stored profile', 'संगृहीत प्रोफ़ाइल में नहीं') + ': ' + newer.map(nm).join(', ') + '.' : ''} ${up.length ? tr('At a higher stage than stored', 'संगृहीत से उच्च चरण पर') + ': ' + up.map(i => nm(i) + ' (' + STL[live[i]]() + ')').join(', ') + '.' : ''} ${!newer.length && !up.length ? tr('Nothing new compared with the stored profile.', 'संगृहीत प्रोफ़ाइल की तुलना में कुछ नया नहीं।') : ''}</p><p class="tiny muted">${tr('Provisional: the stored profile changes only at the next full capture.', 'अनंतिम: संगृहीत प्रोफ़ाइल केवल अगले पूर्ण संग्रह पर बदलती है।')}</p>`;
      } catch (e) { lo.textContent = tr('The page could not be read now', 'पृष्ठ अभी पढ़ा नहीं जा सका') + ' (' + e.message + '). ' + tr('The stored profile is unchanged.', 'संगृहीत प्रोफ़ाइल अपरिवर्तित है।'); }
      finally { lb.disabled = false; }
    };
  }
  window.LIBRAInnov = { tab, wire, liveExtract };
})();
