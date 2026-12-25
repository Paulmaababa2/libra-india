# LIBRA India

**Service Quality Ranking of Government Libraries in India**

LIBRA India measures the public web evidence of academic library services in central and state government institutions in India. For each library it reads the library website, its linked service pages and its linked library documents, records which of 69 service checks are visible, and places the library only among libraries of the same kind. It is intended for libraries, IQAC cells and ranking agencies that want a transparent, reproducible starting point for quality assurance.

- Portal: https://YOUR-USERNAME.github.io/libra-india (set with `tools/set_site_url.py`)
- Version 4.3.5 (25 December 2026): criteria version 4.0, data revision 4.0.2
- Status: proposed framework and pilot assessment. LIBRA India is an independent research initiative. It is not an official government ranking and is not affiliated with UGC, NIRF, NAAC or the Ministry of Education.
- Designed and Developed by Snehasish Paul
- Register: 747 academic institutions (all 57 UGC Central and 523 UGC State universities as listed by UGC, 164 Institutes of National Importance from the source table, two functioning AIIMS added in the coverage check, and IISc). 423 libraries are scored. The register is not a census of all libraries in India. Private and deemed universities are excluded.
- Checks: 61 core checks in eleven dimensions and 8 academic module checks (69 in total)
- Interface: English and Hindi

## What a score means

A score from 0 to 100 is the weighted share of service checks for which public evidence was found (core checks 75%, academic module 25%). The same rules apply to every library, and marks are added only from published evidence. A mark shows that a service is visible; it does not verify delivery, use or impact, and missing evidence is not proof that a service is absent. Places are competition ranks within one of six peer groups. There is no all-India table. Institutions that could not be read are listed with the reason and are never scored as zero. Libraries may send a right of reply with evidence, which is reviewed under the same rules.

## Release 4.3.5 (25 December 2026)

- The colour scheme returns to the earlier navy and gold design: dark navy top strip, home banner, ranking chooser and footer, with gold accents on the search button, slide dots and language switch.
- The light sky blue surfaces of releases 4.3.3 and 4.3.4 are withdrawn. Every page and feature added since then is kept and takes the navy and gold colours.
- Colour contrast was checked on 20 pages in English and Hindi with no failures.
- No data, score or rank has changed.

## Release 4.3.4 (24 December 2026)

- The light sky blue surfaces are a shade deeper, a soft cool blue that keeps dark navy text and stays well short of the former dark navy.
- Colour contrast was checked again on 11 main pages in English and Hindi with no failures.
- No data, score or rank has changed.

## Release 4.3.3 (24 December 2026)

- The dark navy surfaces (top strip, home banner, ranking chooser, section bars, table heads, practice and service desk panels, footer) now use light sky blue with dark navy text, so they sit with the white pages.
- Small buttons, chips and badges keep their navy fill so they stay easy to read and press.
- Group colours on the ranking cards are unchanged.
- Colour contrast was checked on 11 main pages in English and Hindi with no failures.
- No data, score or rank has changed.

## Release 4.3.2 (24 December 2026)

- Register coverage check against the UGC and Institutes of National Importance lists: two functioning AIIMS (Rewari, Awantipora) added as Verification pending and not scored; a bilingual section on the Method page gives the reason for every group not on the register. Record: docs/LIBRA_India_register_coverage_check.md. Scores and ranks are unchanged.

## Release 4.3.1 (24 December 2026)

- Portal address and reply contact made configurable (`tools/set_site_url.py`); citation and share card read the address at run time.
- The pilot service desk is described as browser-only; the citation now gives the portal version and the data revision.
- Unused draft files removed from the published site folder.
- Launch check, corrections and items marked as uncertain: docs/LIBRA_India_v4.3.1_launch_check.md.
- Pipeline scripts refer to a working folder `/srv/libra`. Change it to the folder that holds your copy before running them.

## Release 4.3 (24 December 2026)

- New profile tab, Staff and users: leadership, staff training and deputation, programmes conducted, innovation projects, new collections, user interaction and user feedback, each marked Done or Not seen, with points under the published rule.
- Staff qualifications (S3), staff posts (S6) and extra social platforms are no longer suggested. S3 remains in the 4.0 scoring rule for comparability and is proposed for review at the next edition.
- "We have or maintain this" self-declaration, recorded in the right-of-reply request and not scored until a public page confirms it.
- Scores unchanged. See docs/LIBRA_India_v4.3_staff_and_user_centric_note.md.

## Release 4.2 (blue and white palette, feature guide and sharing)

The interface uses one blue scale on white, with version-tagged asset links. The home page has a short guide to the portal's main features, and every scored profile has a share panel and an evidence card (SVG, PNG or embed code) that repeats only published values and links back to the profile. Scores and `data/libra.json` are unchanged. Details, test results and the steps to obtain a Zenodo DOI for this repository are in `docs/LIBRA_India_v4.2_design_and_visibility_note.md`.

## Release 4.1 (innovation and emerging practices profiles)

