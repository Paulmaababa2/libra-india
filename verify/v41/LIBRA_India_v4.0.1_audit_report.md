# LIBRA India: Accuracy, Development and Quality Assurance Audit

**Release audited:** criteria version 4.0, data revision 4.0.1
**Portal:** https://YOUR-USERNAME.github.io/libra-india (redeployed 24 December 2026, 18:17 UTC)
**Audit date:** 24 December 2026

## 1. Scope and evidence classes

This audit covered every register record, every statistic shown on the portal, all front-end code, the downloadable files and the GitHub package. The report labels each result by the kind of evidence behind it:

| Label | Meaning |
|---|---|
| **Verified** | Checked against an official or authoritative source that was retrieved during the audit |
| **Automated** | Established by a script or headless-browser test whose output is saved in the repository |
| **Manual** | Established by inspecting screenshots or pages by eye |
| **Not tested** | Could not be tested in this environment; stated as a limitation |

No overall accuracy percentage or quality score is given, because the evidence does not support one.

## 2. Records examined

| Item | Count | Evidence |
|---|---|---|
| Records at the start of the audit | 742 | Automated (register in `libra.json`) |
| Records added (Institutes of National Importance missing from the register) | 4 | Verified against the Wikipedia list of 173 Institutes of National Importance, then checked on each official website |
| Records removed (outside the academic scope) | 1 (India International Arbitration Centre) | Verified |
| Records after the audit | 745 | Automated |
| Central universities / State universities | 57 / 523 | Verified against the UGC lists (`ugc_type1.json`, `ugc_type2.json`) |
| Technology / Management / Medical / Specialised institutes | 87 / 22 / 25 / 31 | Verified against the list of Institutes of National Importance |
| Verification level: Verified | 453 | Automated rule (definition below) |
| Verification level: Partially verified | 271 | Automated rule |
| Verification level: Verification pending | 21 | Automated rule |
| Establishment year with a stated source | 164 | Wikipedia "Founded" column (secondary source, not checked against each Act) |
| Establishment year shown as "Not available" | 581 | The UGC lists hold no establishment year for any of their 580 records; none was inferred |
| UGC status (2(f) or 2(f) and 12B) recorded | 578 of 580 universities | Verified against the UGC lists; in0063 and in0064 could not be matched unambiguously |
| Contact details | Not available for all records | The UGC lists hold no contact fields; none were inferred |

The verification levels are defined in the data and shown on every record page. **Verified** means the name, state and type come from an official UGC list and the official website answered when checked. **Partially verified** means either an official listing whose website did not answer or is not given, or a secondary-list record whose website answered. **Verification pending** covers secondary-list records whose website did not answer, newly added records, and records flagged as duplicate or merged.

Coverage is stated plainly on the portal and in the downloads. 423 of 745 register institutions (56.8%) were scored. The register is a list of UGC-listed government universities and Institutes of National Importance, not a census of all libraries in India.

## 3. Factual corrections made

The audit logged 63 corrections, bringing the total to 119. Each one is in `data_corrections.csv`, with the old value, the new value and the reason. No score or rank changed.

