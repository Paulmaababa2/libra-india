/* LIBRA India measurement engine (criteria v3.2), applied to the text of a library homepage.
   Shared by the browser (window.GLPIRMeasure) and by the Node validation test (module.exports). */
(function (root) {
  'use strict';
  const SOCIAL = {
    M1: /facebook\.com\/(?!sharer|share|dialog|plugins|tr\b)[a-z0-9.\-_]+/i,
    M2: /(?:twitter\.com|\/\/x\.com|www\.x\.com)\/(?!intent|share|home)[a-z0-9_]+/i,
    M3: /instagram\.com\/(?!p\/)[a-z0-9._]+/i,
    M4: /(?:youtube\.com\/(?:@|channel\/|c\/|user\/)[a-z0-9_\-.]+|youtube\.com\/[a-z0-9_\-]+$)/im,
    M5: /linkedin\.com\/(?:company|school|in|showcase)\/[a-z0-9_\-.%]+/i,
    M6: /(?:bsky\.app\/profile|tiktok\.com\/@|flickr\.com\/(?:photos|people)|threads\.net\/@|pinterest\.[a-z.]+\/[a-z0-9_]+|t\.me\/[a-z0-9_]+|whatsapp\.com\/channel|mastodon\.[a-z.]+\/@)/i
  };
  const NUM = String.raw`(\d{1,3}(?:[,.]\d{2,3})+|\d+(?:\.\d+)?)\s*(lakhs?|million|mn|crores?|k)?\s*\+?`;
  const WORD = String.raw`(books|volumes|e-?books|e-?journals|journals|periodicals|databases|e-?databases|theses|thesis|dissertations|manuscripts|e-?resources|maps|photographs|items|titles|documents)`;
  const ADJ = String.raw`(?:(?:print|printed|physical|bound|online|full[- ]text|research|subscribed|rare|digiti[sz]ed)\s+)?`;
  const HOLD = new RegExp(String.raw`(?<!:\s?)(?<![:\w\-\/%=+.,])` + NUM + String.raw`\s*` + ADJ + WORD + String.raw`\b`, 'gi');
  const HOLD2 = new RegExp(String.raw`\b` + WORD + String.raw`\s*(?:holdings?)?\s*:\s*` + NUM, 'gi');
  const BUCKET = w => /e-?databases/i.test(w) ? 'Databases and e-resources' : /e-?books/i.test(w) ? 'e-Books' : /e-?journals/i.test(w) ? 'e-Journals' : /journals|periodicals/i.test(w) ? 'Journals' : /databases|e-?resources/i.test(w) ? 'Databases and e-resources'
    : /thes[ie]s|dissertations/i.test(w) ? 'Theses' : /manuscripts|maps|photographs/i.test(w) ? 'Manuscripts, maps and photographs' : /books|volumes|titles/i.test(w) ? 'Books and volumes' : 'Items and documents';
  const MULT = { lakh: 1e5, lakhs: 1e5, million: 1e6, mn: 1e6, crore: 1e7, crores: 1e7, k: 1e3 };

  function holdings(text) {
    const out = {};
    const add = (raw, mult, word, at, len) => {
      let n;
      if (/^\d{1,3}(,\d{2,3})+$/.test(raw) || /^\d{1,3}(\.\d{3})+$/.test(raw)) n = parseFloat(raw.replace(/[,.]/g, ''));
      else n = parseFloat(raw.replace(',', '.'));
      if (mult) n *= MULT[mult.toLowerCase()] || 1;
      if (!mult && !/[,.]/.test(raw) && n >= 1900 && n <= 2100) return;   // a year, not a count
      if (n < 10 || n > 5e7) return;
      const b = BUCKET(word);
      if (!out[b] || n > out[b].value) out[b] = { value: Math.round(n), text: '… ' + text.slice(Math.max(0, at - 40), at + len + 20).replace(/\s+/g, ' ').trim() + ' …' };
    };
    let m; HOLD.lastIndex = 0; HOLD2.lastIndex = 0;
    while ((m = HOLD.exec(text))) add(m[1], m[2], m[3], m.index, m[0].length);
    while ((m = HOLD2.exec(text))) add(m[2], m[3], m[1], m.index, m[0].length);
    return out;
  }
  function guessType(tl) {
    const s = re => (tl.match(re) || []).length;
    const sc = { National: s(/legal deposit|national library|national bibliograph|isbn|web archiv/g) * 3,
      Public: s(/public library|library card|branches|storytime|story time|\bteens?\b|libby|overdrive|council/g) * 2,
      Academic: s(/universit|institute of technology|college|faculty|students|theses|institutional repository|plagiarism|semester/g) * 1.5,
      Special: s(/research centre|research center|documentation centre|clientele|employees|staff only|systematic review|evidence|laboratory|department of/g) };
    return Object.entries(sc).sort((a, b) => b[1] - a[1])[0][0];
  }
  // LIBRA India v3.2: eleven core dimensions (weights sum to 100) and one peer-group module.
  // Dimensions that do not apply to a library's module are left out and the remaining weights are rescaled.
  function applies(d, mod) { return !d.applies || d.applies.indexOf(mod) >= 0; }
  function measure(text, fw, type) {
    const T = text.replace(/[\uD800-\uDFFF]/g, '').replace(/\s+/g, ' '), TL = T.toLowerCase();
    type = type || guessType(TL);
    const marks = {}, evidence = {};
    const hit = (it, src) => {
      let m = null;
      if (it.rx) m = new RegExp(it.rx).exec(TL);
      else if (SOCIAL[it.id]) m = SOCIAL[it.id].exec(TL);
      marks[it.id] = m ? 1 : 0;
      if (m) evidence[src + ':' + it.id] = '\u2026 ' + T.slice(Math.max(0, m.index - 50), m.index + m[0].length + 60).trim() + ' \u2026';
    };
    const core = fw.core.filter(d => applies(d, type));
    core.forEach(d => d.items.forEach(i => hit(i, 'Core')));
    fw.modules[type].forEach(i => hit(i, type));
    const dims = {};
    fw.core.forEach(d => { dims[d.id] = applies(d, type) ? 100 * d.items.reduce((a, i) => a + marks[i.id], 0) / d.items.length : null; });
    const W = core.reduce((a, d) => a + d.weight, 0);
    const CSI = core.reduce((a, d) => a + dims[d.id] * d.weight, 0) / W;
    const TMI = 100 * fw.modules[type].reduce((a, i) => a + marks[i.id], 0) / fw.modules[type].length;
    const social = Object.keys(SOCIAL).filter(k => marks[k]).map(k => (SOCIAL[k].exec(TL) || [''])[0]).join('; ');
    return { type, marks, evidence, dims, CSI, TMI, TSC: fw.core_share * CSI + fw.module_share * TMI, social, holdings: holdings(T), chars: T.length };
  }
  function band(s) { return s >= 75 ? 'Exemplary' : s >= 60 ? 'Strong' : s >= 45 ? 'Developing' : 'Emerging'; }
  function plan(L, fw) {
    const BANDS = [[75, 'Exemplary'], [60, 'Strong'], [45, 'Developing']];
    const mk = L.module || L.type, opts = [];
    const core = fw.core.filter(d => applies(d, mk)); const W = core.reduce((a, d) => a + d.weight, 0);
    core.forEach(d => d.items.forEach(i => { if (!(L.marks[i.id] > 0)) opts.push({ item: i.id, label: i.label, hi: i.hi, area: d.name, dim: d.id, gain: +(100 * fw.core_share * d.weight / W / d.items.length).toFixed(2) }); }));
    fw.modules[mk].forEach(i => { if (!(L.marks[i.id] > 0)) opts.push({ item: i.id, label: i.label, hi: i.hi, area: mk + ' services', dim: 'M', gain: +(100 * fw.module_share / fw.modules[mk].length).toFixed(2) }); });
    opts.sort((a, b) => b.gain - a.gain);
    const nxt = BANDS.slice().reverse().find(b => b[0] > L.TSC);
    let cur = L.TSC; const steps = [];
    if (nxt) for (const o of opts) { if (cur >= nxt[0]) break; cur += o.gain; steps.push(o); }
    return { next_band: nxt ? nxt[1] : null, threshold: nxt ? nxt[0] : null, projected: +cur.toFixed(1), steps, missing: opts.slice(0, 8) };
  }
  const TIMEOUT_MS = 20000;
  async function tfetch(u, opt) { const c = new AbortController(); const t = setTimeout(() => c.abort(), TIMEOUT_MS); try { const r = await fetch(u, Object.assign({}, opt || {}, { signal: c.signal })); const body = r.ok ? await r.text() : ''; return { ok: r.ok, status: r.status, text: async () => body }; } catch (e) { throw new Error(e.name === 'AbortError' ? 'no answer within ' + TIMEOUT_MS / 1000 + ' s' : e.message); } finally { clearTimeout(t); } }
  async function fetchText(url) {
    const tries = [
      async () => { const r = await tfetch('https://r.jina.ai/' + url, { headers: { 'X-With-Links-Summary': 'true' } }); if (!r.ok) throw new Error('reader ' + r.status); return r.text(); },
      async () => { const r = await tfetch('https://api.allorigins.win/raw?url=' + encodeURIComponent(url)); if (!r.ok) throw new Error('proxy ' + r.status); const h = await r.text();
        return h.replace(/<(script|style|svg)[^>]*>[\s\S]*?<\/\1>/gi, ' ').replace(/<[^>]+?(href|title|alt|aria-label)="([^"]*)"[^>]*>/gi, ' $2 ').replace(/<[^>]+>/g, ' '); }
    ];
    let last;
    for (const f of tries) { try { const t = await f(); if (t && t.length > 400) return t; last = new Error('page returned almost no text'); } catch (e) { last = e; } }
    throw last;
  }
  const api = { measure, plan, band, applies, holdings, guessType, fetchText, SOCIAL };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.LIBRAMeasure = api;
})(typeof window !== 'undefined' ? window : globalThis);
