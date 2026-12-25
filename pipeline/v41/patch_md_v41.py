"""Release 4.0.1: update counts in both markdown reports from libra.json and add the audit-corrections section."""
import json, re, collections
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
REG = D['register']; N = len(REG); COV = D['coverage']; SC = COV['Scored']
TS = {t['type']: t for t in D['type_summary']}
pct = f"{100*SC/N:.1f}%"
NR = COV['Website not reachable on repeated checks (23 Dec 2026)']; NL = COV['No library page found from the homepage']; NW = COV['No website in the official list']
st_list = collections.Counter(r['state'] for r in REG); st_sc = collections.Counter(r['state'] for r in REG if r['status'] == 'Scored')

def geo_m(s):
    if s.startswith('PIN'): return 'PIN code on the UGC record (GeoNames postal medians)'
    if 'Town-level' in s: return 'Town-level position (OpenStreetMap Nominatim), drawn as approximate'
    if 'Wikipedia' in s: return 'Wikipedia coordinates'
    if 'State' in s and 'only' in s: return 'State level only, drawn dashed'
    if 'GeoNames' in s: return 'GeoNames place or town name'
    return 'OpenStreetMap place search (Photon or Nominatim)'
GEO = collections.Counter(geo_m(r['geo'].get('geo_src', '')) for r in REG)
GEO_ORDER = ['PIN code on the UGC record (GeoNames postal medians)', 'OpenStreetMap place search (Photon or Nominatim)', 'GeoNames place or town name',
             'Town-level position (OpenStreetMap Nominatim), drawn as approximate', 'Wikipedia coordinates', 'State level only, drawn dashed']
geo_tbl = '| Method | Institutions |\n|---|---|\n' + ''.join(f'| {k} | {GEO[k]} |\n' for k in GEO_ORDER if GEO[k]) + f'| **Total** | **{N}** |\n'
cov_rows = sorted([(k, v) for k, v in COV.items() if k != 'Scored'], key=lambda x: -x[1])
VER = collections.Counter(r.get('verification') for r in REG)
NEST = sum(1 for r in REG if r.get('established')); NUG = sum(1 for r in REG if r.get('ugc_status'))
NC = D['revision']['corrections_added']; NTOT = len(D['data_corrections'])

SECTION = f"""
## Revision 4.0.1: data audit corrections (24 December 2026)

Every register record was checked again before public release. The checks compared each record with the UGC university lists, the list of Institutes of National Importance, the institution's own website and the state boundary of its map position. Establishment years are now recorded for the {NEST} Institutes of National Importance, taken from the Founded column of the Wikipedia list (a secondary source, not checked against the founding Acts; the year may refer to a predecessor body). The UGC lists hold no establishment year, so universities show "Not available". UGC recognition status (2(f) or 2(f) and 12B) is recorded for {NUG} of the 580 universities whose UGC record matched one-to-one. Contact details are not held and were not inferred. Scores and places are unchanged; {NC} corrections were added to the corrections log, which now holds {NTOT} entries.

| Issue found | Records | Correction |
|---|---|---|
| Institutes of National Importance missing from the register: AIIMS Jodhpur; Institute of Teaching and Research in Ayurveda, Jamnagar; Rashtriya Raksha University; National Forensic Sciences University | 4 | Added (in0758 to in0761) as "Verification pending"; libraries not yet assessed. The two Gandhinagar universities are not in the UGC Central list and are placed with Specialised institutes |
| Website address in the official list malformed or wrong (UHSR Rohtak, RGUKT Basar, RMLNLU Lucknow, KKSU Ramtek, a repeated "http://", a trailing comma) | 6 | Corrected to the institution's own domain; the listed address is kept alongside |
| Website recorded as "Null", "NULL" or "NA" in the official list | 6 | Address left blank; status "No website in the official list" |
| Same institution listed twice by the UGC (BESU Shibpur, now IIEST Shibpur; KGUDS Lucknow, now the Faculty of Dental Sciences of KGMU) | 2 | Kept as listed by the UGC and flagged; not scored separately |
| Institution outside the academic scope (India International Arbitration Centre) | 1 | Removed from the register |
| Map positions outside the listed state (Agra placed in Delhi, Balurghat in Jharkhand, Raiganj outside India) and positions at state level only | 3 and 19 | Re-geocoded at town or campus level with OpenStreetMap Nominatim; source kept on each record |
| Generic names shared by several institutions (for example "Agriculture University"), and one capitalisation error ("THe") | 6 | Place added to, or error corrected in, the display name; the official name is kept |
| Double spaces in names | 3 | Normalised |

**Record verification.** Each record now carries a verification level: Verified ({VER['Verified']}) where the name and type match an official list and the website answered or a library page was read; Partially verified ({VER['Partially verified']}) where the record matches an official list but the website could not be confirmed; Verification pending ({VER['Verification pending']}) where a record was added or corrected in this audit and has not yet been read to the same depth as the others.

**Limits of this audit.** The Ministry of Education list of Institutes of National Importance could not be read automatically; the count of 173 was taken from Wikipedia. Of these, 8 are Central universities already on the UGC list, one (the arbitration centre) is outside the academic scope, and the other 164 are on the register. The three libraries with corrected addresses and the four added Institutes will be read at the next full capture under the same rules as every other library.
"""