| Priority | Issue | Records | Correction | Source | Status |
|---|---|---|---|---|---|
| High | Four Institutes of National Importance were missing | in0758 AIIMS Jodhpur, in0759 ITRA Jamnagar, in0760 Rashtriya Raksha University, in0761 National Forensic Sciences University | Added as Verification pending and not scored | Wikipedia, "Institutes of National Importance"; official websites rru.ac.in (HTTP 429) and nfsu.ac.in (HTTP 200) | Resolved |
| High | Wrong website address: the UGC list gives the address of another university | in0189 RMLNLU (rmlau.ac.in belongs to Dr. Ram Manohar Lohia Awadh University); in0445 RGUKT (rgukt.in belongs to RGUKT Andhra Pradesh) | Corrected to rmlnlu.ac.in and rgukt.ac.in. in0189 is no longer treated as a duplicate of in0187 | RMLNLU Madhu Limaye Library pages; rgukt.ac.in | Resolved; both are now Verification pending or not reachable, never scored as zero |
| High | Malformed addresses in the UGC list | in0353 ("http://http://"), in0422 (stray quotation mark), in0287 (wrong host and trailing comma), in0384 (trailing comma) | Corrected; in0287 to https://kksu.org/ (HTTP 200) | UGC lists; kksu.org; institutional homepages | Resolved |
| High | Duplicate listing under a former name | in0521 Bengal Engineering and Science University | Flagged as a duplicate of IIEST Shibpur (in0729); kept as a UGC listing | Wikipedia, "IIEST, Shibpur"; NITSER (Amendment) Act 2014 | Resolved |
| High | Map positions placed in another state | in0176, in0150, in0432, plus 19 further positions (state-level or at another institution) | Re-geocoded with OpenStreetMap; the method is recorded for every record | Nominatim results (`geo2.json`, `nom_rru_nfsu.txt`) | Resolved; 17 town-level and 5 state-level positions remain approximate |
| Medium | "Null" or "NA" given as the website, so the record was marked as not reachable | in0128, in0214, in0356, in0372, in0374, in0555 | Address set to not available; status "No website in the official list" | UGC lists | Resolved |
| Medium | Merged institution | in0536 U.P. King George's University of Dental Sciences | Flagged as now the Faculty of Dental Sciences of KGMU (in0299) | kgmu.org dental education page; Wikipedia, "King George's Medical University" | Resolved |
| Medium | Non-academic body on the register | in0735 India International Arbitration Centre | Removed and logged in `removed_v41` | Its statutory function as an arbitral institution | Resolved |
| Medium | Identical display names | in0063/in0064, in0172, in0174/in0178 | City or state added to the display name; the official name field is unchanged | Official addresses (aujodhpur.ac.in, aukota.org) and the UGC state field | Resolved |
| Low | Capitalisation and double spaces in names | in0522 ("THe"), in0276, in0277, in0278 | Display text corrected; the UGC name is kept on record | UGC lists | Resolved |
| Low | The institution's own spelling "Unversity" | in0361 | Kept as published | The institution's website | Accepted |

The list of 173 Institutes of National Importance reconciles as follows: 8 are UGC Central universities already on the register, 1 (IIAC) was removed, and 164 are on the register as institutes. The Ministry of Education page could not be read (it returned a cookie stub), so the Wikipedia list, compiled from Ministry notifications, was used. Records that rest on it carry a secondary-source note.

## 4. Technical issues identified and resolved

| Priority | Issue | Fix | Evidence | Status |
|---|---|---|---|---|
| Critical | The Downloads/Data page crashed with "ReferenceError: tbl is not defined" after the record-verification card was added | Global `verTbl` helper added | Automated (adversarial test: 0 page errors) | Resolved |
| High | The live measure had no timeout and could hang on a slow reader | `tfetch` added with a 20 s AbortController timeout per reader | Automated (debug run: IIT Delhi reading returned in under 4 s); invalid input gives "Please enter a web address." | Resolved |
| High | Statuses had no Hindi labels | Every status is now bilingual through `tr(en, hi)` | Automated (validate_v41 V18) and Manual (Hindi screenshots) | Resolved |
| High | The release gate did not check the 4.0.1 data | Validators updated; new 20-check `validate_v41.py` | Automated | Resolved |
| Medium | No Content-Security-Policy; inline `onsubmit` handlers | CSP meta added; handlers replaced with one capture-phase listener | Automated (`csp_check.py`: fonts and the reader load, other origins blocked, the form does not reload) | Resolved; `'unsafe-inline'` kept for styles only |
| Medium | Stored findings were stale (web presence, state shares, recheck) | Recomputed from the register | Automated (independent audit R1, R9) | Resolved |
| Medium | Use of third-party readers was not disclosed | Disclosure added to the live-measure and recheck panels | Manual | Resolved |
| Medium | The method note said no position lay outside its state; the INI count was given as 162 instead of 164 | Text regenerated from data | Automated (validate_all F1) | Resolved |
| Low | No canonical URL, robots.txt or sitemap.xml; og:image was relative | Added and made absolute | Automated (live hashes match) | Resolved |
| Low | Unused assets (two hero images, four logo variants, an unlinked xlsx and md) | Moved out of the site to `removed_assets/` | Automated (live URLs now return 404) | Resolved |
| Low | Checkboxes below a comfortable tap size | Enlarged to 18 px inside labels 29 to 46 px tall | Automated (`tap_check.py`) | Resolved |
| Low | Unknown routes fall back to the home page | Kept; bad record ids show "Record not found" | Automated | Accepted |
| Low | Payload: libra.json is 3.65 MB, first load about 5.0 MB | Not reduced in this revision | Automated (27 requests, 4,973.6 KB) | Open |

