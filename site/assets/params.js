/* LIBRA India: parameters page, parameter tab on each library profile, and parameter heads on the ranking score card.
   The five heads regroup the eleven dimensions (weights unchanged), so scores and ranks are exactly as published.
   NIRF-linked indicators are reported for every scored library and are not weighted. All values come from libra.json. */
(function () {
  'use strict';
  const HC = { LRA: '#1a4480', RSV: '#a2482a', ILO: '#8f5a10', OAI: '#2f6f8f', TPS: '#5b4b8a' };
  const heads = () => D.heads || [];
  const hn = h => LANG === 'hi' ? h.hi : h.name;
  const hnirf = h => LANG === 'hi' ? h.nirf_hi : h.nirf;
  const nl = n => LANG === 'hi' ? n.hi : n.label;
  const dim = id => D.core.find(d => d.id === id);
  const NOT_HI = [
    ['पीआर धारणा सर्वेक्षण', 'राय सर्वेक्षण सेवा के बजाय प्रतिष्ठा और आकार को पुरस्कृत करते हैं; LIBRA केवल प्रकाशित साक्ष्य का उपयोग करता है। LibQUAL+ शैली का सर्वेक्षण अलग और बिना रैंक के रहता है।'],
    ['एसएस विद्यार्थी संख्या, एफएसआर संकाय-विद्यार्थी अनुपात, एफक्यूई संकाय योग्यता', 'ये संस्थान को मापते हैं, उसके पुस्तकालय को नहीं।'],
    ['एफआरयू प्रति विद्यार्थी व्यय', 'हर पुस्तकालय इसे एक ही रूप में प्रकाशित नहीं करता; इसके स्थान पर पुस्तकालय बजट का प्रकटीकरण दर्ज किया जाता है (N3)।'],
    ['पीयू, क्यूपी प्रकाशन एवं उद्धरण', 'ये संकाय के शोध-उत्पादन को मापते हैं। LIBRA पुस्तकालय की भूमिका रखता है: रिपॉज़िटरी, शोधकर्ता प्रोफ़ाइल और शोध-मापन सहायता (D4, D5)।'],
    ['पीएसडीजी एसडीजी प्रकाशन', 'पाठ-नियम के रूप में परखा गया; अधिकांश मिलान संस्थागत मेनू या प्रकाशन शीर्षक थे, इसलिए नहीं अपनाया गया।'],
    ['पुस्तकालय द्वारा एनआईआरएफ या नैक आँकड़े', 'पाठ-नियम के रूप में परखा गया; अधिकांश मिलान संस्थान-व्यापी नैक मेनू थे, इसलिए नहीं अपनाया गया।'],
    ['जीयूई, जीपीएचडी परीक्षा एवं पीएचडी परिणाम', 'ये संस्थागत परिणाम हैं; पुस्तकालय का भाग (शोधगंगा शोध-प्रबंध सहायता) पहले से जाँच RS6 है।'],
    ['पीसीएस दिव्यांग विद्यार्थियों हेतु सुविधाएँ', 'जाँच X1 (सुगम्यता एवं सहायक तकनीक) द्वारा पहले से मापा जाता है।'],
    ['आरडी, डब्ल्यूडी क्षेत्रीय एवं महिला विविधता', 'ये विद्यार्थी-समूह के माप हैं, पुस्तकालय सेवा नहीं।']
  ];

  function headScore(l, h) {
    if (l.heads && l.heads[h.id] != null) return l.heads[h.id];
    let s = 0; h.dims.forEach(id => { s += dim(id).weight * (l.dims[id] || 0); });
    return Math.round(s / h.weight * 10) / 10;
  }
  function gaps(l) {
    const out = [];
    D.core.forEach(d => d.items.forEach(it => { if (!l.marks[it.id]) out.push({ id: it.id, g: 0.75 * d.weight / d.items.length, dim: d.id }); }));
    const mod = (D.modules[l.module] || []);
    mod.forEach(it => { if (!l.marks[it.id]) out.push({ id: it.id, g: 25 / mod.length, dim: 'MOD' }); });
    return out.sort((a, b) => b.g - a.g || a.id.localeCompare(b.id));
  }
  const bandOf = v => { const b = (D.framework.bands || []).slice().sort((a, c) => c[0] - a[0]).find(x => v >= x[0]); return b ? b[1] : ''; };
  const peersOf = l => D.libraries.filter(x => x.type === l.type && !x.live);
  const placeOn = (l, h, P) => 1 + P.filter(x => headScore(x, h) > headScore(l, h)).length;
  const itemLabel = id => ITEM[id] ? il(ITEM[id]) : id;

  /* ---------- library profile tab ---------- */
  function tab(L) {
    const P = peersOf(L), H = heads(); if (!H.length) return '';
    const rows = H.map(h => { const v = headScore(L, h), av = P.reduce((a, x) => a + headScore(x, h), 0) / (P.length || 1); return { h, v, av, rk: placeOn(L, h, P) }; });
    const srt = rows.slice().sort((a, b) => b.v - a.v);
    const G = gaps(L), top = G.slice(0, 3), proj = Math.min(100, Math.round((L.TSC + top.reduce((a, x) => a + x.g, 0)) * 10) / 10);
    const byHead = rows.slice().sort((a, b) => a.v - b.v).map(r => ({ r, list: G.filter(x => r.h.dims.includes(x.dim)) })).filter(x => x.list.length);
    const modList = G.filter(x => x.dim === 'MOD');
    const li = x => `<li><span><b>${esc(itemLabel(x.id))}</b><br><span class="tiny muted">${esc(x.id)}${x.dim !== 'MOD' ? ' · ' + esc(dn(dim(x.dim))) : ''}</span></span><b class="small">+${fmt(x.g, 2)}</b></li>`;
    const ind = D.nirf_ind_def || [];
    return `<div class="grid g2">
<article class="card"><h2>${tr('Parameter scores', 'मापदंड अंक')}</h2><p class="tiny muted">${tr('Bar: library · marker: mean of scored peers · place among', 'बार: पुस्तकालय · रेखा: अंकित समकक्षों का औसत · स्थान, कुल')} ${P.length} ${tr('peers on each parameter', 'समकक्षों में प्रत्येक मापदंड पर')}</p>
<ul class="bars pm-bars">${rows.map(({ h, v, av, rk }) => `<li><span class="small"><b>${h.id}</b> ${esc(hn(h))}<br><span class="tiny muted">${tr('Weight', 'भार')} ${h.weight} · ${h.dims.map(d => esc(dn(dim(d)))).join(', ')}</span></span><span class="bar"><i style="width:${v}%;background:${HC[h.id]}"></i><u style="left:${av}%"></u></span><b class="num small">${fmt(v, 0)}<br><span class="tiny muted">#${rk}/${P.length}</span></b></li>`).join('')}</ul>
<p class="small" style="margin-top:12px">${tr('Strongest parameter', 'सबसे सशक्त मापदंड')}: <b>${esc(hn(srt[0].h))}</b> · ${tr('Most room to grow', 'सुधार की सबसे अधिक गुंजाइश')}: <b>${esc(hn(srt[srt.length - 1].h))}</b></p>
<p class="tiny muted">${tr('The five parameters regroup the eleven dimensions; weights are unchanged, so the score and rank are the same as in the ranking table.', 'पाँच मापदंड ग्यारह आयामों का पुनर्समूहन हैं; भार अपरिवर्तित हैं, इसलिए अंक और रैंक रैंकिंग तालिका के समान हैं।')} ${link('parameters', tr('How the parameters work', 'मापदंड कैसे काम करते हैं'))}</p></article>
<article class="card card--paper"><h2>${tr('Where this library can work', 'यह पुस्तकालय कहाँ काम कर सकता है')}</h2>
${top.length ? `<div class="pm-proj"><span class="small">${tr('If the three largest gaps were shown with real evidence', 'यदि तीन सबसे बड़ी कमियों के वास्तविक प्रमाण दिखाए जाएँ')}</span><b>${fmt(L.TSC)} → ${fmt(proj)}</b><span class="small">${band(bandOf(proj))}</span></div>` : `<p>${tr('Every check was found on the pages read.', 'पढ़े गए पृष्ठों पर हर जाँच मिली।')}</p>`}
<p class="small muted">${tr('Checks not found on the pages read, grouped by parameter (weakest first), largest gain first. Publish accurate evidence of services that exist; adding keywords is not improvement.', 'पढ़े गए पृष्ठों पर न मिली जाँचें, मापदंड के अनुसार (सबसे कमज़ोर पहले), सबसे बड़े लाभ पहले। मौजूद सेवाओं के सटीक प्रमाण प्रकाशित करें; केवल शब्द जोड़ना सुधार नहीं है।')}</p>
${byHead.map(({ r, list }) => `<h3 class="pm-h"><span style="background:${HC[r.h.id]}"></span>${r.h.id} ${esc(hn(r.h))} <b class="num">${fmt(r.v, 0)}</b></h3><ol class="steps">${list.map(li).join('')}</ol>`).join('')}
${modList.length ? `<h3 class="pm-h"><span style="background:#8792a3"></span>${modName(L.module)} ${tr('peer-group module', 'समकक्ष मॉड्यूल')}</h3><ol class="steps">${modList.map(li).join('')}</ol>` : ''}
<p style="margin-top:14px"><a class="btn btn--pri" href="#/reply?lib=${esc(L.key)}">${tr('A service is missing? Submit evidence', 'कोई सेवा छूटी? प्रमाण दें')}</a> ${link('check', tr('Open the quality checklist', 'गुणवत्ता जाँच-सूची खोलें'), 'btn')}</p></article></div>
<article class="card" style="margin-top:18px"><h2>${tr('NIRF-linked indicators', 'एनआईआरएफ से जुड़े संकेतक')}</h2><p class="small muted">${tr('Taken from NIRF sub-parameters that have a library counterpart and read on the same pages by one rule for every library. Reported, not part of the 2026 score.', 'एनआईआरएफ के उन उप-मापदंडों से लिए गए जिनका पुस्तकालय में समकक्ष है, और हर पुस्तकालय के उन्हीं पृष्ठों पर एक नियम से पढ़े गए। दर्ज हैं, 2026 के अंक में शामिल नहीं।')}</p>
${L.nirf_ind ? `<div class="tblwrap"><table class="tbl"><caption class="sr">${tr('NIRF-linked indicators', 'एनआईआरएफ से जुड़े संकेतक')}</caption><thead><tr><th scope="col">${tr('Indicator', 'संकेतक')}</th><th scope="col">${tr('NIRF source', 'एनआईआरएफ स्रोत')}</th><th scope="col">${tr('Found', 'मिला')}</th><th scope="col">${tr('Evidence', 'प्रमाण')}</th></tr></thead><tbody>${ind.map(n => { const ok = L.nirf_ind[n.id], ev = (L.nirf_ev || {})[n.id]; return `<tr><td><b>${n.id}</b> ${esc(nl(n))}</td><td class="small">${esc(n.nirf)}</td><td>${mk(ok)}<span class="sr">${ok ? tr('Found', 'मिला') : tr('Not found', 'नहीं मिला')}</span></td><td class="small pm-ev">${ev ? `${esc(ev.text)} <a href="${esc(ev.url)}" target="_blank" rel="noopener noreferrer">${tr('page', 'पृष्ठ')} ↗</a>` : '<span class="muted">–</span>'}</td></tr>`; }).join('')}</tbody></table></div>` : `<p class="small">${tr('Not read for live readings.', 'लाइव पाठ के लिए नहीं पढ़ा गया।')}</p>`}</article>`;
  }

  /* ---------- parameters page ---------- */
  function viewParameters() {
    const H = heads(), n = D.libraries.filter(l => !l.live).length, ind = D.nirf_ind_def || [], src = D.nirf_source || {};
    const nCore = D.core.reduce((a, d) => a + d.items.length, 0), nMod = (D.modules.Academic || []).length;
    const mean = (f) => { const L = D.libraries.filter(l => !l.live); return L.reduce((a, l) => a + f(l), 0) / L.length; };
    const FAIR = [
      [`Same rules for every library: one text rule per check, applied the same way to all ${n} libraries.`, `प्रत्येक पुस्तकालय पर समान नियम: हर जाँच का एक पाठ-नियम, सभी ${n} पुस्तकालयों पर एक ही ढंग से।`],
      ['Same pages rule: the main library page plus up to 12 of the library\'s own linked pages.', 'पृष्ठों का समान नियम: मुख्य पुस्तकालय पृष्ठ और पुस्तकालय के अपने अधिकतम 12 जुड़े पृष्ठ।'],
      ['Published evidence only: no opinion survey, no reputation score, no self-reported figures, no assumed values.', 'केवल प्रकाशित साक्ष्य: कोई राय सर्वेक्षण, प्रतिष्ठा अंक, स्व-घोषित आँकड़े या अनुमानित मान नहीं।'],
      ['Every mark can be checked: each one shows the page and the matching text.', 'हर अंक जाँचा जा सकता है: प्रत्येक के साथ पृष्ठ और मिलता हुआ पाठ दिखता है।'],
      ['Size and budget do not count: a small library that shows its services can rank above a large one.', 'आकार और बजट नहीं गिने जाते: अपनी सेवाएँ दिखाने वाला छोटा पुस्तकालय बड़े से ऊपर आ सकता है।'],
      ['Libraries are compared only within their own peer group.', 'पुस्तकालयों की तुलना केवल उनके अपने समकक्ष समूह में होती है।'],
      ['Right of reply: a library can point to evidence that was missed, and the same rule is then applied to it.', 'उत्तर का अधिकार: पुस्तकालय छूटे प्रमाण बता सकता है, और उस पर वही नियम लागू होता है।'],
      ['Open data: every table, every excerpt and the findings script can be downloaded.', 'खुला डेटा: हर तालिका, हर अंश और निष्कर्ष-स्क्रिप्ट डाउनलोड की जा सकती है।']
    ];
    const body = `
<div class="card pm-flow"><div><b>${nCore}</b><span>${tr('core checks', 'मुख्य जाँचें')}</span></div><i aria-hidden="true">→</i><div><b>${D.core.length}</b><span>${tr('dimensions', 'आयाम')}</span></div><i aria-hidden="true">→</i><div><b>${H.length}</b><span>${tr('parameters', 'मापदंड')}</span></div><i aria-hidden="true">→</i><div class="pm-flow__f"><b>${tr('Score', 'अंक')} = 0.75 × ${tr('core', 'मुख्य')} + 0.25 × ${tr('module', 'मॉड्यूल')}</b><span>${tr('module', 'मॉड्यूल')}: ${nMod} ${tr('peer-group checks', 'समकक्ष जाँचें')}</span></div></div>
<h2 class="pm-sec">${tr('The five parameters', 'पाँच मापदंड')}</h2>
<div class="grid g3 pm-heads">${H.map(h => `<article class="card pm-head" style="--hc:${HC[h.id]}"><p class="pm-code">${h.id}</p><h3>${esc(hn(h))}</h3><p class="pm-w"><b>${h.weight}</b> ${tr('of 100 core marks', '100 मुख्य अंकों में से')}</p><p class="tiny muted">${tr('Nearest NIRF parameter', 'निकटतम एनआईआरएफ मापदंड')}: ${esc(hnirf(h))}</p><ul class="small pm-dims">${h.dims.map(id => { const d = dim(id); return `<li><a href="#/guide">${esc(dn(d))}</a> <span class="muted">· ${d.weight} · ${d.items.length} ${tr('checks', 'जाँचें')}</span></li>`; }).join('')}</ul><p class="tiny muted">${tr('Mean across scored libraries', 'अंकित पुस्तकालयों का औसत')}: <b>${fmt(mean(l => headScore(l, h)))}</b></p></article>`).join('')}
<article class="card card--paper pm-head"><h3>${tr('Is the ranking fair?', 'क्या रैंकिंग निष्पक्ष है?')}</h3><ul class="small pm-fair">${FAIR.map(f => `<li>${tr(f[0], f[1])}</li>`).join('')}</ul><p class="tiny muted">${tr('Limits: a service that exists but is not shown on the library pages cannot be counted, and a text rule can miss unusual wording. The right of reply exists for this reason.', 'सीमाएँ: जो सेवा मौजूद है पर पुस्तकालय पृष्ठों पर नहीं दिखती, वह गिनी नहीं जा सकती, और पाठ-नियम असामान्य शब्दों को चूक सकता है। इसीलिए उत्तर का अधिकार दिया गया है।')} <a href="#/reply">${tr('Right of reply', 'उत्तर का अधिकार')}</a></p></article></div>
<h2 class="pm-sec">${tr('NIRF-linked indicators', 'एनआईआरएफ से जुड़े संकेतक')}</h2>
<p class="small muted" style="max-width:90ch">${tr('Six further indicators come from NIRF sub-parameters that have a library counterpart. Each is read with one text rule on the same pages for every library. Each rule was checked against random samples of its matches; two candidates were dropped because most of their matches came from institution menus. They are reported, not weighted, in 2026.', 'छह और संकेतक एनआईआरएफ के उन उप-मापदंडों से हैं जिनका पुस्तकालय में समकक्ष है। हर संकेतक हर पुस्तकालय के उन्हीं पृष्ठों पर एक पाठ-नियम से पढ़ा जाता है। हर नियम को उसके मिलानों के यादृच्छिक नमूनों पर परखा गया; दो प्रस्तावित संकेतक हटाए गए क्योंकि उनके अधिकांश मिलान संस्थागत मेनू से थे। 2026 में ये दर्ज हैं, भारित नहीं।')}</p>
<div class="tblwrap"><table class="tbl"><caption class="sr">${tr('NIRF-linked indicators', 'एनआईआरएफ से जुड़े संकेतक')}</caption><thead><tr><th scope="col">${tr('Indicator', 'संकेतक')}</th><th scope="col">${tr('NIRF source', 'एनआईआरएफ स्रोत')}</th><th scope="col" class="num">${tr('All', 'सभी')}</th>${GROUPS.map(g => `<th scope="col" class="num">${groupName(g)}</th>`).join('')}</tr></thead><tbody>${ind.map(x => `<tr><td><b>${x.id}</b> ${esc(nl(x))}</td><td class="small">${esc(x.nirf)}</td><td class="num"><b>${fmt(x.prevalence.All * 100, 0)}%</b></td>${GROUPS.map(g => `<td class="num">${x.prevalence[g] != null ? fmt(x.prevalence[g] * 100, 0) + '%' : '–'}</td>`).join('')}</tr>`).join('')}</tbody></table></div>
<p class="tiny muted">${tr('Share of scored libraries in which the indicator was found.', 'अंकित पुस्तकालयों का वह अनुपात जिनमें संकेतक मिला।')}</p>
<h2 class="pm-sec">${tr('NIRF parameters considered but not adopted', 'विचार किए गए पर न अपनाए गए एनआईआरएफ मापदंड')}</h2>
<div class="tblwrap"><table class="tbl"><caption class="sr">${tr('NIRF parameters not adopted', 'न अपनाए गए एनआईआरएफ मापदंड')}</caption><thead><tr><th scope="col">${tr('NIRF parameter', 'एनआईआरएफ मापदंड')}</th><th scope="col">${tr('Reason', 'कारण')}</th></tr></thead><tbody>${(D.nirf_not_adopted || []).map((r, i) => `<tr><td class="small"><b>${esc(LANG === 'hi' && NOT_HI[i] ? NOT_HI[i][0] : r[0])}</b></td><td class="small">${esc(LANG === 'hi' && NOT_HI[i] ? NOT_HI[i][1] : r[1])}</td></tr>`).join('')}</tbody></table></div>
<p class="small" style="margin-top:16px">${link('guide', tr('See every check and its text rule', 'हर जाँच और उसका पाठ-नियम देखें'), 'btn')} ${link('rankings', tr('Open the rankings', 'रैंकिंग खोलें'), 'btn btn--pri')} ${link('downloads', tr('Download the parameter tables', 'मापदंड तालिकाएँ डाउनलोड करें'), 'btn')}</p>
<p class="tiny muted">${tr('Source for NIRF parameters', 'एनआईआरएफ मापदंडों का स्रोत')}: <a href="${esc(src.url)}" target="_blank" rel="noopener noreferrer">${tr('NIRF, Ministry of Education: Parameter', 'एनआईआरएफ, शिक्षा मंत्रालय: मापदंड')} ↗</a> (${tr('checked', 'जाँचा')} ${esc(src.checked)}). ${tr('LIBRA India is independent and is not endorsed by NIRF.', 'LIBRA India स्वतंत्र है और एनआईआरएफ द्वारा समर्थित नहीं है।')}</p>`;
    return page(tr('Parameters', 'मापदंड'), tr('What every library is ranked on', 'हर पुस्तकालय किन मापदंडों पर रैंक होता है'), tr('The same parameters, pages and rules for every library, so that each library can see exactly where it stands and where it can work.', 'हर पुस्तकालय के लिए वही मापदंड, वही पृष्ठ और वही नियम, ताकि हर पुस्तकालय ठीक-ठीक देख सके कि वह कहाँ है और कहाँ काम कर सकता है।'), body);
  }

  /* ---------- short block for the ranking score card ---------- */
  function card(l) {
    const H = heads(); if (!H.length) return '';
    const G = gaps(l).slice(0, 3);
    return `<div class="pm-card"><div class="pm-chips">${H.map(h => `<span class="pm-chip" style="--hc:${HC[h.id]}" title="${esc(hn(h))}"><b>${h.id}</b> ${fmt(headScore(l, h), 0)}</span>`).join('')}</div>${G.length ? `<p class="tiny"><b>${tr('Largest gaps', 'सबसे बड़ी कमियाँ')}:</b> ${G.map(x => `${esc(itemLabel(x.id))} (+${fmt(x.g, 1)})`).join(' · ')} · <a href="#/library/${esc(l.key)}?tab=params">${tr('Full plan', 'पूरी योजना')}</a></p>` : ''}</div>`;
  }

  window.LIBRAParams = { tab, card, headScore };
  ROUTES.parameters = [() => viewParameters(), () => {}, 'Parameters'];
  ALIAS.params = 'parameters'; ALIAS.nirf = 'parameters'; ALIAS['ranking-parameters'] = 'parameters';
  const gi = NAV.findIndex(x => x[0] === 'guide');
  if (gi >= 0) NAV.splice(gi, 1, ['parameters', 'Parameters', 'मापदंड']);
})();