def fix(path, extra):
    s = open(path, encoding='utf-8').read()
    s = s.replace('742 government institutions', f'{N} government institutions').replace('all 742 institutions', f'all {N} institutions')
    s = s.replace('the 742 map positions', f'the {N} map positions').replace('| **Total** | **742** | **423** |', f'| **Total** | **{N}** | **{SC}** |')
    s = re.sub(r'423 of 742 institutions \(57\.0%\)', f'{SC} of {N} institutions ({pct})', s)
    s = s.replace('119 websites could not be reached', f'{NR} websites could not be reached').replace('139 had no library page', f'{NL} had no library page')
    s = s.replace('and 26 had no website in the official list', f'and {NW} had no website in the official list')
    s = s.replace('- 119 sites could not be reached', f'- {NR} sites could not be reached')
    for t, label in [('Medical institutes', 'Medical institutes'), ('Specialised institutes', 'Specialised institutes')]:
        s = re.sub(r'(\| %s[^|]*\| )(\d+)( \| %d \|)' % (re.escape(label), TS[t]['n']), lambda m: m.group(1) + str(TS[t]['listed']) + m.group(3), s)
    s = s.replace('Version 4.0, evidence captured', 'Version 4.0 (data revision 4.0.1, 24 December 2026), evidence captured').replace('**Version 4.0. Evidence captured', '**Version 4.0, data revision 4.0.1 (24 December 2026). Evidence captured')
    # coverage tables: rebuild every status table that contains the "No library page" row
    def cov_table(with_scored):
        rows = ([('Scored', SC)] if with_scored else []) + cov_rows
        return ('| Status | Institutions |\n|---|---|\n' if with_scored else '| Reason | Institutions |\n|---|---|\n') + ''.join(f'| {k} | {v} |\n' for k, v in rows)
    s = re.sub(r'\| Reason \| Institutions \|\n\|---\|---\|\n(?:\|[^\n]*\|\n)+', lambda m: cov_table(False), s, count=1)
    s = re.sub(r'\| Status \| Institutions \|\n\|---\|---\|\n\| Scored[^\n]*\n(?:\|[^\n]*\|\n)+', lambda m: cov_table(True), s, count=1)
    s = re.sub(r'\*\*Institutions not scored \(\d+\)\.\*\*', f'**Institutions not scored ({N-SC}).**', s)
    s = re.sub(r'\| Method \| Institutions \|\n\|---\|---\|\n(?:\|[^\n]*\|\n)+', lambda m: geo_tbl, s, count=1)
    s = s.replace('after the corrections in section 9, no position lies outside its state.', 'after the corrections in section 9 and revision 4.0.1, the remaining positions outside the drawn state outline are boundary artefacts of the base map (Ladakh drawn within Jammu and Kashmir; Puducherry enclaves).')
    # state table rows: | State | listed | scored | share | mean |
    def strow(m):
        st = m.group(1)
        if st not in st_list: return m.group(0)
        L, S = st_list[st], st_sc[st]
        return f'| {st} | {L} | {S} | {round(100*S/L)}% | {m.group(5)} |'
    s = re.sub(r'^\| ([A-Z][A-Za-z ]+?) \| (\d+) \| (\d+) \| (\d+)% \| ([\d.]+) \|$', strow, s, flags=re.M)
    s = re.sub(r'\| Register \| 742 government academic institutions \(57 Central and 523 State universities from the UGC lists; 162 Institutes of National Importance and IISc\)',
               f'| Register | {N} government academic institutions (57 Central and 523 State universities from the UGC lists, including two listings flagged as a former name or a merged institution; 164 Institutes of National Importance and IISc)', s)
    if '## Revision 4.0.1' not in s:
        s = s.replace('\n## References', SECTION + '\n## References', 1)
    open(path, 'w', encoding='utf-8').write(s)
    left = [l[:90] for l in s.split('\n') if '742' in l]
    print(path.split('/')[-1], 'remaining 742 lines:', len(left), left[:4])

fix('/srv/libra/india/LIBRA_India_method_and_coverage.md', '')
fix('/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md', '')
print('INI in register:', sum(1 for r in REG if r['type'] not in ('Central universities', 'State universities')), 'geo', dict(GEO))
