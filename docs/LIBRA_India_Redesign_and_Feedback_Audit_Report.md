# LIBRA India: Interface Redesign and User Feedback Layer

Audit report for release 3.3 (24 December 2026). Criteria version 3.2 is unchanged.

Designed and Developed by Snehasish Paul. Portal: https://YOUR-USERNAME.github.io/libra-india

## 1. Scope

The release has two parts. The first adds a layer of published user feedback for each scored library. The second redesigns the interface and brand of the working portal. Neither part changes the research objectives, the 11 dimensions, the 57 core items, the weights, the scoring rules or the places. A comparison against the deployed release 3.2.1 found no difference in any library record or framework section apart from the added feedback fields (check U6, Section 5).

## 2. User feedback layer

### 2.1 What was collected

Published feedback was reviewed library by library for the 409 scored libraries. Four signals were recorded:

- a feedback channel offered by the library (form, e-mail address or register);
- library-specific testimonials;
- a suggestion or 'ask the librarian' service;
- published results of a library user survey.

Every candidate was opened and checked by hand. Of the 24 testimonial pages found, 11 were rejected because they were institution, programme, placement or recruiter testimonials. All 4 candidate survey reports were rejected because they covered the whole institution (IQAC or student feedback) rather than the library.

| Peer group | Scored | Feedback channel | Library testimonials | Suggestion service |
|---|---|---|---|---|
| Technology institutes | 65 | 22 | 4 | 3 |
| Management institutes | 17 | 12 | 4 | 1 |
| Medical institutes | 11 | 4 | 1 | 0 |
| Specialised institutes | 14 | 6 | 0 | 1 |
| Central universities | 45 | 22 | 2 | 3 |
| State universities | 253 | 101 | 2 | 4 |
| Library bodies | 4 | 3 | 0 | 0 |
| All | 409 | 170 | 13 | 12 |

At least one accepted signal was found for 176 of the 409 libraries. No published library survey result and no external rating was recorded.

### 2.2 Why Google ratings are not included

Ratings on Google Maps and similar platforms could not be added, for three reasons:

1. **No API access.** No Google Places API key is available.
2. **Terms of service.** The Maps terms do not allow scraping, and they limit how long ratings may be stored and require attribution.
3. **Wrong unit.** Where a listing exists, it usually rates the whole campus rather than the library.

A script, fetch_google_ratings.py, collects ratings one library at a time through the official Places API and records attribution and the retrieval date. It has not been run. Once a key is supplied, ratings can be added for libraries with their own listing and refreshed every 30 days.

### 2.3 Where feedback sits in the framework

User feedback already has a scored criterion: U6 in dimension D10 (User services). The new layer is reported alongside the score but is not weighted. Testimonials are chosen by the library and are not an independent sample of users. Weighting them, or changing the D10 weight, would alter the methodology that this release was asked to preserve. The layer appears in four places:

- on each profile under the new User feedback tab;
- in the Findings page, as a bar chart by peer group;
- in the workbook, as a User feedback sheet;
- as the download user_feedback.csv.

## 3. Interface and brand changes

### 3.1 Identity

- **Logo (version 4).** A new symbol combines an abstract open book with three ascending bars, beside a LIBRA India wordmark. It is supplied as SVG and transparent PNG in horizontal, compact, mark, white and monochrome versions, with a favicon and a 1200 × 630 sharing image (LIBRA_India_logo_pack_v4.zip, 20 files).
- **Exclusions.** The logo uses no government emblem, graduation cap, sparkle or stock icon.
- **Palette.** Navy #142D40, teal #21665B, muted gold #B18B49, off-white #F6F7F8, white and secondary text #53616C, held in one set of CSS tokens.
- **Type.** Source Sans 3 for the interface, Source Serif 4 for editorial headings and Noto Sans Devanagari for Hindi, on an 8-point spacing scale.
- **Removed.** Gradients, glows, heavy shadows, pill shapes and decorative icons. Thin borders and a fixed grid are used instead.

### 3.2 Pages