## 5. Features tested and results

All browser tests ran in headless Chromium against the local build. The deployed files were then confirmed to be byte-identical to that build by SHA-256 hash: index.html, libra.json, app.js, measure.js, recheck.js, manifest.json, robots.txt and sitemap.xml.

| Feature | Result | Evidence |
|---|---|---|
| Route sweep (pages, records, rankings, map, dashboard, downloads, method, desk) | 333 + 232 routes, no console or page errors, no empty headings | Automated (`site_tests` a, b) |
| Scores and ranks recomputed in the browser | 423 scores, 0 mismatches; ranks consistent | Automated (`site_tests` c) |
| Register total and map markers | 745 and 745 | Automated |
| Search, re-weighting, reset, checklist | Working (checklist 6.8 = 6.8) | Automated |
| Score planner | 423 libraries and 412 plans checked, 0 mismatches | Automated (`planner_check.js`) |
| Hostile input (16 inputs across 18 routes, including script and markup payloads) | 0 scripts executed, 0 dialogs | Automated (`adversarial_test.py`) |
| Invalid routes (7) | "Record not found" or "Check not found"; unknown hashes fall back to the home page | Automated |
| Refresh and direct URLs | Correct page restored | Automated |
| Responsive layout at 360, 375, 768 and 1280 px | No horizontal overflow on nine key pages; wide tables scroll inside their wrappers | Automated; Manual (mobile screenshot) |
| Keyboard | Skip link is the first tab stop; visible focus style present | Automated |
| Accessibility (axe-core) | 58 routes, 0 violations | Automated (`site_eval`) |
| Downloads | 48 files; SHA-256 checksums match; register.csv 745 rows; GeoJSON 745 features | Automated (validate_all, independent audit) |
| Live measure and "Check again now" | Working through the third-party reader | Automated (debug run); the harness wait in one test timed out, a test artefact |
| Data validators | validate_v41 20/20; validate_all 63/63; independent audit 47/47; audit_v37 11/11; audit_v38 10/10 | Automated |
| Map points outside the state outline | 8, all explained by base-map artefacts (Arunachal spelling, Ladakh within J&K, Puducherry enclaves) | Automated (`geo_check_after.json`) |
| Service desk, survey and right of reply | Stored in the visitor's browser only; nothing is sent | Manual review of the code; disclosed on the portal |

## 6. Security, privacy, accessibility and performance

**Security (Automated).** A pattern scan of every script and index.html found no API keys, tokens, passwords or secrets. All dynamic text passes through an escaping function before insertion. The CSP limits scripts to the site's own origin and network calls to the site and the two disclosed readers. There is no login or server, so there is no authentication to review.

**Privacy (Manual).** The portal collects no personal data. Desk, survey and reply entries stay in localStorage on the visitor's device. No personal contact details of library staff are published; contact fields read "Not available".

**Accessibility (Automated and Manual).** axe-core reported 0 violations on 58 routes. The skip link, focus styles, a visually hidden class for screen-reader text, labelled form controls and a bilingual language switch are all in place. A real screen reader (NVDA, JAWS, VoiceOver) was not tested, so full WCAG 2.2 AA conformance cannot be claimed.

**Performance (Automated).** First load is 27 requests and 4,973.6 KB, dominated by libra.json (3.65 MB). Performance on the production CDN and on slow mobile networks was not measured.

**Licensing.** Code is under the MIT Licence and data under CC BY 4.0. Map outlines come from DataMeet (CC BY 4.0) and place data from GeoNames (CC BY 4.0) and OpenStreetMap (ODbL). Excerpts from institutional websites remain the property of those institutions.

