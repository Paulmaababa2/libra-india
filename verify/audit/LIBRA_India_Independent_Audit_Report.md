# LIBRA India v3.2: Independent Audit Report before Public Release

**Subject:** LIBRA India, Indian Government Library Service Ranking (portal, data, downloads, reports and source code)
**Portal audited:** https://YOUR-USERNAME.github.io/libra-india (local build, identical content, served at port 4173 during testing)
**Data release:** criteria v3.2; evidence captured 23 December 2026 (UTC)
**Audit date:** 24 December 2026
**Verdict:** Fit for public release and for upload to GitHub, subject to the disclosures in Section 6.

## 1. Purpose and scope

The audit was carried out before the portal and its source were published on GitHub. It asked four questions. First, is every published score, place, band and peer-group statistic correct when recomputed from the raw evidence marks? Second, does every chart, ring and table on the portal draw exactly what the data say? Third, are the downloads complete, consistent and checksum-verified? Fourth, are the method and its limitations stated honestly enough for quality assurance cells (IQAC) and ranking agencies to rely on the data as a starting point?

The audit covered the 758-institution register, the 409 scored libraries, the eleven core dimensions and 57 core checks, the seven peer groups, the ten findings, 22 downloadable files, the Excel workbook (16 sheets), the two Word reports and the English and Hindi interfaces.

## 2. Method

The audit was independent of the portal code in three respects.

1. **Independent recomputation.** A separate script (`verify/audit/independent_audit.py`) recomputes the framework totals, every score, band, place, group summary, register count, finding statistic and download checksum directly from the stored evidence marks. It does not call the portal's scoring library (`measure.js`). Correlations use a separately written Spearman function, and the bootstrap interval for finding 2 is redrawn with a different random seed.
2. **Rendered-page checks.** A browser script (`verify/audit/chart_checks.py`) opens the portal in Chromium and reads what is actually drawn: the score in the centre of each ring, the place text ("#n of N"), every dimension bar and its width, the statistics on each peer-group dashboard, the numbers printed in the findings, the number of map dots and the language switch. These values were compared with the data file. The sample was 40 randomly chosen library pages (seed 2026) plus the first-placed library of each of the seven peer groups.
3. **Regression, accessibility and link checks.** The existing suite was re-run: a route sweep of 535 routes with page-error capture, an in-browser recomputation of all 409 scores, interaction tests (search, map filters, reweighting, self-check, live reading), an axe-core WCAG 2.1 AA scan of 18 routes at desktop and mobile widths, and a sample of 25 library addresses requested again.

Published values are rounded to one decimal place. Differences of up to 0.05 between an unrounded recomputation and a published value were treated as rounding, not error; every other difference counted as a failure.

## 3. Results

### 3.1 Data recomputation

| Area | Checks | Result | Notes |
|---|---|---|---|
| Framework | F1 to F6 | Pass | Weights sum to 100; 57 unique checks in 11 dimensions; every pattern compiles; G4 removed so staff are not counted twice |
| Scores and bands | S1 to S4 | Pass | All 409 scores reproduced (largest difference 0.050, rounding only); bands Strong 15, Developing 59, Emerging 335 |
| Places | P1 to P3 | Pass | Every place is a correct competition rank within its peer group; no all-India rank published; 56 tied values share places |
| Peer-group summaries | G1 to G3 | Pass after correction | See Section 4 |
| Register | R1 to R9 | Pass | 758 unique institutions; 57 Central and 523 State universities; no private or deemed institution except IISc; unscored institutions carry no score |
| Findings | I1 to I11 | Pass | Means 35.49 (n 152) and 27.47 (n 253); bootstrap interval 5.2 to 10.9 on a new seed against 5.2 to 10.8 published |
| Downloads | D1 to D6 | Pass | 22 files match SHA-256; CSV row counts and scores equal the portal data |
| **Total** | **42** | **42 pass, 0 fail** | |