Each scored library profile has a new Innovation tab: a maturity matrix, an evidence explorer with source links and retrieval dates, a timeline, recent innovations, documented outcomes, a peer comparison, opportunities and a live re-read of the library home page. Scores, ranks, checks and `data/libra.json` are unchanged. The innovation data is in `site/data/innov/`, built by `pipeline/v42/corpus.py` and `pipeline/v42/innov_extract.py` from pages already captured. Equivalent services described in different words are mapped to 20 service ids, and stages (planned, experimental, operational, integrated, impact demonstrated) are assigned only from explicit wording in the same sentence. The method, spot-check results and limitations are in `docs/LIBRA_India_innovation_profiles_method.md`.

## Data revision 4.0.1 (accuracy and quality assurance audit)

- Every register record was checked against the UGC university lists, the list of Institutes of National Importance and the institution's own website. Four omitted Institutes were added as verification pending (AIIMS Jodhpur, ITRA Jamnagar, Rashtriya Raksha University, National Forensic Sciences University); IIAC was removed as out of scope; malformed or wrong website addresses, Null/NA entries, duplicate and merged listings, display names and 22 map positions were corrected. 63 corrections were logged (119 in total, `site/data/downloads/data_corrections.csv`).
- Verification levels per record: 453 verified, 271 partially verified, 21 verification pending.
- Establishment year is shown only where a source holds it: 164 Institutes from the Wikipedia list of Institutes of National Importance (a secondary source, not checked against each Act). The UGC lists hold no establishment year, so universities show "Not available". Contact details are not published by the UGC lists and are never inferred. UGC status (2(f) or 2(f) and 12B) is recorded for 578 of 580 universities.
- No scores changed. Newly reachable or added libraries are not scored until they can be read to the same depth as the others.
- Fixes to the portal: a crash on the Data page, a 20-second timeout for the live reading, a Content-Security-Policy, removal of inline handlers, Hindi labels for every status, a record-verification card, a version history and recommended citation on the Method page, canonical URL, robots.txt and sitemap.xml, and removal of unused assets. The full audit report is `docs/LIBRA_India_v4.0.1_audit_report.md`.

## Hosting notes

- The portal is fully static and uses hash routing (`#/...`), so direct URLs and refresh work on GitHub Pages without a 404.html fallback. All asset paths are relative.
- `index.html` (canonical, og:url, og:image) and `site/sitemap.xml`, `site/robots.txt` carry the placeholder address https://YOUR-USERNAME.github.io/libra-india. Set the real address once with `python3 tools/set_site_url.py https://<user>.github.io/<repository>` before publishing. The citation and share card read the address from the browser, so they need no change.
- Features without a backend: the service desk, the user survey and the right-of-reply form store entries only in the visitor's browser (localStorage) and send nothing. The live "Check again now" and live measure read pages through two third-party readers (r.jina.ai and api.allorigins.win); the portal discloses this. Fonts are loaded from Google Fonts.

## Release 4.0

- Linked library PDFs (handbooks, best-practice and annual documents) are now read for a fixed set of checks, with strict filters so that institution-wide documents cannot create marks. 44 documents were read for 36 libraries; 25 scanned PDFs could not be read and gave no marks.
- 33 new marks were credited to 17 libraries; 17 scores rose and none fell. No mark was removed.
- A global benchmark reads five reference libraries (MIT, Cambridge, Toronto, UCLA and HKU; 131 pages) with the same patterns. A check seen at four or more of the five is shown as a global must-have (34 checks). Each library's plan tab lists the global must-haves not yet seen, and a "Check again now" button re-reads the live site in the browser.
- Reliability: KR-20 0.93, Cronbach's alpha 0.891. Bands (75/60/45): 11, 45, 74 and 293 libraries.

The benchmark matches words, not quality. Some reference matches are thin (for example a link name only); on a strict reading A1, R8, U6, G1, U7 and S2 would fall below four of five references. The portal states this on the benchmark page.

## Repository layout

| Folder | Contents |
|---|---|
| `site/` | The static portal (HTML, CSS, vanilla JavaScript). `site/data/libra.json` drives every view; `site/data/downloads/` holds the CSV, Excel, Word, JSON and GeoJSON downloads with SHA-256 checksums |
| `pipeline/` | Scripts and inputs that build the data: register, captures, scoring, findings, workbook, reports and downloads. `pipeline/v38/`, `pipeline/v40/` and `pipeline/v41/` hold the release 3.9, 4.0 and 4.0.1 steps, the document and reference-library texts that were read, and the evidence CSVs |
| `verify/` | Test suites: the independent audit used as the release gate (`verify/audit/`), the release 4.0 validator (`verify/v40/`), the 4.0.1 record validator, adversarial and security tests (`verify/v41/`), route sweep, accessibility scan and smoke tests |
| `docs/` | Findings and data report, method and coverage note (Word, PDF, Markdown), earlier audit reports, conference pack and logo files (`docs/brand/`) |

## View the portal locally

```
cd site
python3 -m http.server 4173
```

Then open http://localhost:4173. Any static web server will do.

## Publish with GitHub Pages