## 7. Credibility and transparency

The Method page now covers the methodology, the inclusion and exclusion rules, the six peer groups, sources and verification levels, coverage and limits, the right-of-reply route, and a new section, "Version history and citation". That section holds a release table from 3.1 to 4.0.1, an APA 7 citation and a non-endorsement statement. The portal states throughout that it is an independent research initiative, not an official ranking, and that it is not affiliated with UGC, NIRF, NAAC or the Ministry of Education.

Recommended citation:
LIBRA India. (2026). *LIBRA India: Service quality ranking of government libraries in India* (Release 4.0.1) [Web portal and data set]. https://YOUR-USERNAME.github.io/libra-india

## 8. Remaining limitations and unresolved issues

| Priority | Item | Status |
|---|---|---|
| High | 109 websites were not reachable on the 23 and 24 December rechecks; their libraries are unscored, never scored as zero | Open, depends on the institutions |
| Medium | 7 records with corrected or added websites (4 added INIs, 3 corrected addresses) await a full reading under the same rules | Open, by design |
| Medium | Establishment years for 164 institutes rest on a secondary source; university years are not available | Open, disclosed |
| Medium | Live measure and recheck depend on r.jina.ai and api.allorigins.win | Open, disclosed |
| Medium | Service desk, survey and right of reply have no backend; the reply e-mail address is not set | Open; needs a separate service to collect submissions |
| Medium | Only Chromium was tested; Firefox, Safari and real screen readers were not | Not tested |
| Low | 17 town-level and 5 state-level map positions | Open, recorded per record |
| Low | in0063 and in0064 lack UGC status | Open |
| Low | State names, sources and recheck notes stay in English in Hindi mode | Open |
| Low | Google Fonts is an external dependency | Open |
| Low | Social media pages that need a login were not read; ILA conference hosts for the 67th to 71st meetings are unverified; one state page carries spam | Open, disclosed |
| Low | Pipeline scripts contain absolute paths | Open, noted in the README |

## 9. Production readiness

The static portal is ready for public release as a **pilot research resource**, provided the limits above stay visible. The evidence for this is the automated tests in section 5 and the confirmed hash match between the local build and the deployed files.

The GitHub package works on GitHub Pages without changes to routing: navigation uses hash routes, so direct URLs and refresh need no 404.html fallback, and all asset paths are relative. The workflow publishes only if the independent audit passes. Before publishing on Pages, set the absolute portal address in the canonical, og:url and og:image tags and in sitemap.xml and robots.txt with tools/set_site_url.py. Collecting desk, survey or reply submissions centrally would need separate backend hosting.

## 10. Sources consulted

- University Grants Commission. (2026). *List of Central Universities* and *List of State Universities* [Data set]. https://www.ugc.gov.in (retrieved as `ugc_type1.json`, `ugc_type2.json`).
- Wikipedia contributors. (2026). *Institutes of National Importance*. https://en.wikipedia.org/wiki/Institutes_of_National_Importance
- Wikipedia contributors. (2026). *IIEST, Shibpur*. https://en.wikipedia.org/wiki/IIEST,_Shibpur
- Wikipedia contributors. (2026). *King George's Medical University*. https://en.wikipedia.org/wiki/King_George%27s_Medical_University
- King George's Medical University. (n.d.). *Dental education*. https://www.kgmu.org/dental_education.php
- Kavikulaguru Kalidas Sanskrit University. (n.d.). *KKSU University* [Homepage]. https://kksu.org/
- Dr. Ram Manohar Lohiya National Law University. (n.d.). *Madhu Limaye eLibrary*. https://nlul.refread.com/#/home
- National Institutes of Technology, Science Education and Research (Amendment) Act, 2014. https://www.legitquest.com/act/national-institutes-of-technology-science-education-and-research-amendment-act-2014-repealed/70D2
- OpenStreetMap contributors. (2026). *Nominatim search results* [Data set]. https://nominatim.openstreetmap.org
- Ministry of Education. (n.d.). *Institutions of national importance*. https://www.education.gov.in/en/institutions-national-importance (not readable: returned a cookie stub)
