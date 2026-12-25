# LIBRA India 4.3.1: launch check before publishing on GitHub

Checked on 24 December 2026. Criteria version 4.0, data revision 4.0.1. Scores, bands and places are unchanged (data file SHA-256 prefix 4cec85f36a7d).

## 1. Corrected in this check

| Item | What was wrong | Correction |
|---|---|---|
| Limitations on the Method page | Said that one web page per library is read. In fact 2,197 pages were read, a median of 2 per library and up to 31 | Rewritten from the data in English and Hindi; now also covers partial verification, the Innovation tab, social media and S3 |
| Service desk heading | "Real-time feedback from readers" overstated a pilot that keeps records only in the reader's browser | Renamed "Reader service desk (pilot)", with a sentence saying the records are not sent anywhere |
| Citation on the portal | Gave "Release 4.0.1" (the data revision) while CITATION.cff gave the portal version | Now reads "Version 4.3.1; data revision 4.0.1" |
| README limitations | Map figures were out of date (17 and 5) | Replaced with current counts and the further limits listed in section 2 |
| Release gate | Writing the portal address into the downloads changed two files without updating their checksums, so the GitHub Action would have refused to publish | Both scripts now recompute SHA256SUMS.txt; the gate passes 47 of 47 |
| Reply contact | No way to set the address that requests should be sent to | `tools/set_site_url.py --contact <address>` sets it |
| Repository clutter | Compiled Python caches; unused draft folder in the published site | Removed |

## 2. Marked as uncertain, and stated on the portal or in the README

- **Partial verification:** 110 of the 423 scored libraries belong to register records that are only partially verified. Each record states its reason.
- **Not yet assessed:** 21 register records are still marked "Verification pending" and are not scored.
- **Secondary source:** 164 establishment years come from Wikipedia ("Institutes of National Importance"), not from an official list.
- **Map positions:** 63 are approximate (town or place level), and 5 of these are known only at state level.
- **Library pages found by address:** 30 library pages were found at the common library address on the institution's own domain, not through a link from the homepage.
- **Innovation tab:** this is automated discovery. In the last hand check of 40 items, 32 were correct, 4 weak and 4 wrong; the wrong ones were removed.
- **Social media:** platforms that require a login are recorded as linked but not readable. Only publicly shown counts are used.
- **Weights:** these have not yet been validated by an independent expert panel.
- **Staff qualifications (S3):** this check remains in the 4.0 scoring rule for comparability, but it is not suggested to any library.
- **Self-declarations:** these stay in the browser and are not scored until a public page confirms them.
- **Evidence quotes:** some quotations from library websites name software or tools, including AI tools. They are left verbatim because they are the evidence for the marks.

## 3. Tests run

- **Routes:** 333 routes with no errors.
- **Adversarial test:** no script injection, no console or page errors, and no horizontal overflow at 360, 375, 768 or 1280 px.
- **Validation and audits:** validation passed 20 of 20, the independent audit passed 47 of 47 on both the live folder and the GitHub copy, and the final check found no errors.
- **Accessibility:** axe (WCAG 2.2 AA rules) found no violations on 14 routes or on the new and changed pages.
- **Dry run of publishing:** a test address and contact were set on a copy, the gate passed, and 10 main routes opened from a sub-folder (as on GitHub Pages) with no errors or missing files.
- **Syntax:** every JavaScript and Python file in the package parses and every JSON file loads.

## 4. Steps before upload

1. Run `python3 tools/set_site_url.py https://<user>.github.io/<repository>`. Add `--contact <address>` if you want reply requests by e-mail.
2. Create the repository and upload the folder. Under Settings, Pages, choose GitHub Actions as the source.
3. Push to `main`. The site is published only if the audit gate passes.
