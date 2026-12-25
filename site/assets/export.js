/* LIBRA India: "Build your own file" on the Data page, and a small Excel (.xlsx) writer.
   Every value is read from libra.json as published; nothing is recalculated here.
   The .xlsx file is written in the browser as a plain (uncompressed) Office Open XML package. */
(function () {
  'use strict';

  /* ---------- minimal .xlsx writer ---------- */
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = u => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = CRC[(c ^ u[i]) & 0xFF] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
  const enc = new TextEncoder();
  function zip(files) {
    const parts = [], cen = []; let off = 0;
    files.forEach(f => {
      const name = enc.encode(f.name), data = enc.encode(f.text), c = crc32(data);
      const h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, 0, true);
      h.setUint16(10, 0, true); h.setUint16(12, 0x21, true); h.setUint32(14, c, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true);
      h.setUint16(26, name.length, true); h.setUint16(28, 0, true);
      parts.push(new Uint8Array(h.buffer), name, data);
      const z = new DataView(new ArrayBuffer(46));
      z.setUint32(0, 0x02014b50, true); z.setUint16(4, 20, true); z.setUint16(6, 20, true); z.setUint16(8, 0x0800, true); z.setUint16(10, 0, true);
      z.setUint16(12, 0, true); z.setUint16(14, 0x21, true); z.setUint32(16, c, true); z.setUint32(20, data.length, true); z.setUint32(24, data.length, true);
      z.setUint16(28, name.length, true); z.setUint16(30, 0, true); z.setUint16(32, 0, true); z.setUint16(34, 0, true); z.setUint16(36, 0, true);
      z.setUint32(38, 0, true); z.setUint32(42, off, true);
      cen.push(new Uint8Array(z.buffer), name);
      off += 30 + name.length + data.length;
    });
    const csize = cen.reduce((a, b) => a + b.length, 0);
    const e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
    e.setUint32(12, csize, true); e.setUint32(16, off, true); e.setUint16(20, 0, true);
    return new Blob([...parts, ...cen, new Uint8Array(e.buffer)], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
  }
  const xe = s => String(s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const colRef = n => { let s = ''; n++; while (n > 0) { const m = (n - 1) % 26; s = String.fromCharCode(65 + m) + s; n = Math.floor((n - 1) / 26); } return s; };
  function sheetXml(rows) {
    const body = rows.map((r, i) => `<row r="${i + 1}">${r.map((v, j) => {
      const ref = colRef(j) + (i + 1), st = i === 0 ? ' s="1"' : '';
      if (v === null || v === undefined || v === '') return '';
      if (typeof v === 'number' && Number.isFinite(v)) return `<c r="${ref}"${st}><v>${v}</v></c>`;
      return `<c r="${ref}" t="inlineStr"${st}><is><t xml:space="preserve">${xe(String(v).slice(0, 32000))}</t></is></c>`;
    }).join('')}</row>`).join('');
    return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><sheetData>${body}</sheetData></worksheet>`;
  }
  function xlsx(sheets) {
    const n = sheets.length;
    const files = [
      { name: '[Content_Types].xml', text: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>${sheets.map((s, i) => `<Override PartName="/xl/worksheets/sheet${i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>`).join('')}</Types>` },
      { name: '_rels/.rels', text: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>` },
      { name: 'xl/workbook.xml', text: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>${sheets.map((s, i) => `<sheet name="${xe(s.name.slice(0, 31))}" sheetId="${i + 1}" r:id="rId${i + 1}"/>`).join('')}</sheets></workbook>` },
      { name: 'xl/_rels/workbook.xml.rels', text: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">${sheets.map((s, i) => `<Relationship Id="rId${i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet${i + 1}.xml"/>`).join('')}<Relationship Id="rId${n + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>` },
      { name: 'xl/styles.xml', text: `<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyFont="1"/></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>` }
    ];
    sheets.forEach((s, i) => files.push({ name: `xl/worksheets/sheet${i + 1}.xml`, text: sheetXml(s.rows) }));
    return zip(files);
  }
  const save = (name, blob) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1500); };
  const csvText = rows => '\uFEFF' + rows.map(r => r.map(v => '"' + String(v ?? '').replace(/"/g, '""') + '"').join(',')).join('\r\n');
  function write(fmtName, base, rows, about) {
    if (fmtName === 'csv') save(base + '.csv', new Blob([csvText(rows)], { type: 'text/csv;charset=utf-8' }));
    else if (fmtName === 'json') { const [h, ...b] = rows; save(base + '.json', new Blob([JSON.stringify({ source: about, columns: h, rows: b.map(r => Object.fromEntries(h.map((k, i) => [k, r[i] ?? null]))) }, null, 1)], { type: 'application/json' })); }
    else save(base + '.xlsx', xlsx([{ name: 'Data', rows }, { name: 'About', rows: [['Field', 'Value']].concat(Object.entries(about)) }]));
  }
  const aboutOf = extra => Object.assign({ Source: 'LIBRA India, release ' + D.framework.version, 'Evidence captured': D.captured, 'Built in the browser': new Date().toISOString().slice(0, 19) + 'Z', Address: location.origin + location.pathname, Rule: 'Score = 0.75 x Core + 0.25 x Module; places are within peer groups. Values are copied from libra.json without change.' }, extra || {});

  /* ---------- column groups ---------- */
  const allItems = () => D.core.flatMap(d => d.items.map(i => ({ id: i.id, label: i.label, hi: i.hi, dim: d.id, dname: d.name }))).concat((D.modules.Academic || []).map(i => ({ id: i.id, label: i.label, hi: i.hi, dim: 'Module', dname: 'Academic module' })));
  const nirfOverall = l => { const o = (l.nirf || []).find(x => x.list === 'Overall'); return o ? o.rank : ''; };
  const nirfLists = l => (l.nirf || []).map(x => x.list + ' ' + x.rank).join('; ');
  const GROUPS_DEF = () => [
    { id: 'id', en: 'Identity (name, state, peer group, address)', hi: 'पहचान (नाम, राज्य, समकक्ष समूह, पता)', on: true, cols: [['Library ID', l => l.key], ['Institution', l => l.name], ['Short name', l => l.short || ''], ['Library', l => l.library || ''], ['State', l => l.state], ['Funding', l => l.funding || ''], ['Peer group', l => l.type], ['Library URL', l => l.url || '']] },
    { id: 'score', en: 'Score, band and place', hi: 'अंक, श्रेणी और स्थान', on: true, cols: [['Score (TSC)', l => l.TSC], ['Core (CSI)', l => l.CSI], ['Module (TMI)', l => l.TMI], ['Band', l => l.band], ['Place in peer group', l => l.rank], ['Scored peers', l => l.n], ['Percentile in group', l => l.pct], ['Checks met (of 69)', l => allItems().filter(i => l.marks[i.id]).length]] },
    { id: 'dims', en: 'Eleven dimension percentages (D1 to D11)', hi: 'ग्यारह आयाम प्रतिशत (D1 से D11)', on: true, cols: D.core.map(d => [d.id + ' ' + d.name + ' (%)', l => l.dims[d.id]]) },
    { id: 'heads', en: 'Five parameter heads (LRA, RSV, ILO, OAI, TPS)', hi: 'पाँच मानदंड शीर्ष (LRA, RSV, ILO, OAI, TPS)', on: false, cols: (D.heads || []).map(h => [h.id + ' ' + h.name, l => l.heads ? l.heads[h.id] : '']) },
    { id: 'nirfind', en: 'NIRF-linked indicators N1 to N6 (0 or 1)', hi: 'NIRF से जुड़े संकेतक N1 से N6 (0 या 1)', on: false, cols: ['N1', 'N2', 'N3', 'N4', 'N5', 'N6'].map(k => [k, l => l.nirf_ind ? l.nirf_ind[k] : '']) },
    { id: 'eng', en: 'Engagement and Outreach Index with components', hi: 'सहभागिता एवं आउटरीच सूचकांक, घटकों सहित', on: false, cols: [['EOI', l => l.engagement ? l.engagement.EOI : ''], ['EOI place in group', l => l.engagement ? l.engagement.rank : ''], ...['E1', 'E2', 'E3', 'E4', 'E5'].map(k => [k, l => l.engagement && l.engagement.E ? l.engagement.E[k] : '']), ['F1 feedback channel', l => l.engagement && l.engagement.F ? l.engagement.F.F1 : ''], ['F2 feedback published', l => l.engagement && l.engagement.F ? l.engagement.F.F2 : ''], ['Library-owned platforms', l => l.engagement ? (l.engagement.library_platforms || []).join('; ') : '']] },
    { id: 'nirf', en: 'NIRF 2025 places of the institution (context only)', hi: 'संस्थान के NIRF 2025 स्थान (केवल संदर्भ)', on: false, cols: [['NIRF 2025 Overall rank', nirfOverall], ['NIRF 2025 lists', nirfLists]] },
    { id: 'checks', en: 'All 69 checks (1 met, 0 not found)', hi: 'सभी 69 जाँचें (1 मिली, 0 नहीं मिली)', on: false, cols: allItems().map(i => [i.id + ' ' + i.label, l => l.marks[i.id] ? 1 : 0]) }
  ];

  function filtered(f) {
    const q = (f.q || '').trim().toLowerCase();
    let L = D.libraries.filter(l => !l.live && (!f.group || l.type === f.group) && (!f.state || l.state === f.state) && (!f.band || l.band === f.band) && (!f.nirf || (f.nirf === 'yes' ? (l.nirf || []).length : !(l.nirf || []).length)) && (!q || (l.name + ' ' + (l.short || '') + ' ' + l.state + ' ' + l.key).toLowerCase().includes(q)));
    L.sort(f.sort === 'name' ? (a, b) => a.name.localeCompare(b.name) : f.sort === 'group' ? (a, b) => GROUPS.indexOf(a.type) - GROUPS.indexOf(b.type) || a.rank - b.rank : (a, b) => b.TSC - a.TSC || a.name.localeCompare(b.name));
    return L;
  }
  function table(f) {
    const L = filtered(f);
    if (f.layout === 'long') {
      const its = allItems(), ev = (l, i) => (l.evidence || {})[(i.dim === 'Module' ? l.module : 'Core') + ':' + i.id] || '';
      const rows = [['Library ID', 'Institution', 'Peer group', 'State', 'Dimension', 'Dimension name', 'Check', 'Criterion', 'Met (1/0)', 'Source excerpt']];
      L.forEach(l => its.forEach(i => rows.push([l.key, l.name, l.type, l.state, i.dim, i.dname, i.id, i.label, l.marks[i.id] ? 1 : 0, f.ev ? ev(l, i) : ''])));
      if (!f.ev) rows.forEach(r => r.pop());
      return { rows, n: L.length };
    }
    const cols = GROUPS_DEF().filter(g => f.cols.includes(g.id)).flatMap(g => g.cols);
    return { rows: [cols.map(c => c[0])].concat(L.map(l => cols.map(c => { const v = c[1](l); return v === undefined || v === null ? '' : v; }))), n: L.length };
  }

  const ST = { f: null };
  function readForm() {
    const fm = $('#xb-form'); if (!fm) return null; const fd = new FormData(fm);
    return { group: fd.get('group') || '', state: fd.get('state') || '', band: fd.get('band') || '', nirf: fd.get('nirf') || '', q: fd.get('q') || '', sort: fd.get('sort') || 'score', layout: fd.get('layout') || 'wide', fmt: fd.get('fmt') || 'xlsx', ev: fd.get('ev') === '1', cols: fd.getAll('col') };
  }
  function preview() {
    const f = readForm(); if (!f) return; ST.f = f;
    const t = table(f), h = t.rows[0], body = t.rows.slice(1, 6);
    const showC = Math.min(h.length, 7);
    $('#xb-count').textContent = tr(`${t.n} libraries · ${f.layout === 'long' ? t.rows.length - 1 + ' rows (one per library and check)' : (t.rows.length - 1) + ' rows'} · ${h.length} columns`, `${t.n} पुस्तकालय · ${f.layout === 'long' ? (t.rows.length - 1) + ' पंक्तियाँ (प्रत्येक पुस्तकालय एवं जाँच हेतु एक)' : (t.rows.length - 1) + ' पंक्तियाँ'} · ${h.length} स्तंभ`);
    $('#xb-prev').innerHTML = `<table class="tbl tbl--mini"><caption class="sr">${tr('Preview of the first rows', 'पहली पंक्तियों का पूर्वावलोकन')}</caption><thead><tr>${h.slice(0, showC).map(x => `<th scope="col">${esc(x)}</th>`).join('')}${h.length > showC ? `<th scope="col">+${h.length - showC}</th>` : ''}</tr></thead><tbody>${body.map(r => `<tr>${r.slice(0, showC).map(v => `<td>${esc(String(v).slice(0, 60))}</td>`).join('')}${h.length > showC ? '<td>…</td>' : ''}</tr>`).join('') || `<tr><td colspan="${showC}">${tr('No library matches these choices.', 'इन विकल्पों से कोई पुस्तकालय मेल नहीं खाता।')}</td></tr>`}</tbody></table>`;
    $$('#xb-form [data-wideonly]').forEach(x => { x.disabled = f.layout === 'long'; });
    $('#xb-ev').disabled = f.layout !== 'long';
    $('#xb-go').disabled = !t.n || (f.layout === 'wide' && !f.cols.length);
  }
  function panel() {
    const states = [...new Set(D.libraries.map(l => l.state))].sort();
    const sel = (name, label, opts) => `<label class="xb-f"><span>${label}</span><select name="${name}">${opts.map(([v, t]) => `<option value="${esc(v)}">${esc(t)}</option>`).join('')}</select></label>`;
    return `<section class="sec xb" aria-labelledby="xb-h"><div class="xb__head"><p class="kicker">${tr('Build your own file', 'अपनी फ़ाइल स्वयं बनाएँ')}</p><h2 id="xb-h">${tr('Choose the libraries, the columns and the format', 'पुस्तकालय, स्तंभ और प्रारूप चुनें')}</h2><p class="small muted">${tr('For research and local analysis. The file is made in your browser from the same data that drives this portal; column headings are in English so that statistical software reads them cleanly.', 'शोध और स्थानीय विश्लेषण हेतु। फ़ाइल आपके ब्राउज़र में उसी डेटा से बनती है जिससे यह पोर्टल चलता है; स्तंभ शीर्षक अंग्रेज़ी में हैं ताकि सांख्यिकीय सॉफ़्टवेयर उन्हें ठीक से पढ़ सके।')}</p></div>
<form id="xb-form" class="xb__form card">
 <fieldset class="xb__set"><legend>${tr('1. Which libraries', '1. कौन-से पुस्तकालय')}</legend><div class="xb__row">
  ${sel('group', tr('Peer group', 'समकक्ष समूह'), [['', tr('All six groups', 'सभी छह समूह')]].concat(GROUPS.map(g => [g, groupName(g)])))}
  ${sel('state', tr('State or UT', 'राज्य या केंद्रशासित प्रदेश'), [['', tr('All states', 'सभी राज्य')]].concat(states.map(s => [s, s])))}
  ${sel('band', tr('Band', 'श्रेणी'), [['', tr('All bands', 'सभी श्रेणियाँ')]].concat(['Exemplary', 'Strong', 'Developing', 'Emerging'].map(b => [b, LANG === 'hi' ? BH[b] : b])))}
  ${sel('nirf', tr('NIRF 2025', 'NIRF 2025'), [['', tr('Ranked or not', 'स्थान हो या न हो')], ['yes', tr('Institution ranked', 'संस्थान को स्थान मिला')], ['no', tr('Institution not ranked', 'संस्थान को स्थान नहीं')]])}
  <label class="xb-f"><span>${tr('Name contains', 'नाम में शामिल')}</span><input type="search" name="q" autocomplete="off" placeholder="${tr('e.g. IIT, Kerala', 'जैसे IIT, Kerala')}"></label>
  ${sel('sort', tr('Order', 'क्रम'), [['score', tr('Highest score first', 'सर्वाधिक अंक पहले')], ['group', tr('Peer group, then place', 'समूह, फिर स्थान')], ['name', tr('Name A to Z', 'नाम A से Z')]])}
 </div></fieldset>
 <fieldset class="xb__set"><legend>${tr('2. Layout', '2. संरचना')}</legend><div class="xb__row">
  <label class="xb-r"><input type="radio" name="layout" value="wide" checked> <span><b>${tr('One row per library', 'प्रति पुस्तकालय एक पंक्ति')}</b><br><span class="tiny muted">${tr('For rankings, charts and regression', 'श्रेणीकरण, चार्ट और समाश्रयण हेतु')}</span></span></label>
  <label class="xb-r"><input type="radio" name="layout" value="long"> <span><b>${tr('One row per library and check', 'प्रति पुस्तकालय एवं जाँच एक पंक्ति')}</b><br><span class="tiny muted">${tr('Tidy format for pivot tables and R or Python', 'पिवट तालिका तथा R या Python हेतु व्यवस्थित प्रारूप')}</span></span></label>
  <label class="xb-r"><input type="checkbox" name="ev" value="1" id="xb-ev" disabled> <span>${tr('Add the source excerpt for each check', 'प्रत्येक जाँच का स्रोत अंश जोड़ें')}</span></label>
 </div></fieldset>
 <fieldset class="xb__set"><legend>${tr('3. Columns (one row per library)', '3. स्तंभ (प्रति पुस्तकालय एक पंक्ति)')}</legend><div class="xb__cols">
  ${GROUPS_DEF().map(g => `<label class="xb-c"><input type="checkbox" name="col" value="${g.id}" data-wideonly ${g.on ? 'checked' : ''}> <span>${tr(g.en, g.hi)} <span class="tiny muted">(${g.cols.length})</span></span></label>`).join('')}
 </div></fieldset>
 <fieldset class="xb__set"><legend>${tr('4. Format', '4. प्रारूप')}</legend><div class="xb__row">
  ${[['xlsx', 'Excel (.xlsx)'], ['csv', 'CSV (UTF-8)'], ['json', 'JSON']].map(([v, t], i) => `<label class="xb-r"><input type="radio" name="fmt" value="${v}" ${i === 0 ? 'checked' : ''}> <span>${t}</span></label>`).join('')}
 </div></fieldset>
 <div class="xb__go"><p class="small" id="xb-count" aria-live="polite"></p><button type="button" class="btn btn--amb" id="xb-go">${tr('Download this file', 'यह फ़ाइल डाउनलोड करें')}</button></div>
 <div class="tblwrap xb__prev" id="xb-prev" tabindex="0" role="region" aria-label="${tr('Preview', 'पूर्वावलोकन')}"></div>
</form></section>`;
  }
  function wire() {
    const fm = $('#xb-form'); if (!fm) return;
    fm.addEventListener('change', preview); fm.addEventListener('input', preview);
    $('#xb-go').onclick = () => {
      const f = readForm(), t = table(f);
      const base = ['libra_india', f.group ? f.group.toLowerCase().replace(/\W+/g, '_') : 'all', f.state ? f.state.toLowerCase().replace(/\W+/g, '_') : '', f.layout === 'long' ? 'checks_long' : 'libraries'].filter(Boolean).join('_');
      write(f.fmt, base, t.rows, aboutOf({ Filters: JSON.stringify({ group: f.group, state: f.state, band: f.band, nirf: f.nirf, name: f.q }), Layout: f.layout, Libraries: t.n }));
    };
    preview();
  }
  window.LIBRAExport = { panel, wire, write, xlsx, aboutOf, allItems, table };
})();
