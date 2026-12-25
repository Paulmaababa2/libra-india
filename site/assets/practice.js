/* LIBRA India: good practice from the leading libraries (#/practice) and the home-page section.
   Every number and quotation is read live from libra.json: check marks, evidence excerpts captured
   from each library's own public pages, and engagement records. The "practice" sentences are editorial
   guidance; they add no marks. */
(function () {
  'use strict';
  const T = (en, hi) => ({ en, hi });
  const tx = o => LANG === 'hi' ? o.hi : o.en;
  const P = (d) => `<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const ICO = {
    os: P('<path d="M8 11V7a4 4 0 0 1 7.5-2"/><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M12 15v2"/>'),
    fv: P('<circle cx="9" cy="8" r="3.2"/><path d="M3.5 20a5.5 5.5 0 0 1 11 0"/><path d="M15.5 4.5l1.3 2.6 2.9.4-2.1 2 .5 2.9-2.6-1.4"/>'),
    sw: P('<path d="M8 8l-4 4 4 4"/><path d="M16 8l4 4-4 4"/><path d="M13.5 5l-3 14"/>'),
    sm: P('<path d="M4 10v4h3l5 4V6L7 10z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a7.5 7.5 0 0 1 0 11"/>'),
    nt: P('<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>'),
    fb: P('<path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
    pc: P('<path d="M12 3l8 4-8 4-8-4z"/><path d="M6 9v5c0 1.7 2.7 3 6 3s6-1.3 6-3V9"/><path d="M20 7v6"/>'),
    desk: P('<path d="M12 3v2M5 21h14"/><path d="M6 21V11a6 6 0 0 1 12 0v10"/><path d="M10 14h4"/>')
  };

  const SW = [['Koha', /\bkoha\b/i], ['DSpace', /\bd-?space\b/i], ['EPrints', /\beprints\b/i], ['Greenstone', /\bgreenstone\b/i], ['VuFind', /\bvufind\b/i]];

  const TH = [
    { id: 'os', c: '#0072B2', name: T('Open science and the institutional repository', 'मुक्त विज्ञान एवं संस्थागत रिपॉज़िटरी'),
      culture: T('The leading libraries treat the research of their own campus as a collection to be kept, described and opened to the world.', 'अग्रणी पुस्तकालय अपने परिसर के शोध को ऐसा संग्रह मानते हैं जिसे सँजोया, वर्णित और विश्व के लिए खोला जाए।'),
      checks: ['R1', 'R2', 'RV5', 'R7', 'RS6'],
      steps: [T('Run a repository (DSpace or EPrints are free and open source) and link it from the library home page.', 'एक रिपॉज़िटरी चलाएँ (DSpace या EPrints निःशुल्क एवं मुक्त स्रोत हैं) और उसे पुस्तकालय के मुख पृष्ठ से जोड़ें।'),
        T('Publish a short deposit or open-access policy approved by the library committee.', 'पुस्तकालय समिति द्वारा अनुमोदित एक संक्षिप्त जमा या मुक्त अभिगम नीति प्रकाशित करें।'),
        T('Guide scholars on Shodhganga deposit, open-access routes and how to avoid predatory journals.', 'शोधार्थियों को शोधगंगा जमा, मुक्त अभिगम के मार्ग और संदिग्ध पत्रिकाओं से बचने पर मार्गदर्शन दें।')],
      basis: T('UNESCO Recommendation on Open Science (2021); INFLIBNET Shodhganga; ISO 11620:2023', 'यूनेस्को मुक्त विज्ञान अनुशंसा (2021); INFLIBNET शोधगंगा; ISO 11620:2023') },
    { id: 'fv', c: '#009E73', name: T('Research visibility of the faculty', 'संकाय के शोध की दृश्यता'),
      culture: T('Librarians help teachers be found: profiles, publication lists and citation data kept in one place, on the institution\'s own site.', 'पुस्तकालयाध्यक्ष शिक्षकों को खोजे जाने योग्य बनाते हैं: प्रोफ़ाइल, प्रकाशन सूचियाँ और उद्धरण आँकड़े एक ही स्थान पर, संस्थान की अपनी साइट पर।'),
      checks: ['R3', 'RV4', 'RS5', 'RS7'],
      steps: [T('Set up IRINS or a research dashboard for the institution and keep it current.', 'संस्थान के लिए IRINS या शोध डैशबोर्ड स्थापित करें और उसे अद्यतन रखें।'),
        T('Help every teacher create ORCID, Vidwan and Google Scholar profiles, and link them.', 'प्रत्येक शिक्षक को ORCID, विद्वान और गूगल स्कॉलर प्रोफ़ाइल बनाने में सहायता दें और उन्हें जोड़ें।'),
        T('Offer citation and bibliometric reports on request, for example for NIRF and NAAC files.', 'अनुरोध पर उद्धरण एवं ग्रंथमितीय रिपोर्ट दें, जैसे NIRF और NAAC फ़ाइलों के लिए।')],
      basis: T('INFLIBNET IRINS and Vidwan; ISO 11620:2023 research-support indicators', 'INFLIBNET IRINS एवं विद्वान; ISO 11620:2023 शोध-सहायता संकेतक') },
    { id: 'sw', c: '#7178a0', sw: true, name: T('Open-source library software', 'मुक्त स्रोत पुस्तकालय सॉफ़्टवेयर'),
      culture: T('Many libraries run their catalogue and repository on open-source software and share what they learn with other libraries.', 'अनेक पुस्तकालय अपना कैटलॉग और रिपॉज़िटरी मुक्त स्रोत सॉफ़्टवेयर पर चलाते हैं और अपना अनुभव अन्य पुस्तकालयों से साझा करते हैं।'),
      checks: [],
      steps: [T('Name the system behind the OPAC and the repository on the library site, so other libraries can learn from it.', 'पुस्तकालय साइट पर OPAC और रिपॉज़िटरी के पीछे की प्रणाली का नाम लिखें, ताकि अन्य पुस्तकालय उससे सीख सकें।'),
        T('Plan upgrades and backups on a fixed calendar, and record them in the annual report.', 'उन्नयन और बैकअप एक निश्चित कैलेंडर पर करें और उन्हें वार्षिक रिपोर्ट में दर्ज करें।'),
        T('Join user groups and training of the Koha and DSpace communities in India.', 'भारत में Koha और DSpace समुदायों के उपयोगकर्ता समूहों और प्रशिक्षण से जुड़ें।')],
      basis: T('Not a scored check. Counted from software names found in the evidence read from each library\'s pages; a lower bound.', 'यह अंकित जाँच नहीं है। प्रत्येक पुस्तकालय के पृष्ठों से पढ़े गए साक्ष्य में मिले सॉफ़्टवेयर नामों से गिना गया; यह न्यूनतम संख्या है।') },
    { id: 'sm', c: '#CC79A7', name: T('Social media, marketing and outreach', 'सोशल मीडिया, विपणन एवं प्रसार'),
      culture: T('Good libraries go to where their readers already are, and keep a public record of what they do: posts, alerts, events and professional work.', 'अच्छे पुस्तकालय वहाँ जाते हैं जहाँ उनके पाठक पहले से हैं, और अपने कार्य का सार्वजनिक अभिलेख रखते हैं: पोस्ट, सूचनाएँ, कार्यक्रम और व्यावसायिक कार्य।'),
      checks: ['M1', 'M2', 'M3', 'M4', 'M5', 'M7', 'M8', 'M9', 'M10'], eoi: true,
      steps: [T('Keep two or three library accounts alive rather than many silent ones; post at least monthly.', 'अनेक निष्क्रिय खातों के स्थान पर दो-तीन पुस्तकालय खाते सक्रिय रखें; कम से कम मासिक पोस्ट करें।'),
        T('Send a new-arrivals list or newsletter, and link the accounts from the library home page.', 'नई पुस्तकों की सूची या समाचार-पत्र भेजें और खातों को पुस्तकालय मुख पृष्ठ से जोड़ें।'),
        T('Host or co-host a seminar each year and record work with ILA, IASLIC or CALIBER.', 'प्रति वर्ष एक संगोष्ठी आयोजित या सह-आयोजित करें और ILA, IASLIC या CALIBER के साथ कार्य दर्ज करें।')],
      basis: T('IFLA-UNESCO Manifesto 2022 (communication); ISO 11620:2023 awareness indicators', 'IFLA-यूनेस्को घोषणापत्र 2022 (संचार); ISO 11620:2023 जागरूकता संकेतक') },
    { id: 'nt', c: '#E69F00', name: T('New technologies, used with care', 'नई तकनीकें, सोच-समझकर प्रयुक्त'),
      culture: T('New tools are adopted when they save the reader a step: one search box, a mobile catalogue, self-service and help on emerging research tools.', 'नए उपकरण तब अपनाए जाते हैं जब वे पाठक का एक कदम बचाते हैं: एक खोज बॉक्स, मोबाइल कैटलॉग, स्व-सेवा और उभरते शोध उपकरणों पर सहायता।'),
      checks: ['A2', 'I1', 'I2', 'I4', 'I5', 'I3', 'I6', 'A7'],
      steps: [T('Offer one discovery search across print and electronic collections.', 'मुद्रित और इलेक्ट्रॉनिक संग्रहों पर एक ही खोज सुविधा दें।'),
        T('Write a short, honest guide on AI and other new research tools: what they do well and where they fail.', 'AI और अन्य नए शोध उपकरणों पर एक संक्षिप्त, स्पष्ट मार्गदर्शिका लिखें: वे क्या अच्छा करते हैं और कहाँ विफल होते हैं।'),
        T('Digitise rare or local material and put it online with good descriptions.', 'दुर्लभ या स्थानीय सामग्री का डिजिटलीकरण करें और उसे अच्छे विवरण सहित ऑनलाइन रखें।')],
      basis: T('ISO 11620:2023 (electronic services); ISO 2789:2022 (digital collections)', 'ISO 11620:2023 (इलेक्ट्रॉनिक सेवाएँ); ISO 2789:2022 (डिजिटल संग्रह)') },
    { id: 'fb', c: '#D55E00', fb: true, name: T('User feedback and continuous improvement', 'उपयोगकर्ता प्रतिक्रिया एवं सतत सुधार'),
      culture: T('Quality is a habit of listening: ask readers, publish what they said and what changed, and report the year honestly.', 'गुणवत्ता सुनने की आदत है: पाठकों से पूछें, उन्होंने जो कहा और जो बदला उसे प्रकाशित करें, और वर्ष का ईमानदार विवरण दें।'),
      checks: ['U6', 'E1', 'U2', 'G3', 'Q1', 'Q2'],
      steps: [T('Keep a feedback form open all year and acknowledge every message within three working days.', 'पूरे वर्ष प्रतिक्रिया प्रपत्र खुला रखें और प्रत्येक संदेश की तीन कार्य-दिवसों में पावती दें।'),
        T('Run a short user survey once a year (for example a LibQUAL+-style form) and publish the results with actions taken.', 'वर्ष में एक बार संक्षिप्त उपयोगकर्ता सर्वेक्षण करें (जैसे LibQUAL+ जैसा प्रपत्र) और परिणाम तथा की गई कार्रवाई प्रकाशित करें।'),
        T('Publish service standards (a Citizen\'s Charter) and yearly statistics, so progress can be checked.', 'सेवा मानक (नागरिक चार्टर) और वार्षिक आँकड़े प्रकाशित करें, ताकि प्रगति की जाँच हो सके।')],
      basis: T('ISO 16439:2014 (impact assessment); Citizen\'s Charter practice in Indian public bodies; NAAC Key Indicator 4.2', 'ISO 16439:2014 (प्रभाव आकलन); भारतीय सार्वजनिक निकायों में नागरिक चार्टर प्रथा; NAAC मुख्य संकेतक 4.2') },
    { id: 'pc', c: '#1f4e4a', name: T('A professional culture among library staff', 'पुस्तकालय कर्मियों में व्यावसायिक संस्कृति'),
      culture: T('Readers trust a library whose people are visible: named staff, stated qualifications, regular training and a voice in the profession.', 'पाठक उस पुस्तकालय पर भरोसा करते हैं जिसके लोग दिखाई देते हैं: नामित कर्मचारी, घोषित योग्यताएँ, नियमित प्रशिक्षण और व्यवसाय में सहभागिता।'),
      checks: ['S1', 'S2', 'S3', 'S5', 'M10'],
      steps: [T('List the library team with designations, qualifications and a direct contact.', 'पुस्तकालय दल की पदनाम, योग्यता और सीधे संपर्क सहित सूची दें।'),
        T('Record staff training, conference papers and workshops attended each year.', 'प्रति वर्ष कर्मचारियों के प्रशिक्षण, सम्मेलन पत्र और कार्यशालाओं का अभिलेख रखें।'),
        T('Share work with ILA and other associations, and mentor smaller libraries nearby.', 'ILA और अन्य संघों के साथ कार्य साझा करें और आसपास के छोटे पुस्तकालयों का मार्गदर्शन करें।')],
      basis: T('ISO 2789:2022 (human resources); UGC Regulations 2018 (qualifications); NAAC Key Indicator 4.2', 'ISO 2789:2022 (मानव संसाधन); UGC विनियम 2018 (योग्यताएँ); NAAC मुख्य संकेतक 4.2') }
  ];

  const scored = () => D.libraries.filter(l => !l.live);
  const ITEM = {};
  function items() {
    if (Object.keys(ITEM).length) return;
    D.core.forEach(d => d.items.forEach(i => { ITEM[i.id] = Object.assign({ ns: 'Core' }, i); }));
    ((D.modules && D.modules.Academic) || []).forEach(i => { ITEM[i.id] = Object.assign({ ns: 'Academic' }, i); });
  }
  const nm = l => l.short || l.name;
  const clean = s => String(s || '').replace(/\[([^\]]*)\]\([^)]*\)/g, '$1').replace(/\[page:[^\]]*\]?/g, ' ').replace(/[#*_|>\[\]()▼❔]+/g, ' ').replace(/^[\s…]+|[\s…]+$/g, '')
    .split(/\s+/).slice(1, -1).filter(w => w && !/[=&?\/\\@]|^\+?\d[\d-]{6,}$|^www\.|https?:|\.(php|aspx?|html?|pdf)$/i.test(w) && !/^[:;,.-]+$/.test(w)).join(' ')
    .replace(/(\s*…\s*)+/g, ' … ').replace(/^[\s…,.;:-]+|[\s…,.;:-]+$/g, '').trim();
  const words = q => (q.match(/(^|\s)[a-z\u0900-\u097F][a-z\u0900-\u097F'-]{2,}/g) || []).length;

  let cache = null;
  function model() {
    if (cache && cache.lang === LANG) return cache;
    items();
    const L = scored(), top = new Set();
    (GROUPS || []).forEach(g => { const p = LIBRARankings.peers(g); p.slice(0, Math.ceil(p.length / 10)).forEach(l => top.add(l.key)); });
    const sw = {};
    L.forEach(l => { const t = Object.values(l.evidence || {}).join(' '); sw[l.key] = SW.filter(([, rx]) => rx.test(t)).map(([n]) => n); });
    const share = (l, th) => th.sw ? (sw[l.key].length ? 1 : 0) : th.checks.filter(id => l.marks[id]).length / th.checks.length;
    const mean = (A, f) => A.length ? A.reduce((s, x) => s + f(x), 0) / A.length : 0;
    const T1 = L.filter(l => top.has(l.key)), T0 = L.filter(l => !top.has(l.key));
    const res = TH.map(th => {
      const r = { th, lead: Math.round(100 * mean(T1, l => share(l, th))), rest: Math.round(100 * mean(T0, l => share(l, th))) };
      r.checks = th.checks.map(id => ({ id, it: ITEM[id], all: Math.round(100 * L.filter(l => l.marks[id]).length / L.length), top: Math.round(100 * T1.filter(l => l.marks[id]).length / T1.length) }));
      r.full = th.sw ? L.filter(l => sw[l.key].length).length : L.filter(l => th.checks.every(id => l.marks[id])).length;
      if (th.sw) r.soft = SW.map(([n]) => ({ n, c: L.filter(l => sw[l.key].includes(n)).length }));
      if (th.eoi) { const med = A => { const v = A.map(l => l.engagement && l.engagement.EOI).filter(x => x != null).sort((a, b) => a - b); return v.length ? v[Math.floor(v.length / 2)] : null; }; r.eoi = [med(T1), med(T0)]; }
      if (th.fb) { const f2 = A => Math.round(100 * A.filter(l => l.engagement && l.engagement.F && l.engagement.F.F2).length / (A.length || 1)); r.f2 = [f2(T1), f2(T0)]; }
      const cand = L.map(l => ({ l, s: share(l, th) })).filter(x => x.s > 0).sort((a, b) => (top.has(b.l.key) - top.has(a.l.key)) || (b.s - a.s) || (b.l.TSC - a.l.TSC));
      r.ex = cand.slice(0, 4).map(({ l, s }) => {
        let q = '', qi = null;
        if (th.sw) { const n = sw[l.key][0], rx = SW.find(x => x[0] === n)[1]; const k = Object.keys(l.evidence || {}).find(k => rx.test(l.evidence[k])); if (k) { q = clean(l.evidence[k]); qi = ITEM[k.split(':')[1]]; if (words(q) < 2) { q = ''; qi = null; } } }
        else { let best = 0; for (const id of th.checks) { const k = (ITEM[id] ? ITEM[id].ns : 'Core') + ':' + id; if (l.marks[id] && l.evidence && l.evidence[k]) { const c = clean(l.evidence[k]); let rm = false; try { rm = !!(ITEM[id].rx && new RegExp(ITEM[id].rx, 'i').test(c)); } catch (e) { } const w = /not available|coming soon/i.test(c) ? 0 : words(c) + (rm ? 100 : 0); if (w > best) { best = w; q = c; qi = ITEM[id]; } } } if (best < 4) { q = ''; qi = null; } }
        return { l, met: th.sw ? sw[l.key].join(', ') : `${th.checks.filter(id => l.marks[id]).length} / ${th.checks.length}`, q: q.length > 170 ? q.slice(0, 167).replace(/\s\S*$/, '') : q, qi, top: top.has(l.key) };
      });
      return r;
    });
    const leaders = (GROUPS || []).map(g => LIBRARankings.peers(g)[0]).filter(Boolean);
    cache = { lang: LANG, L, T1, T0, res, sw, share, leaders };
    return cache;
  }

  const bar = (v, c) => `<span class="gp-bar" aria-hidden="true"><span style="width:${v}%;background:${c}"></span></span>`;

  function homeHtml() {
    const M = model();
    return `<section class="sec gp-home"><div class="sec__head"><div><p class="kicker">${tr('Good practice', 'उत्तम प्रथाएँ')}</p><h2>${tr('What the leading libraries do', 'अग्रणी पुस्तकालय क्या करते हैं')}</h2><p class="muted" style="max-width:86ch">${tr(`Seven habits seen on the public pages of the top tenth of each peer group (${M.T1.length} libraries), compared with the other ${M.T0.length}. The figures are shares of the checks in each habit that the libraries meet.`, `प्रत्येक सहकर्मी समूह के शीर्ष दसवें भाग (${M.T1.length} पुस्तकालय) के सार्वजनिक पृष्ठों पर दिखीं सात आदतें, शेष ${M.T0.length} से तुलना सहित। आँकड़े प्रत्येक आदत की जाँचों में से पुस्तकालयों द्वारा पूरी की गई जाँचों का अंश हैं।`)}</p></div><a class="gp-more" href="#/practice">${tr('Read the good-practice guide', 'उत्तम प्रथा मार्गदर्शिका पढ़ें')} →</a></div>
      <div class="gp-tiles">${M.res.map(r => `<a class="gp-tile" href="#/practice?t=${r.th.id}" style="--tc:${r.th.c}"><span class="gp-tile__ico">${ICO[r.th.id]}</span><b class="gp-tile__h">${esc(tx(r.th.name))}</b><span class="gp-tile__row"><span>${tr('Leading libraries', 'अग्रणी पुस्तकालय')}</span>${bar(r.lead, 'var(--tcd)')}<b>${r.lead}%</b></span><span class="gp-tile__row gp-tile__row--rest"><span>${tr('Other libraries', 'अन्य पुस्तकालय')}</span>${bar(r.rest, '#9aa1ad')}<b>${r.rest}%</b></span></a>`).join('')}
      <a class="gp-tile gp-tile--desk" href="#/desk"><span class="gp-tile__ico">${ICO.desk}</span><b class="gp-tile__h">${tr('Report a library problem', 'पुस्तकालय की समस्या दर्ज करें')}</b><span class="small">${tr('A pilot service desk: readers report, the library acknowledges and closes. Responsiveness, not complaint counts, is what a future indicator would measure.', 'एक प्रायोगिक सेवा डेस्क: पाठक दर्ज करते हैं, पुस्तकालय पावती देता है और समाधान करता है। भावी संकेतक शिकायतों की संख्या नहीं, बल्कि उत्तरदायित्व मापेगा।')}</span><span class="gp-tile__go">${tr('Open the service desk', 'सेवा डेस्क खोलें')} →</span></a></div></section>`;
  }

  function themeHtml(r, M) {
    const th = r.th;
    const chk = th.sw
      ? `<ul class="gp-chk">${r.soft.map(s => `<li><span>${esc(s.n)}</span>${bar(Math.round(100 * s.c / M.L.length), th.c)}<b>${s.c}</b></li>`).join('')}</ul><p class="tiny muted">${tr(`Number of libraries whose captured pages name the software (${r.full} name at least one of them).`, `उन पुस्तकालयों की संख्या जिनके पढ़े गए पृष्ठों में सॉफ़्टवेयर का नाम है (${r.full} में कम से कम एक का नाम है)।`)}</p>`
      : `<ul class="gp-chk">${r.checks.map(c => `<li><a href="#/item/${c.id}">${esc(il(c.it))}</a>${bar(c.top, th.c)}<b title="${tr('Leading libraries', 'अग्रणी पुस्तकालय')}">${c.top}%</b><span class="gp-chk__all">${tr('all', 'सभी')} ${c.all}%</span></li>`).join('')}</ul><p class="tiny muted">${tr(`Bar and first figure: leading libraries; second figure: all ${M.L.length} libraries. ${r.full === 1 ? '1 library meets' : r.full + ' libraries meet'} every check in this habit.`, `पट्टी और पहला आँकड़ा: अग्रणी पुस्तकालय; दूसरा आँकड़ा: सभी ${M.L.length} पुस्तकालय। ${r.full} पुस्तकालय इस आदत की प्रत्येक जाँच पूरी करते हैं।`)}</p>`;
    const extra = r.eoi ? `<p class="gp-extra">${tr('Median engagement and outreach index', 'माध्य सहभागिता एवं प्रसार सूचकांक')}: <b>${fmt(r.eoi[0], 1)}</b> ${tr('leading', 'अग्रणी')} · <b>${fmt(r.eoi[1], 1)}</b> ${tr('others', 'अन्य')}</p>`
      : r.f2 ? `<p class="gp-extra">${tr('Feedback results or testimonials published', 'प्रतिक्रिया परिणाम या प्रशंसापत्र प्रकाशित')}: <b>${r.f2[0]}%</b> ${tr('leading', 'अग्रणी')} · <b>${r.f2[1]}%</b> ${tr('others', 'अन्य')}</p>` : '';
    const ex = r.ex.map(e => `<li class="gp-ex"><div class="gp-ex__h"><a href="#/library/${esc(e.l.key)}">${esc(nm(e.l))}</a><span class="tiny muted">${esc(groupName(e.l.type))} · ${esc(e.l.state)}</span><span class="gp-ex__m">${esc(e.met)}</span></div>${e.q ? `<blockquote lang="en">“… ${esc(e.q)} …”</blockquote><p class="tiny muted">${tr('From the library\'s own page, evidence for', 'पुस्तकालय के अपने पृष्ठ से, साक्ष्य:')} ${e.qi ? esc(il(e.qi)) : ''}</p>` : ''}</li>`).join('');
    return `<article class="gp-th" id="gp-${th.id}" style="--tc:${th.c}"><header class="gp-th__top"><span class="gp-th__ico">${ICO[th.id]}</span><h2>${esc(tx(th.name))}</h2><span class="gp-th__vs"><b>${r.lead}%</b> ${tr('leading', 'अग्रणी')} <span aria-hidden="true">·</span> <b>${r.rest}%</b> ${tr('others', 'अन्य')}</span></header>
      <div class="gp-th__body"><p class="gp-th__cul">${esc(tx(th.culture))}</p>
      <div class="gp-th__cols"><div><h3>${th.sw ? tr('Software named', 'नामित सॉफ़्टवेयर') : tr('Checks in this habit', 'इस आदत की जाँचें')}</h3>${chk}${extra}<h3>${tr('Good practice to adopt', 'अपनाने योग्य उत्तम प्रथा')}</h3><ol class="gp-steps">${th.steps.map(s => `<li>${esc(tx(s))}</li>`).join('')}</ol><p class="tiny muted">${tr('Basis', 'आधार')}: ${esc(tx(th.basis))}</p></div>
      <div><h3>${tr('Where it can be seen', 'यह कहाँ देखा जा सकता है')}</h3><ul class="gp-exs">${ex || `<li class="small muted">${tr('No library yet.', 'अभी कोई पुस्तकालय नहीं।')}</li>`}</ul></div></div></div></article>`;
  }

  function leadersTable(M) {
    return `<section class="sec"><h2>${tr('What the six group leaders have in common', 'छह समूह-अग्रणियों में क्या समान है')}</h2><p class="muted small">${tr('Share of the checks in each habit met by the first-placed library of each peer group; for software, whether an open-source system is named.', 'प्रत्येक सहकर्मी समूह के प्रथम पुस्तकालय द्वारा प्रत्येक आदत की पूरी की गई जाँचों का अंश; सॉफ़्टवेयर हेतु, क्या कोई मुक्त स्रोत प्रणाली नामित है।')}</p>
      <div class="tblwrap" role="region" aria-label="${tr('Group leaders by habit', 'आदत अनुसार समूह-अग्रणी')}" tabindex="0"><table class="tbl gp-lt"><thead><tr><th scope="col">${tr('Habit', 'आदत')}</th>${M.leaders.map(l => `<th scope="col"><a href="#/library/${esc(l.key)}">${esc(nm(l))}</a><span class="tiny muted">${esc(groupName(l.type))}</span></th>`).join('')}</tr></thead>
      <tbody>${M.res.map(r => `<tr><th scope="row"><a href="#gp-${r.th.id}" data-gp="${r.th.id}">${esc(tx(r.th.name))}</a></th>${M.leaders.map(l => { const v = Math.round(100 * M.share(l, r.th)); return `<td class="num"><span class="gp-dot" style="--v:${v}%;--tc:${r.th.c}" aria-hidden="true"></span>${r.th.sw ? (v ? esc(M.sw[l.key].join(', ')) : tr('not named', 'नामित नहीं')) : v + '%'}</td>`; }).join('')}</tr>`).join('')}</tbody></table></div></section>`;
  }

  function view() {
    const M = model(), t = QS().get('t');
    const culture = [[T('Open by default', 'स्वभावतः मुक्त'), T('Share the campus\'s research, software know-how and data, not only the catalogue.', 'केवल कैटलॉग नहीं, परिसर का शोध, सॉफ़्टवेयर अनुभव और आँकड़े भी साझा करें।')],
      [T('Visible people', 'दिखाई देने वाले लोग'), T('Readers should know who runs the library and how to reach them.', 'पाठकों को पता हो कि पुस्तकालय कौन चलाता है और उनसे कैसे संपर्क करें।')],
      [T('Listen, then show the change', 'सुनें, फिर बदलाव दिखाएँ'), T('Feedback counts only when the reply and the action are made public.', 'प्रतिक्रिया तभी सार्थक है जब उत्तर और कार्रवाई सार्वजनिक हों।')],
      [T('Small steps, kept up', 'छोटे कदम, निरंतर'), T('A page kept current beats a large project left half done.', 'अद्यतन रखा गया एक पृष्ठ अधूरी छोड़ी गई बड़ी परियोजना से बेहतर है।')],
      [T('Learn together', 'साथ सीखें'), T('Libraries that train, publish and mentor raise the whole profession.', 'जो पुस्तकालय प्रशिक्षण देते, प्रकाशित करते और मार्गदर्शन करते हैं, वे पूरे व्यवसाय को ऊपर उठाते हैं।')]];
    const nav = `<nav class="gp-nav" aria-label="${tr('Habits', 'आदतें')}">${M.res.map(r => `<a href="#gp-${r.th.id}" data-gp="${r.th.id}" style="--tc:${r.th.c}">${ICO[r.th.id]}<span>${esc(tx(r.th.name))}</span></a>`).join('')}<a href="#/desk" style="--tc:#1a4480">${ICO.desk}<span>${tr('Service desk (pilot)', 'सेवा डेस्क (प्रायोगिक)')}</span></a></nav>`;
    const body = `<div class="gp-hero"><div class="gp-cul">${culture.map(([h, p], i) => `<div class="gp-cul__i" style="--tc:${TH[i].c}"><b>${esc(tx(h))}</b><span>${esc(tx(p))}</span></div>`).join('')}</div></div>${nav}
      ${M.res.map(r => themeHtml(r, M)).join('')}${leadersTable(M)}
      <section class="sec gp-cta"><div><h2>${tr('Reader service desk (pilot)', 'पाठक सेवा डेस्क (प्रायोगिक)')}</h2><p>${tr('The pilot service desk lets a reader report a problem and lets the library acknowledge and close it, with a timeline. In this release the records stay in the reader\'s browser and are not sent anywhere. It shows how responsiveness could later be measured fairly.', 'प्रायोगिक सेवा डेस्क पाठक को समस्या दर्ज करने और पुस्तकालय को समय-रेखा सहित पावती देने व समाधान करने देता है। इस संस्करण में अभिलेख पाठक के ब्राउज़र में ही रहते हैं और कहीं भेजे नहीं जाते। यह दिखाता है कि आगे चलकर उत्तरदायित्व को निष्पक्ष रूप से कैसे मापा जा सकता है।')}</p></div><a class="btn btn--amb" href="#/desk">${tr('Open the service desk', 'सेवा डेस्क खोलें')}</a></section>
      <p class="tiny muted">${tr('Leading libraries are the top tenth of each of the six peer groups by LIBRA score. Percentages, quotations and software names are read from libra.json, captured from each library\'s public pages. The practice sentences are editorial guidance and add no marks.', 'अग्रणी पुस्तकालय LIBRA अंक के अनुसार छह सहकर्मी समूहों में से प्रत्येक के शीर्ष दसवें भाग हैं। प्रतिशत, उद्धरण और सॉफ़्टवेयर नाम libra.json से पढ़े गए हैं, जो प्रत्येक पुस्तकालय के सार्वजनिक पृष्ठों से लिए गए हैं। प्रथा वाक्य संपादकीय मार्गदर्शन हैं और कोई अंक नहीं जोड़ते।')}</p>`;
    return page(tr('Good practice', 'उत्तम प्रथाएँ'), tr('Good practice from the leading libraries', 'अग्रणी पुस्तकालयों की उत्तम प्रथाएँ'),
      tr(`How the best-placed academic libraries in India build open science, research visibility, outreach and a listening culture, shown with evidence from their own pages. ${M.T1.length} leading libraries are compared with the other ${M.T0.length}.`, `भारत के सर्वोत्तम स्थान वाले शैक्षणिक पुस्तकालय मुक्त विज्ञान, शोध दृश्यता, प्रसार और सुनने की संस्कृति कैसे बनाते हैं, उनके अपने पृष्ठों के साक्ष्य सहित। ${M.T1.length} अग्रणी पुस्तकालयों की तुलना शेष ${M.T0.length} से की गई है।`), body);
  }
  function wire() {
    const go = id => { const el = document.getElementById('gp-' + id); if (el) el.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); };
    $$('[data-gp]').forEach(a => a.onclick = e => { e.preventDefault(); go(a.dataset.gp); });
    const t = QS().get('t'); if (t) setTimeout(() => go(t), 60);
  }
  ROUTES.practice = [() => view(), () => wire(), 'Good practice'];
  ALIAS['good-practice'] = 'practice';

  const baseHome = ROUTES[''][0];
  ROUTES[''][0] = (...a) => {
    const h = baseHome(...a), s = h.indexOf('<section class="sec ir-params');
    if (s < 0) return h;
    const e = h.indexOf('</section>', s) + '</section>'.length;
    return h.slice(0, e) + homeHtml() + h.slice(e);
  };
  window.LIBRAPractice = { model, TH, SW };
})();
