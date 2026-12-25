# LIBRA India release 4.0: pre-publication validation report

Date: 24 December 2026
Portal: https://YOUR-USERNAME.github.io/libra-india (redeployed 24 December 2026, 17:16 UTC)
Scope: the whole of release 4.0 was checked again from the beginning before the GitHub package was built: data, scores, evidence, global benchmark, downloads, reports, interface and accessibility.

## 1. Summary

Release 4.0 passed every test after four defects were corrected. A new validator was written for this purpose. It does not import or reuse the portal's scoring code, and all 63 of its checks passed. The earlier regression suites also passed in full. Once the fixes were made, the portal was redeployed, and the checksums of the live files match the local build. The GitHub package was then rebuilt. Its release gate, the independent audit run by the GitHub Pages workflow, needed one update and now passes 47 of 47 checks.

## 2. Tests and results

| Test | What it checks | Result |
|---|---|---|
| A. Structure (8 checks) | Version and change log; 61 core and 8 module checks; weights unchanged and summing to 100; 423 unique libraries; six academic peer groups; a 0/1 mark for every check; an excerpt for every mark; no private or deemed institutions | 8 of 8 |
| B. Recalculation (12 checks) | Dimension, core, module and total scores; bands at 75/60/45; parameter heads; competition ranks; peer-group summary; KR-20 (0.93) and alpha (0.891); per-check counts in the statistics; pages read (2,197); next-step lists | 12 of 12 |
| C. New marks (11 checks) | No mark removed since 3.9; 33 added marks, all logged in the evidence CSV; scores only rose (17 libraries); every new excerpt found word for word in its page or document; document counts (44 read, 25 scanned); no vendor manuals or institution-wide regulations; IIT Delhi credited and not-credited items confirmed against its own handbook text | 11 of 11 |
| D. Global benchmark (5 checks) | Reference counts and the 34 must-haves recomputed; India-specific checks never marked abroad; every reference mark traced to its own saved page; 5 references, 131 pages | 5 of 5 |
| E. Downloads (13 checks) | Manifest checksums; zip identical to the published files; 4.0 files present; scores in every library CSV equal the data file; CSV header states 69 checks; every workbook opens; README names 4.0 | 13 of 13 |
| F. Reports (7 checks) | Version and Release 4.0 section in both reports; KR-20 and alpha; peer-group and top-five tables; Word footers; method PDF; downloaded reports identical to rebuilt files | 7 of 7 |
| G. Interface (7 checks) | Hindi for every new string; bilingual 4.0 section; plan tab wiring; all scripts parse; no emoji; straight apostrophes; no government logos | 7 of 7 |
| Independent audit (release gate) | All scores, bands, places, register counts, findings and checksums recomputed from stored marks | 47 of 47 |
| Release audits 3.8 and 3.7 | Release-specific data and interface checks | 10 of 10; 11 of 11 |
| Planner check | Score projections and gains for 412 plans | 0 mismatches |
| Route sweep | 565 routes in English and Hindi | No errors, no empty headings |
| Accessibility (axe) | 58 routes | 0 violations |
| Smoke test | Home, desk, reports, workbook export | No errors |
| Browser check | Checks page shows 69 checks (English and Hindi); statistics show M9 = 21; benchmark page shows the new caution note; IIT Delhi plan tab | Passed, no script errors |
| Link check | The 20 distinct pages cited for the 33 new marks, and the 5 reference home pages | 24 of 25 returned HTTP 200; the Cambridge host timed out on this date (its 31 pages read earlier are saved) |
| Live deployment | Checksums of libra.json, app.js, recheck.js, index.html, manifest and a CSV | All match |

## 3. Defects found and corrected

1. **Stale statistic.** The statistics row "Libraries showing conferences or seminars (M9)" still read 13, although 21 libraries meet M9 after release 4.0. The update script now refreshes M9 and M10 with the other counts.
2. **CSV header.** The library CSV files were headed "Checks met (of 67)". The header is now derived from the number of checks and reads 69.
3. **Method text.** The checks page said the editorial action covers "each of the 67 checks", in both English and Hindi. The number is now computed from the framework, so it reads 69 and cannot drift again.
4. **Weak-areas table.** The method note's table of the eight least-published checks, and the sentence below it, still showed release 3.9 values. Both were regenerated: RV5 0.9%, I6 2.1%, S6 3.3%, Q2 3.5%, M6 4.0%, M10 4.5%, E1 4.7%, M9 5.0%.
5. **Release gate.** The GitHub workflow's independent audit still expected 59 core checks, so it would have blocked publication. It now expects 61 and passes.

The statement in the release 3.5 history that "M9 was met by 13 libraries" is correct for that release and has been left as it is.

## 4. Expert review of the evidence

**The 33 new marks.** All were read in context. Each one rests on a library document or library page that names the library and states the service. None comes from an institution-wide prospectus, regulation or vendor manual.

**The global benchmark.** All reference excerpts for the must-have checks were read. Most are navigation-level evidence: a menu item or a link name that shows a service is offered. Some matches are thin:

| Check | Reference | Excerpt seen |
|---|---|---|
| A1 | UCLA, HKU | an equipment catalogue; a cataloguing staff line |
| A2 | MIT | a department name |
| A3 | Toronto | unclear excerpt |
| R8 | UCLA | "research tools" |
| G1 | UCLA, HKU | not a mission statement |
| G2 | UCLA | "policy documents" in a metrics description |
| U6 | UCLA | a survey of audio-visual materials |
| U7 | MIT, Cambridge | "Study Space" only |
| S2 | MIT, Cambridge | weak |
| S4 | UCLA | general librarian text |

The reference libraries were tested with exactly the patterns used for Indian libraries, so changing the rule for them alone would break the principle of the same rules for all. The rule was therefore kept, and the limitation is disclosed. On a strict reading, A1, R8, U6, G1, U7 and S2 would fall below four of five references. A bilingual caution saying this now appears on the benchmark page and in the GitHub README. No Indian score depends on the benchmark.

## 5. Known issues not fixed in this release

- Map positions for NIT Delhi, IIIT Lucknow and IIIT Tiruchirappalli are approximate.
- Spam text appears on one Mizoram institution page.
- The hosts of the 67th to 71st ILA conferences have not been verified.
- The register entry in0361 carries the institution's own spelling "Unversity".
- Facebook, Instagram and LinkedIn pages need a login and cannot be read.
- The right-of-reply e-mail address is still blank and must be supplied before wider release.
- The service desk stores reports only in the user's browser.
- Several statistics labels on the checks page stay in English in Hindi mode.
- Wide tables (the LibQUAL+ survey and the benchmark) scroll sideways on mobile.
- The pipeline scripts use absolute working paths, which are documented in the README.

## 6. GitHub package

`LIBRA_India_v4.0_github.zip` (23.4 MB, 1,344 files, including this report in `docs/`) and `LIBRA_India_v4.0_github.tar.xz` (18.2 MB) hold:

- `site/`, the portal as deployed;
- `pipeline/`, with the release 3.9 and 4.0 steps and the saved document and reference texts;
- `verify/`, with the release gate, the 4.0 validator and its result;
- `docs/`, the reports;
- the Pages workflow, licences, CITATION.cff (version 4.0) and the README.

No file exceeds 50 MB, and no keys, tokens or passwords were found.