- **Homepage.** A short institutional statement, search first, verified register statistics only, and direct routes to rankings, criteria, method and data. There is no full-screen hero.
- **Library profile** (for example #/library/in0597):
  - the header gives the institution name, type and funding, location, library page, institution website, assessment period and data coverage;
  - the score box shows the 0–100 scale with band thresholds at 45, 60 and 75, the peer-group place and tie handling, and states that no all-India rank is published;
  - nine tabs: Overview, Indicators, Service performance, Benchmarking, User feedback, Evidence, Improvement plan, Data sources and method, and Report;
  - the indicator tab uses horizontal bars with the peer mean marked, with the scale, denominator, definition and source shown;
  - items without evidence are shown as 'not found', never as zero, and non-applicable items are excluded from the denominator;
  - the profile has a printable report view and an evidence CSV export.
- **Rankings.**
  - sortable column headers with aria-sort, numbers aligned right, and filters by peer group, state and dimension;
  - dimension places are labelled as not official;
  - written definitions cover overall and dimension places, ties, eligibility and missing values, and an empty state is shown when no row matches.
- **Charts.**
  - a shared chart system: horizontal bars, strip plots and grouped bars with axis labels, units, legends and sources;
  - each chart can be exported as SVG, PNG (3×) or CSV;
  - no doughnuts, gauges or 3D charts are used.
- **Method page.** A table of contents with sections on:
  - status (proposed framework and pilot assessment, with no affiliation to UGC, NIRF, NAAC or the Ministry of Education);
  - conceptual framework, dimensions and standards;
  - scoring and normalisation, weighting and aggregation;
  - data collection and verification, inclusion and exclusion, peer groups;
  - validation, coverage, the user feedback layer and limitations;
  - revision history and item statistics.
- **New pages.**
  - Cite LIBRA India: APA, profile and BibTeX citations with copy buttons;
  - About: purpose, independence, corrections, data policy and credits.
- **Navigation and footer.**
  - Navigation: Libraries, Rankings, Map, Findings, Criteria, Method, Data, Cite.
  - The footer carries the platform name, purpose, method, citation, data policy, version and 'Designed and Developed by Snehasish Paul'. It also states that LIBRA India is an independent research initiative and not an official government ranking.

## 4. Citation

Paul, S. (2026). *LIBRA India: Indian Government Library Service Ranking* (Version 3.3) [Data set and web portal]. https://YOUR-USERNAME.github.io/libra-india

## 5. Tests and results

| Test | Coverage | Result |
|---|---|---|
| Independent data audit | 48 checks, including U1–U6 for the feedback layer | 48 passed, 0 failed |
| Baseline comparison (U6) | 409 library records and all framework sections, compared with deployed release 3.2.1 | No change apart from added feedback fields |
| Score recomputation (site tests, part c) | All scored libraries | 0 mismatches; places 0 wrong; reweighting, self-check (6.8) and live reading (65.3, IIT Ropar) as expected |
| Route tests (parts a and b) | 323 and 225 routes | 0 errors |
| Chart validation | 47 library pages, 7 dashboards, dimension place, sorting, feedback chart (21 bars), map (758 points), Hindi | 0 failures; 0 page errors |
| Layout overflow | 26 routes × 375, 768 and 1920 px × English and Hindi | No horizontal overflow (one Hindi case at 375 px was fixed) |
| Accessibility (axe, WCAG 2.0, 2.1 and 2.2 A and AA) | 25 routes | 0 violations after enlarging small link targets |
| Console | All smoke-test routes | 0 page or console errors |
| Downloads | SHA-256 for every file; CSV totals; JSON equal to the portal | All pass |
| External links | 17 addresses in the interface | All resolve; ISO and IFLA return 403 only to automated clients |
| Word documents | Method note and findings report, with the new feedback section | Valid; text verified |

## 6. Remaining limitations

1. No Google or other external ratings are included (Section 2.2).
2. Testimonials are curated by libraries. Only 13 libraries publish library-specific testimonials, and no library publishes survey results, so the layer describes how open each library is to feedback, not how satisfied its users are.
3. The weights have not yet been validated by an external expert panel. The platform is therefore described as a proposed framework and pilot assessment.
4. 409 of 758 registered institutions (54%) could be scored. Of the other 349, 166 had no library page that could be found from the homepage, 127 had a website that could not be reached on repeated checks, 29 had no website in the official list, and 27 had a page that was too short, was not about the library or was only the institution homepage.
5. The portal data file is about 2.1 MB, so first loading is slower on weak mobile connections.
6. The logo tagline stays in English when the interface is in Hindi; all other interface text is translated.
7. No contact e-mail is published. Corrections follow the procedure on the About page until an address is supplied.