Two findings were reproduced with small, expected differences. The staff correlation (finding 10) was 0.478 when computed independently against the core score without D11, against 0.486 published; both describe a positive, moderate association, and the difference arises from how the comparison score is defined. The holdings correlation was 0.167 (n 136), in agreement with the published "not significant" statement.

### 3.2 Charts and rendered pages

| Check | Result |
|---|---|
| Ring centre score equals the published score (47 pages) | 47 of 47 |
| Place text "#n of N" correct (47 pages) | 47 of 47 |
| Eleven dimension bars: printed value and bar width equal the data; N/A where a dimension does not apply | 47 of 47 |
| Dashboards: listed, scored, mean, median, highest; order by score; ranks (7 groups) | 7 of 7 after correction |
| Findings: central and state means, gap, interval printed as published; 11 gap bars; 10 least-visible bars | Pass |
| India map: one dot per register institution | 758 of 758 |
| Hindi switch: heading, navigation and `lang="hi"` attribute | Pass |
| Page errors in the browser during all checks | None |

### 3.3 Regression, accessibility and links

| Check | Result |
|---|---|
| Route sweep (535 routes, including every library and 40 unscored records) | 0 page errors, 0 empty headings |
| In-browser recomputation of 409 scores; rank consistency | 0 mismatches; 0 rank errors |
| Interactions: search, map state and band filters, reweighting, reset, self-check, live reading of IIT Ropar | All pass; live reading 64.1 equals the published score |
| axe-core WCAG 2.1 AA and best practice (18 routes) | 0 violations |
| Mobile width 375 px | No page-level horizontal overflow; wide tables scroll inside their own frame |
| Load time (local) | First contentful paint 0.41 s; total transfer 2.5 MB, mostly the 2.1 MB data file |
| 25 sampled library addresses | 23 answered (HTTP 200); 1 refused automated access (403, NIT Uttarakhand); 1 did not answer within 8 s (IIT Kharagpur) |

The two non-answering addresses are typical of government sites that block or throttle automated requests. They do not affect the published scores, which rest on the dated captures, but they show why every score carries its capture date.

## 4. Defects found and corrected during the audit

| No. | Defect | Cause | Correction | Effect |
|---|---|---|---|---|
| 1 | The Specialised institutes dashboard showed a median of 32.5; the true median is 32.55 | The browser's `toFixed` rounds the binary value 32.549999... down | The portal's number formatter now rounds half up after removing binary noise | Display only |
| 2 | The home page showed a Library bodies mean of 41.8 while the dashboard showed 41.9 (true mean 41.85) | The data pipeline used Python's round-half-to-even; the portal rounds half up | Peer-group means and medians are now stored with half-up rounding (`fix_v32.py`), and a new audit check (G3) tests this exactly | Two stored values changed: Specialised median 32.5 to 32.6; Library bodies mean 41.8 to 41.9. No score, place or band changed |
| 3 | The explorer introduction was terse and did not explain how to read a result | Wording | Rewritten introduction, plus a four-card "How to read a result" guide (score, place, band, not scored) in English and Hindi | Clarity |

After corrections 2 and 3, the workbook, both Word reports, the CSV files, the full-data JSON and the download ZIP were rebuilt and their checksums regenerated. All checks in Section 3 were then run again on the rebuilt files.

## 5. Expert assessment

**Construct.** LIBRA India measures the public evidence of library services, not their delivery, use or impact. This is stated on the home page, on every library record and in the method note. The construct is narrow but defensible: for remote users, and for an external assessor, a service that is not published is not findable. The portal is careful never to treat missing evidence as proof of absence.

**Comparability.** Places are given only within seven peer groups, so an IIT is compared with technology institutes and a state university with state universities. No all-India table is published. This meets the Berlin Principles on recognising the diversity of institutions.

