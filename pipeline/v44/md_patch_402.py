# Data revision 4.0.2: update the two markdown reports in place and add the coverage-check section.
import json, re
D = json.load(open('/srv/libra/glpir-site/data/libra.json'))
R = D['register']; N = len(R); COV = D['coverage']; SC = COV['Scored']
S_COV = 'Verification pending: added in the coverage check (24 Dec 2026), library not yet assessed'
MED = sum(r['type'] == 'Medical institutes' for r in R)
pct = f"{100*SC/N:.1f}%"

# fix the INI note in the data (8 UGC central universities + RRU and NFSU)
for l in D['coverage_scope']['lists']:
    if l[0].startswith('Institutes of National Importance'):
        l[4] = ('Last edited 14 Nov 2026. Eight rows are UGC Central universities already listed; Rashtriya Raksha University '
                'and National Forensic Sciences University are on the register as Specialised institutes; one non-academic body removed')
        l[5] = ('अंतिम संपादन 14 नवंबर 2026। आठ पंक्तियाँ UGC केंद्रीय विश्वविद्यालय हैं जो पहले से सूचीबद्ध हैं; राष्ट्रीय रक्षा विश्वविद्यालय '
                'और राष्ट्रीय न्यायालयिक विज्ञान विश्वविद्यालय रजिस्टर में विशिष्ट संस्थानों के रूप में हैं; एक गैर-शैक्षणिक संस्था हटाई गई')
json.dump(D, open('/srv/libra/glpir-site/data/libra.json', 'w'), ensure_ascii=False, separators=(',', ':'))

SECTION = f"""## Revision 4.0.2: register coverage check (24 December 2026)

The register was compared again, by normalised name and by website domain, with every source list. The UGC lists of Central and State universities were fetched again on 24 December 2026 and were identical to the copies of 23 December (57 and 523 universities; all on the register). The table of Institutes of National Importance (173 rows; last edited 14 November 2026) is fully covered: eight rows are UGC Central universities already listed, Rashtriya Raksha University and National Forensic Sciences University are on the register as Specialised institutes, and the India International Arbitration Centre was removed in revision 4.0.1.

| Issue found | Records | Action |
|---|---|---|
| Functioning AIIMS with an official website but absent from the source table (AIIMS Rewari, Haryana; AIIMS Awantipora, Jammu and Kashmir) | 2 | Added (in0762, in0763) as "Verification pending"; libraries not yet assessed and not scored |
| AIIMS Darbhanga, Bihar: no official website answered on 24 December 2026; last official status found (PIB, 19 December 2023) is that land had not been handed over | 1 | Not added; recorded on the portal as checked but not yet added |

**Groups not on the register.** Private universities (561 on the UGC list) are outside the scope of government institutions. Deemed-to-be universities (166 on the UGC list) are not included, apart from IISc, because the UGC list does not state which are government-funded and each would need a documented funding check. Affiliated colleges are not ranked, and public, national and special library bodies were removed in release 3.4. The portal page *Method* now lists each group with its reason and gives a route for reporting a missing institution.

The register now holds {N} institutions, {SC} of them scored. Scores and ranks are unchanged.
"""

def patch(path, reps):
    s = open(path).read()
    for a, b, n in reps:
        c = s.count(a)
        assert c == n, (path, a, c)
        s = s.replace(a, b)
    s = s.replace('\n## References', '\n' + SECTION + '\n## References', 1)
    open(path, 'w').write(s)

M = '/srv/libra/india/LIBRA_India_method_and_coverage.md'
patch(M, [
    ('(data revision 4.0.1, 24 December 2026)', '(data revision 4.0.2, 24 December 2026)', 1),
    ('The register contains 745 government institutions.', f'The register contains {N} government institutions.', 1),
    ('| Medical institutes (AIIMS and others) | 25 | 11 |', f'| Medical institutes (AIIMS and others) | {MED} | 11 |', 1),
    ('| **Total** | **745** | **423** | | |', f'| **Total** | **{N}** | **{SC}** | | |', 1),
    ('**Institutions not scored (322).**', f'**Institutions not scored ({N-SC}).**', 1),
    ('| Verification pending: corrected website found, library not yet assessed | 3 |\n',
     '| Verification pending: corrected website found, library not yet assessed | 3 |\n| ' + S_COV + ' | 2 |\n', 1),
    ('One page plots all 745 institutions', f'One page plots all {N} institutions', 1),
    ('| OpenStreetMap place search (Photon or Nominatim) | 149 |', '| OpenStreetMap place search (Photon or Nominatim) | 150 |', 1),
    ('| Town-level position (OpenStreetMap Nominatim), drawn as approximate | 17 |', '| Town-level position (OpenStreetMap Nominatim), drawn as approximate | 18 |', 1),
    ('| **Total** | **745** |', f'| **Total** | **{N}** |', 1),
    ('423 of 745 institutions (56.8%)', f'{SC} of {N} institutions ({pct})', 1),
    ('the 745 map positions', f'the {N} map positions', 1),
])
F = '/srv/libra/india/LIBRA_India_Findings_and_Data_Report.md'
patch(F, [
    ('Version 4.0, data revision 4.0.1 (24 December 2026)', 'Version 4.0, data revision 4.0.2 (24 December 2026)', 1),
    ('| Register | 745 government academic institutions', f'| Register | {N} government academic institutions', 1),
    ('164 Institutes of National Importance and IISc)', '166 Institutes of National Importance, including two AIIMS added in the coverage check, and IISc)', 1),
    ('423 of 745 institutions (56.8%)', f'{SC} of {N} institutions ({pct})', 1),
    ('| Verification pending: corrected website found, library not yet assessed | 3 |\n',
     '| Verification pending: corrected website found, library not yet assessed | 3 |\n| ' + S_COV + ' | 2 |\n', 1),
    ('| Medical institutes | 25 | 11 |', f'| Medical institutes | {MED} | 11 |', 1),
    ('| Jammu and Kashmir | 15 | 10 | 67% |', '| Jammu and Kashmir | 16 | 10 | 62% |', 1),
    ('| Haryana | 28 | 15 | 54% |', '| Haryana | 29 | 15 | 52% |', 1),
])
print('ok', N, SC, pct, MED)