1. Create an empty repository on GitHub and upload the contents of this folder (or push it with Git).
2. In the repository settings choose **Pages, Build and deployment, Source: GitHub Actions**.
3. Push to `main`. The workflow in `.github/workflows/pages.yml` first runs the independent audit as a release gate and publishes `site/` only if every check passes. The portal is then available at `https://<user>.github.io/<repository>/`. All paths are relative, so it works from a sub-folder.

## Rebuild release 4.0

The release 4.0 step starts from the release 3.9 data (`pipeline/v40/libra_pre40.json`) and the saved document texts. Run from `pipeline/` (Python 3.10 or later with NumPy and openpyxl):

```
python3 v40/v40_update.py
python3 v40/global_score.py
python3 insights.py
python3 v40/patch_md_v40.py && python3 v40/patch_md_v40b.py
python3 build_xlsx4.py && python3 nirf_sheets.py && python3 feedback_sheet.py && python3 cite_off.py && python3 v36/engagement_sheets.py
python3 build_downloads.py
```

After `v40_update.py`, the global benchmark and insights must be embedded again in `site/data/libra.json`. The scripts were written in a working environment and contain absolute paths (`/srv/libra/...`); adjust these before running them elsewhere. The fetch scripts (`v40/doc_fetch.py`, `v40/global_fetch.py` and the crawl scripts) request live websites and are not needed to reproduce the published release.

## Verify the release

From the repository root:

```
python3 verify/audit/independent_audit.py site/data/libra.json site/data/downloads > audit_result.json
```

This recomputes every score, band, place, peer-group statistic, register count, finding and download checksum from the stored marks, without using the portal's scoring code. Release 4.0.1 result: 47 of 47 checks passed.

`verify/v40/validate_all.py` is a second, independent validator for release 4.0 (63 checks): structure and weights, recomputed scores, ranks and reliability, the trace of every new mark to a verbatim excerpt in its source text, the global benchmark traced to saved reference pages, download checksums and file headers, report figures, and bilingual interface strings. Its result is in `verify/v40/validation_v40.json` (63 of 63 passed). With the portal running locally and Playwright installed, the route sweep (565 routes, no errors), the accessibility scan (58 routes, no axe violations) and the smoke tests can be run from `verify/`.

`verify/v41/validate_v41.py` checks the 4.0.1 record audit (20 checks: addresses, placeholders, unique names, shared domains, verification levels, sources, establishment provenance, UGC status, coverage and peer counts, Hindi statuses, map bounds and point-in-polygon). Result: 20 of 20 passed (`verify/v41/validate_v41.json`).

To rebuild revision 4.0.1, run `python3 v41/v41_fix.py` (starts from `v41/libra_pre41.json`), then `python3 v41/patch_md_v41.py` and the workbook and download steps listed above.

## Before publishing

1. Run `python3 tools/set_site_url.py https://<user>.github.io/<repository>` and, if requests should reach you by e-mail, add `--contact <address>`. Until a contact is set, the right-of-reply page asks libraries to keep the downloaded request file.
2. Upload the folder, choose GitHub Actions as the Pages source and push to `main`.
3. The release gate runs the independent audit; the site is published only if every check passes.

## Limitations

The weights are provisional and have not yet been validated by an external expert panel. 423 of 747 institutions (56.6%) could be scored; the others had no library page, an unreachable website or too little text, and are listed with the reason. Scores rest on published text patterns, so a service that exists but is not published is not credited. Social media pages that require a login cannot be read. Map positions come from PIN codes and place search; 63 are approximate (town or place level) and 5 of those are known only at state level. 110 of the 423 scored libraries belong to register records that are only partially verified, and 164 establishment years are taken from a secondary source (Wikipedia). The Innovation tab is automated discovery: in the last hand check of 40 items, 32 were correct, 4 weak and 4 wrong (the wrong ones were removed). The staff-qualification check (S3) remains in the 4.0 scoring rule for comparability and is not suggested to libraries. Self-declarations made with "We have or maintain this" stay in the browser and are never scored until a public page confirms them. 109 websites were unreachable on the 23 and 24 December 2026 recheck. Only Chromium was tested; Firefox, Safari and real screen readers were not.

## Licence

Code (`site/assets`, `pipeline/*.py`, `pipeline/*.js`, `verify/`) is released under the MIT Licence (`LICENSE`). Data, reports and documentation are released under Creative Commons Attribution 4.0 International (`LICENSE-DATA.md`). Text excerpts and document texts from institutional websites remain the property of those institutions and are reproduced only so that each mark can be verified. Map outlines: DataMeet (CC BY 4.0). Place data: GeoNames (CC BY 4.0) and OpenStreetMap contributors (ODbL). Third-party library axe-core (`verify/eval/axe.min.js`) is under the Mozilla Public Licence 2.0.

Corrections and better library addresses are welcome through the repository's Issues page.

## Evidence archives

The raw text of the captured library pages (1,031 text files) is stored as five zip archives in `pipeline/evidence_archives/`, with a SHA-256 checksum for each in that folder's README. Unzip an archive in the repository root to put its files back in their original folders. The portal itself (`site/`) does not need them.