**Reliability.** Internal consistency is adequate for a screening instrument (KR-20 0.879; Cronbach's alpha 0.809). Agreement with a hand audit of 16 libraries was 0.898 at the check level, with a rank correlation of 0.959; the mean absolute difference of 12.1 points shows that automated reading tends to under-score, so individual scores should be read as conservative.

**Transparency.** Every mark keeps its matching excerpt, every library record exports its evidence, the formula and weights are published, and a person can recompute every finding from the downloads with the supplied script. This is stronger than most institutional ranking systems currently in use in India.

## 6. Limitations and risks that must remain disclosed

1. **Weights are provisional.** The eleven weights (D1 11, D2 10, D3 11, D4 11, D5 10, D6 8, D7 8, D8 6, D9 7, D10 10, D11 8) were set by the developers. They have not yet been validated by an external expert panel. The reweighting tool lets users test how sensitive a place is to them.
2. **Coverage.** Only 409 of 758 institutions (54.0%) could be scored. 127 websites did not answer on repeated checks on 23 December 2026, 166 had no library page linked from the homepage, and 29 had no website. These institutions are listed with the reason, but the sample is not random, and state universities are under-represented among the scored.
3. **One page per library.** Scores rest on the central library page and the pages it links to directly, captured once. Services published elsewhere on an institutional site may be missed.
4. **Pattern matching.** Marks come from published text patterns, checked by hand only for the sample. Some false matches and misses remain likely.
5. **Rare checks.** Several checks are almost never met (open-access policy 0%; e-resource training, staff qualifications and staff training 2.4%). They discriminate little at present but signal clear gaps.
6. **Holdings.** Collection figures are shown for context only and are not scored; their association with the score was not significant.
7. **Governance.** There is no independent advisory board yet (Berlin Principle 14). One should be formed before LIBRA India is used for any formal accreditation or ranking purpose.
8. **NIRF.** Library evidence showed no significant correlation with NIRF 2025 institutional ranks. NIRF ranks are shown for context only and are never combined with LIBRA scores.
9. **Versions.** v3.2 scores are not comparable with v3.1 or earlier, because D11 (library staff) was added and G4 removed.
10. **Licensing and third-party content.** Excerpts quoted from institutional pages remain the property of those institutions and are reproduced for verification only. Map boundaries come from DataMeet (CC BY 4.0). The open licences proposed for the repository (MIT for code, CC BY 4.0 for data) are an assumption and should be confirmed by the owners before publication.
11. **Live reading.** The in-browser live measurement depends on public reader services. Its results are provisional, are labelled as such, and never enter the official register.

## 7. Recommendations

1. Convene an advisory panel of practising librarians from central and state institutions, IQAC coordinators and a ranking-agency representative to review the weights and the 57 checks before the next release.
2. Invite libraries to submit a correction or a better library address through a published form, and record every change in the corrections log.
3. Repeat the capture each year on a fixed date and publish change-over-time only within the same criteria version.
4. Extend the hand audit to at least 50 libraries, stratified by peer group, and publish the confusion matrix for each check.
5. Keep the automated audit (`independent_audit.py`, `chart_checks.py`) as a release gate: no data release should be published unless all checks pass.

## 8. Release verdict

All 42 independent data checks, all rendered-chart checks, the 535-route regression sweep and the accessibility scan pass on the final build. The three defects found were corrected and re-tested, and none changed any library's score, place or band. The portal, data and source code are fit for public release and for upload to GitHub, provided the limitations in Section 6 stay visible on the portal and in the repository README.

## Appendix: How to reproduce this audit

From the repository root:

```
python3 verify/audit/independent_audit.py site/data/libra.json site/data/downloads > audit_result.json
cd site && npx serve -l 4173 .      # in a second terminal
python3 verify/audit/chart_checks.py http://localhost:4173/ site/data/libra.json
```

The first command needs only Python 3 with NumPy; the second and third need Node.js and Playwright with Chromium.
