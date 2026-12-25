# LIBRA India: Indian Government Library Service Ranking

*Library Index for Benchmarking, Ranking and Assessment*

**Method, standards, coverage and validation note. Version 4.0 (data revision 4.0.2, 24 December 2026), evidence captured 2026-12-23, further service pages and library documents read 2026-12-24; social media and feedback read 2026-12-24.**

Hindi title: पुस्तकालय मानदंड, श्रेणीकरण एवं मूल्यांकन सूचकांक

Portal: https://YOUR-USERNAME.github.io/libra-india

## 1. Purpose and name

LIBRA India is the Indian Government Library Service Ranking: a service-quality measurement, based on public evidence of library services, for the libraries of central and state government institutions in India. It ranks services, not institutions, collections or budgets. It shows what each library makes publicly visible about its services and the people who provide them. It is meant for the libraries themselves, their parent institutions, and the agencies that evaluate them (NAAC peer teams, NIRF, state assessment bodies and funders), who can consult it before an evaluation. The name comes from the Latin *libra*, the scales of judgement. Each letter stands for one function: Library Index for Benchmarking, Ranking and Assessment.

The score measures public evidence of services, not the quality of their delivery, use or impact. Holdings are reported but not scored, and no user ratings or satisfaction scores enter the score.

## 2. Coverage

The register contains 747 government institutions.

| Group | Listed | Scored | Mean score | Highest three |
|---|---|---|---|---|
| Technology institutes (IITs, NITs, IIITs, IISERs, IISc) | 87 | 67 | 44.2 | IIT Delhi 89.4; IIT Ropar 85.1; Maulana Azad NIT, Bhopal 81.3 |
| Management institutes (IIMs) | 22 | 19 | 47.0 | IIM Ahmedabad 82.9; IIM Kozhikode 82.8; IIM Bangalore 74.2 |
| Medical institutes (AIIMS and others) | 27 | 11 | 32.9 | Sree Chitra Tirunal Institute for Medical Sciences and Technology 47.9; AIIMS Raipur 38.6; AIIMS Rishikesh 38.5 |
| Specialised institutes | 31 | 14 | 35.8 | Indian Statistical Institute 68.1; SPA (Andhra Pradesh) 61.2; SPA (Madhya Pradesh) 53.3 |
| Central universities (UGC list) | 57 | 48 | 44.9 | University of Delhi 79.6; CU Tamil Nadu 78.8; Aligarh Muslim University 77.8 |
| State universities (UGC list) | 523 | 264 | 31.7 | Kashmir University 81.6; Dr. Babasaheb Ambedkar Technological University 71.6; J. C. Bose University of Science & Technology, YMCA 70.8 |
| **Total** | **747** | **423** | | |

**Completeness against UGC.** The UGC university lists (`ugc.gov.in/universitydetails`, unit types 1 to 4) were pulled again on 23 December 2026. They held 57 Central, 523 State, 561 Private and 166 Deemed universities. The register contains every Central and every State university. Private and deemed universities are excluded by design, except IISc, which is publicly funded.

**Institutions not scored (324).** These are listed on the portal with the reason and are never shown as zero.

| Reason | Institutions |
|---|---|
| No library page found from the homepage | 138 |
| Website not reachable on repeated checks (23 Dec 2026) | 109 |
| No website in the official list | 31 |
| Page found was not about the library | 19 |
| Only the institution homepage was reachable | 5 |
| Library site refuses access from outside India (checked 24 Dec 2026) | 4 |
| Library page too short to judge (under 1,500 characters) | 4 |
| Verification pending: added in the 4.0.1 audit, library not yet assessed | 4 |
| Verification pending: corrected website found, library not yet assessed | 3 |
| Verification pending: added in the coverage check (24 Dec 2026), library not yet assessed | 2 |
| Website not reachable (checked 24 Dec 2026) | 1 |
| Website refuses automated access (checked 24 Dec 2026) | 1 |
| Duplicate listing: former name of IIEST Shibpur (in0729), still listed by UGC | 1 |
| Listed by UGC, now the Faculty of Dental Sciences of KGMU (in0299) | 1 |
| Page found was a departmental library, not the central library | 1 |

For nine institutions that had no website on the UGC list, the official website was found and confirmed to be live, and each is recorded with a note.

**Re-check of unreachable websites.** All 171 institutions whose websites did not answer at the first capture (2026-12-23 20:12 to 21:40 UTC) were checked again (2026-12-23 23:18 to 23:58 UTC). The second check tried http and https, with and without www, the alternative domains .ac.in and .edu.in (and .ac.in for .nic.in addresses), the official website recorded in the institution's Wikipedia entry and current addresses checked by hand. Where the homepage answered, its menus and a wider set of paths were searched for a library page hosted within the main website, and menus built by JavaScript were rendered through a text proxy before reading. A new address was accepted only after the institution name and library content had been confirmed by hand; thirteen candidate pages were rejected because they belonged to another institution, a department or a sub-centre, or carried no library content. Outcome: library page found and scored 31; homepage reached but no library page 21; still not reachable 119. The website address was corrected for 26 institutions. Every institution is listed with both check times in the workbook sheet *Re-check* and in `recheck_register.csv`.

## 3. Criteria: the LIBRA standard v3.5

**Score = 0.75 x Core (11 dimensions, weights sum to 100) + 0.25 x Peer-group module.**

- The Core has 11 dimensions with 61 evidence checks; the dimension weights sum to 100.
- The Module is specific to the kind of library: Academic (8 checks).
- A dimension score is the share of its checks for which public evidence was found.
- All eleven dimensions apply to every scored library, since all are academic libraries.
- Bands: Exemplary 75 and above; Strong 60 to 74.9; Developing 45 to 59.9; Emerging below 45.

**Change from version 3.1.** Version 3.2 adds D11 *Library staff information*, because the people who run a library are part of its service. ISO 2789:2022 counts library staff among the human-resources statistics of a library, ISO 11620:2023 includes indicators of staff potential and development, the UGC Regulations 2018 set the qualifications for Librarian, Deputy Librarian and Assistant Librarian posts, and NAAC Key Indicator 4.2 (library as a learning resource) is where institutions report on their library. The former check G4 (named contacts) was removed from D10 because the new check S4 covers it, and the weights of the other dimensions were rescaled. Version 3.2 scores are therefore not comparable with version 3.1 scores.

**Release 3.4.** Three changes were made at the request of libraries and reviewers. (1) Scope: academic libraries only; the national library, state central (public) libraries and special library bodies were removed. (2) Evidence: each library is now read on its main page and on up to 12 of the library's own linked pages (staff, about, contact, services, research support, training, rules, reports and events). The links are chosen from the captured library page by one published rule, the same text patterns are applied to every page, and a check is met when its pattern is found on any of them; every new mark records the page on which it was found. No mark was entered or changed by hand, and no mark from release 3.3 was removed. (3) D11 was renamed *Library staff information*, because it records what is published about the staff, not their skill or experience. Criteria, text patterns and weights are unchanged. The sheet *Score changes 3.4* lists the old and new score of every library and the checks newly evidenced; the sheet *Pages read* lists every page read.

| Dimension | Weight | Main checks | Standard basis |
|---|---|---|---|
| D1 Access and discovery | 11 | OPAC, discovery, remote access, e-journal list, e-books, opening hours | ISO 11620:2023; NAAC Key Indicator 4.2 |
| D2 User services | 10 | Online account, inter-library loan, ask-a-librarian, FAQ | ISO 11620:2023; ISO 2789:2022 |
| D3 Information literacy | 11 | Orientation, user education, tutorials, subject guides, e-resource training, IL/digital literacy programme | ACRL Framework (2016); ISO 11620:2023; IFLA-UNESCO Manifesto 2022 |
| D4 Research support | 11 | Plagiarism checking, reference tools, publishing/UGC-CARE guidance, research data management, bibliometrics, Shodhganga, citation databases | UGC Regulations 2018 (academic integrity); ISO 16439:2014 |
| D5 Research visibility | 10 | Institutional repository, ETDs, faculty publications/IRINS, ORCID/Vidwan profiles, open-access policy | ISO 11620:2023; NAAC 4.2 |
| D6 Outreach and promotion | 8 | Library accounts on six social platforms, newsletter or alerts, new arrivals, conferences or seminars organised, professional association engagement | ISO 11620:2023; IFLA-UNESCO Manifesto 2022; ACRL Standards 2026 (Principle 9) |
| D7 Digital services and innovation | 8 | Online chat, guidance on new research technologies, digital collections, mobile app | ISO 11620:2023 |
| D8 Events and reading culture | 6 | Events, reading promotion | IFLA-UNESCO Manifesto 2022 |
| D9 Accessibility and inclusion | 7 | Accessibility statement or assistive technology, access for external users, Hindi or multilingual content | GIGW 3.0 (bilingual content; WCAG 2.1) |
| D10 Transparency and quality assurance | 10 | Mission, rules and policies, published statistics, feedback channel, annual report or library committee, Citizen's Charter | ISO 2789:2022; ISO 11620:2023; NAAC 4.2 |
| D11 Library staff information | 8 | Librarian named with designation, staff list or directory, professional qualifications, direct staff contact, staff training or development, staff strength or sanctioned posts | ISO 2789:2022; ISO 11620:2023; UGC Regulations 2018 (library staff qualifications); NAAC 4.2 |

Research support, research visibility and information literacy together carry 32 of the 100 core weight points, and library staff carry 8. The workbook sheet *Framework* lists every check, its Hindi label, its standard basis and the published text pattern used to detect it.

## 4. Procedure

1. **Register.** Institutions are drawn from the official lists: the UGC Central and State university lists (taken directly from ugc.gov.in), 161 Institutes of National Importance plus IISc (compiled from the public list that follows the Ministry of Education schedule). The 16 national and state library bodies listed in earlier releases were removed in release 3.4, because the remit of a national or public library open to all cannot be compared with that of an academic library.
2. **Capture.** The central library page is located from the official website, and its text is saved with the address and date. Websites that do not answer are checked a second time as described in section 2.
3. **Evidence.** Each check is matched against the captured text by a published pattern. The matching excerpt is kept for each mark.
4. **Score and place.** Libraries receive competition ranks within six peer groups only. There is no all-India league table.
5. **Improvement plan.** For each library, the missing checks are listed in order of the score gain they would bring.

The portal's live measurement applies the same rules to any page in the user's browser. Live readings depend on the page as it stands at the time of reading and on a public text proxy, so they can differ from the published capture. The live measurement reads a single page, so it can give a lower value than the published score, which also draws on the library's linked pages.

## 5. Validation

| Check | Result |
|---|---|
| Score recomputation from marks, all 423 libraries | 0 mismatches |
| Rank consistency within peer groups | 0 errors |
| KR-20, 61 core items (academic libraries) | 0.93 |
| Cronbach's alpha, 11 dimensions (academic libraries) | 0.891 |
| Hand audit against an earlier manual reading (n = 13) | item agreement 0.898; Spearman ρ 0.850 |
| Mean absolute score difference against the hand audit | 7.6 points. Version 3 is stricter, so the scales are not directly comparable. |
| D11 staff dimension against the rest of the score | Spearman ρ 0.666 (permutation p < 0.001, n 423) |
| NIRF 2025 (score vs institutional rank) | Overall ρ 0.241 (p 0.125, n 42); Engineering ρ 0.458 (p 0.003, n 42); Management ρ 0.228 (p 0.199, n 33); University ρ 0.030 (p 0.872, n 31) |
| Accessibility (axe-core, WCAG 2.1 AA, 18 routes) | 0 violations |
| Route sweep (535 routes, including every scored library record) | 0 script errors |

None of the NIRF correlations is significant at the 5% level, so library service evidence adds information that institutional rank does not already carry.

**Weak areas across India.** Some checks are rarely visible on library pages:

| Check | Share of scored libraries to which the check applies |
|---|---|
| Open-access or repository deposit policy (RV5) | 0.9% |
| Library virtual tour, makerspace, innovation lab or learning commons (I6) | 2.1% |
| Staff strength or posts stated (S6) | 3.3% |
| Citizen's Charter or published service standards (Q2) | 3.5% |
| Other social platform (Bluesky, TikTok and similar) (M6) | 4.0% |
| Professional association engagement (ILA, IASLIC, CALIBER and similar) (M10) | 4.5% |
| User interaction and engagement evidenced (online or offline) (E1) | 4.7% |
| Conferences, seminars or symposia organised or hosted by the library (M9) | 5.0% |

All checks, including the research checks (D4, D5), apply to all 423 academic libraries. Only 4 libraries publish an open-access or repository deposit policy (RV5). In contrast, a plagiarism-checking service (R4) is visible for 206 and an institutional repository (R1) for 206 of the 423 academic libraries.

## 6. Conformity with the Berlin Principles on Ranking (2006)

Against the 16 principles, LIBRA India rates itself as follows:

- **Met (8):** A1, A2, A3, A5, B6, B9, C10 and D15. Users can re-weight the eleven dimensions on the dashboard.
- **Partly met (7):** A4 (single source), B7 (expert validation pending), B8 (services rather than outcomes), C11 (verifiable but not audited), C12, C13 and D16 (a corrections log is published; a right-of-reply form for evidence and statements was added in release 3.4, but no response log has yet been published).
- **Not yet met (1):** C14. No advisory body exists yet, and one with international participation is recommended.

The full table is on the portal page *For agencies* and in the workbook.

## 7. Map

One page plots all 747 institutions on a map of India by state.

**Boundaries.** DataMeet Indian state boundaries (CC BY 4.0), simplified. They predate the 2019 to 2020 reorganisations: Ladakh is drawn within Jammu and Kashmir, and Dadra and Nagar Haveli and Daman and Diu appear separately. The boundaries are illustrative and not authoritative.

**Positions.**

| Method | Institutions |
|---|---|
| PIN code on the UGC record (GeoNames postal medians) | 528 |
| OpenStreetMap place search (Photon or Nominatim) | 150 |
| GeoNames place or town name | 41 |
| Town-level position (OpenStreetMap Nominatim), drawn as approximate | 18 |
| Wikipedia coordinates | 5 |
| State level only, drawn dashed | 5 |
| **Total** | **747** |

Every position was tested against the boundary of its listed state; after the corrections in section 9 and revision 4.0.1, the remaining positions outside the drawn state outline are boundary artefacts of the base map (Ladakh drawn within Jammu and Kashmir; Puducherry enclaves).

Places where several institutions share a PIN are spread slightly so that each dot remains visible.

## 8. Limitations

- Each library is read on its main page and on up to 12 of its own linked pages, chosen by one rule for all libraries. Services described only in PDFs, on intranets or on pages not linked from the library page may still be missed. A missing mark is not proof that a service is absent.
- A score records what a library publishes. It does not measure the skill, experience or innovation of its staff, or the quality of the service users receive. A library may submit evidence or a statement through the right-of-reply form on its profile.
- Text patterns can produce false matches. Every mark can be checked against its excerpt.
- 109 sites could not be reached even on the second check. Government sites that block automated reading are reported, not scored.
- Staff checks S5 (training) and S6 (staff strength) are each visible on 4.3% of pages, so they discriminate little at present; S1 to S4 carry most of the information in D11.
- The weights are reasoned from the standards but have not yet been validated by an independent expert panel.
- No organisational governance body is yet in place (Berlin Principle 14).

## 9. Data audit and corrections

An automated audit (`qa/qa.py`) checked every record before release. It tested library addresses against official domains, duplicate names and identifiers, marks without excerpts, map positions against state boundaries, and implausible holdings. The outcome was:

| Check | Result | Action |
|---|---|---|
| Library address on a different domain from the official website | 21 | All checked by hand; all legitimate (separate library domains, renamed successor sites, hosted pages, catalogue servers) |
| Duplicate identifiers | 0 | None |
| Marks without an excerpt | 0 | None |
| Institutions sharing a name | 15 institutions, 7 names | State added to the displayed name |
| Map position outside the listed state | 4 | Re-geocoded (3 by OpenStreetMap; 1 placed at state level) |
| Implausible holdings parsed from page text (books or items under 100 or over 5,000,000) | 11 | Hidden and logged; holdings are never scored |
| Official-list website address not answering, current address confirmed (version 3.2) | 26 | Current address recorded with its source; the library page could then be read |

All 56 corrections are listed in the workbook sheet *Corrections* and in `data_corrections.csv`. Corrections to names, map positions and holdings changed no score, because none of those fields enters the score.

## 10. Principal findings

1. **Web presence.** 423 of 747 institutions (56.6%) had a readable central library page; 109 websites could not be reached on repeated checks and 138 had no library page linked from the homepage.
2. **Central and state gap.** The mean score of 159 centrally funded academic libraries was 43.2, against 32.1 for 264 state university libraries: a difference of 11.1 points (bootstrap 95% CI 7.4 to 14.7; 5,000 resamples). The gap is widest in access and discovery (20.4 points) and narrowest in events and reading culture (4.7).
3. **Research and literacy.** Of 423 academic libraries, 102 showed no information literacy evidence, 130 no research support evidence and 110 no research visibility evidence; 33 showed none of the three.
4. **Least visible services.** open-access or repository deposit policy 0.7%; conferences, seminars or symposia organised or hosted by the library 3.1%; staff strength or posts stated 3.3%; citizen's Charter or published service standards 3.5%; other social platform (Bluesky, TikTok and similar) 4.0%; staff training or professional development 4.3%.
5. **Collections and services.** Among 136 libraries stating book holdings, the Spearman correlation between holdings and score was 0.18 (permutation p = 0.031): weak and significant at the 5% level.
6. **Quick improvement.** 128 of 423 libraries were at most three published services away from the next band.
7. **Policy-linked services (423 academic libraries).** Plagiarism-checking service 202; ONOS or N-LIST 214; institutional repository 204; Shodhganga 175; INFLIBNET or e-ShodhSindhu 117. A Citizen's Charter or service standards appeared on 15 of 423 pages.
8. **Outreach.** 287 of 423 pages linked a library social media account; 278 offered a newsletter, blog or alerts; 143 listed new arrivals.
9. **NIRF.** None of the four correlations with NIRF 2025 ranks was significant (section 5).
10. **Library staff.** 295 of 423 libraries (69.7%) showed at least one staff check: a staff list on 213, a direct staff contact on 191 and a librarian named with designation on 159. Professional qualifications (48), staff training (18) and staff strength (14) were rarely stated; 128 libraries showed no staff information at all.

Every value, its denominator and its method are in the workbook sheet *Findings* and in `findings.csv`; the computation is in `insights.py` (fixed random seed 2026).

## 11. Downloads

The portal page *Data* offers the full data in Excel (one workbook, 25 sheets), CSV (UTF-8, one file per table), Word (findings and data report; this note), JSON (the complete portal data) and GeoJSON (the 747 map positions), with a SHA-256 checksum for every file and a single ZIP of everything.

## 12. User feedback layer (release 3.3)

Published user feedback was reviewed for each of the 405 libraries scored in release 3.4 (the 18 libraries added in release 3.5 and all linked pages were reviewed in release 3.6; see section 16) on 2026-12-24. The layer records four kinds of signal: a feedback channel offered by the library (form, e-mail address or register), library-specific user testimonials, a suggestion or 'ask the librarian' service, and published results of a library user survey. Each candidate was opened and checked by hand; institution-wide, programme, placement and recruiter testimonials were rejected because they do not describe library services.

| Peer group | Scored | Feedback channel | Library testimonials | Suggestion service |
|---|---|---|---|---|
| Technology institutes | 65 | 25 | 4 | 3 |
| Management institutes | 17 | 13 | 4 | 1 |
| Medical institutes | 11 | 5 | 1 | 0 |
| Specialised institutes | 14 | 7 | 0 | 1 |
| Central universities | 45 | 24 | 2 | 3 |
| State universities | 253 | 112 | 2 | 4 |
| All | 405 | 186 | 13 | 12 |

Libraries with at least one accepted signal: 190 of 405. Published library survey results accepted: 0. External ratings (for example Google Maps ratings) recorded: 0.

The layer is reported as context and is not weighted. The scored criterion for user feedback remains U6 within dimension D10, so the weights, scores and places of criteria version 3.2 are unchanged. Three reasons apply. First, testimonials are selected by the library and are not an independent sample of users. Second, review platforms such as Google Maps usually rate a whole campus rather than its library, and their terms of service do not permit scraping or long-term storage of ratings. Third, no external rating could be verified for a library service point during the review. A script for collecting Google Places ratings one library at a time through the official Places API, with attribution and a 30-day refresh, is included in the code package; it has not been run because no API key is available.

## 13. Optional user survey of service quality

The portal offers an optional survey that a library can run among its own users. It follows the gap model of service quality (Parasuraman et al., 1988), which also underlies LibQUAL+ (Association of Research Libraries, n.d.): each respondent rates the minimum acceptable, the desired and the perceived level of a service on a scale of 1 to 9. The adequacy gap is the perceived minus the minimum mean, and the superiority gap is the perceived minus the desired mean (Shoeb & Ahmed, 2020). The full form has 36 original statements, three for each of the eleven LIBRA dimensions and three for the library as place; the short form uses the first statement of each section (12 statements). Three overall questions are rated on a single scale of 1 to 9.

Responses can be entered on screen, collected on the printable paper form, or gathered in any spreadsheet or online form and imported through the blank CSV template. The portal reports, for each section and statement, the number of respondents, the three means, both gaps and, when at least ten respondents have rated all three statements of a section, Cronbach's alpha. Ratings in which the minimum exceeds the desired level are excluded and counted. Libraries that have taken part in LibQUAL+ can enter their official dimension means (affect of service, information control, library as place and overall) on a separate tab to obtain the same gap chart; the LibQUAL+ statements themselves are licensed by the Association of Research Libraries and are not reproduced.

The survey is a pilot instrument. Its statements have not yet been validated, and the factor structure of comparable instruments has not always held in South Asian settings (Ahmed & Shoeb, 2022; Rehman et al., 2014). All responses are stored only in the browser of the person entering them. Survey results are reported beside the LIBRA score and do not change any score, weight or rank.

## 14. Parameter heads and NIRF-linked indicators

The National Institutional Ranking Framework groups its measures under five parameters: Teaching, Learning and Resources; Research and Professional Practice; Graduation Outcomes; Outreach and Inclusivity; and Perception (National Institutional Ranking Framework, n.d.). To make the LIBRA result easier to read for institutions familiar with that structure, the eleven LIBRA dimensions are also reported under five parameter heads. The heads are a regrouping only: no weight, check or text rule was changed, and every score, band and place is identical to the main ranking.

| Head | Dimensions (weight) | Weight | Nearest NIRF parameter |
|---|---|---|---|
| LRA Learning Resources and Access | D1 Access and discovery (11), D2 User services (10), D7 Digital services and innovation (8) | 29 | TLR: Teaching, Learning and Resources |
| RSV Research Support and Visibility | D4 Research support (11), D5 Research visibility (10) | 21 | RP: Research and Professional Practice |
| ILO Information Literacy and Learning Outcomes | D3 Information literacy (11), D8 Events and reading culture (6) | 17 | GO: Graduation Outcomes |
| OAI Outreach and Inclusivity | D6 Outreach and promotion (8), D9 Accessibility and inclusion (7) | 15 | OI: Outreach and Inclusivity |
| TPS Transparency, People and Standards | D10 Transparency and quality assurance (10), D11 Library staff information (8) | 18 | PR: Perception (replaced by published evidence; no opinion survey) |

A head score is the weighted mean of its dimension scores. Each library profile shows its five head scores beside the peer-group mean, its place in the peer group on each head, and every check not found on its pages, ordered by the marks the check would add to the final score.

Six further indicators were drawn from NIRF sub-parameters that have a library counterpart. Each is read with one text rule on the same pages used for scoring (the main library page and the linked library pages), for all 423 scored libraries (in release 3.5 also the library home, the portal and rendered pages). The rules were checked against random samples of matches; two candidate rules (SDG engagement and NIRF or NAAC data reporting) were dropped because most matches came from institution-wide menus or publication titles. The indicators are reported but are not weighted in the 2026 score, so that they can be reviewed by libraries through the right of reply before any use in scoring.

| Indicator | NIRF source | Libraries meeting it |
|---|---|---|
| N1 SWAYAM, NPTEL or MOOC support | TLR-OE: Online Education | 88 of 423 (20.8%) |
| N2 Indian Knowledge System, manuscripts or rare books | TLR-MIR: Indian Knowledge System and regional languages | 70 of 423 (16.5%) |
| N3 Library budget or expenditure published | TLR-FRU: Financial Resources and their Utilisation | 7 of 423 (1.7%) |
| N4 Usage statistics published (footfall, circulation, e-resource use) | GO / data transparency: verifiable outcome data | 17 of 423 (4.0%) |
| N5 Patent and IPR information service | RP-IPR: IPR and Patents | 14 of 423 (3.3%) |
| N6 Book bank or textbook support for students in need | OI-ESCS: Economically and Socially Challenged Students | 59 of 423 (13.9%) |

NIRF parameters that describe the institution rather than its library (student strength, faculty ratio and qualification, publications, examination results, student diversity) were not adopted. Perception was not adopted because opinion surveys tend to reward size and reputation; LIBRA relies on published evidence only, and its user survey remains separate and unranked. Expenditure per student was not adopted because libraries do not publish it in a common form; disclosure of a library budget is reported instead (N3). The full mapping is given in the NIRF mapping table of the workbook.

## 15. Release 3.5: library-by-library re-check, conferences and professional associations

**Why the re-check was made.** A review of the University of Delhi showed that the library had been read from a sub-page (the list of DULS libraries) rather than the library home (https://duls.du.ac.in/duls/), and that its e-library portal on a separate domain (https://duelibrary.in/#/home), which shows its content only in a browser, had not been read. The same three faults could affect any library, so every scored library was read again by one rule, one by one.

**Rules added for every library.** (1) When the scored page lies below the library home, up to two parent pages are read, provided that the parent is itself a library page (at least five mentions of the library, one near the top) and not the institution's home page. (2) A library portal on another domain (e-library, e-resources, remote access, digital library, discovery) is read when its address matches the institution (for example duelibrary.in for du.ac.in); publisher and national services are excluded. (3) Up to 12 further library pages are chosen from the library home or portal by the release 3.4 rule. (4) Pages that hold fewer than 1,500 characters or show signs of a script-built page are opened in a browser and read after rendering. Marks are only added from the text found; none is removed, entered or assumed by hand.

**Two outreach checks.** Outreach and promotion (D6) now has ten checks. *M9 Conferences, seminars or symposia organised or hosted by the library* is met when the text states that the library organised, hosted or conducted such an event, or names an event on libraries; mentions in staff profiles, publication lists, conference halls and events attended by staff are excluded. *M10 Professional association engagement* is met when the pages show institutional or staff engagement with the Indian Library Association (ILA), IASLIC, MANLIBNET, IATLIS, KELPRO, IFLA, INFLIBNET's CALIBER or PLANNER conventions, or an ILA award. Both follow indicators 9.1 and 9.2 of the ACRL Standards for Libraries in Higher Education (Association of College and Research Libraries, 2026). In addition, institutions recorded as hosts of the ILA annual conference (Indian Library Association, n.d., 2026) or of the CALIBER convention (INFLIBNET Centre, n.d.) between 2016 and 2027 receive M10 with the source document. Four scored libraries were credited in this way (Karnataka State Akkamahadevi Women University, 62nd ILA conference, 2017; Babasaheb Bhimrao Ambedkar University, 63rd, 2017; Sant Gadge Baba Amravati University, 65th, 2021; Sri Venkateswara University, CALIBER 2025). The University of Hyderabad (72nd ILA conference, January 2027), Gulbarga University (66th, 2021) and Saurashtra University (61st, 2016) are recorded as hosts but are not scored. The hosts of the 67th to 71st conferences could not be confirmed from an ILA or host document and were not used. M9 was met by 13 libraries and M10 by 19 of 423.

**Register re-check.** The 36 institutions whose status was 'no library page', 'page too short', 'page not about the library' or 'homepage only' were checked again for library links, library sub-domains and library paths, with a browser where needed. 18 libraries were found and scored by the same rules. 4 library sites refuse access from outside India and are listed but not scored (University of Hyderabad, Kannur University, Indian Institute of Technology, Hyderabad, Indian Institute of Science Education and Research, Mohali). 1 institution was found to be listed twice with the same library page. 13 pages were rejected because they were error pages or not about the library; one former library sub-domain now serves an unrelated private company.

**Result.** Libraries were read on 1847 pages in total. Of the 405 libraries scored in both releases, 82 rose and 286 fell. Most falls are small and follow from the two new D6 checks, which a library meets only when it publishes such evidence. The University of Delhi was read on 15 pages (library home, portal after rendering and 9 further library pages); its score moved from 45.2 (Developing, place 24) to 77.5 (Exemplary, place 2 of 48 Central universities).

| Peer group | Scored | Added in 3.5 | Library home read | Portal read | Rendered pages | M9 met | M10 met | Score rose |
|---|---|---|---|---|---|---|---|---|
| Technology institutes | 67 | 2 | 0 | 19 | 6 | 3 | 3 | 16 |
| Management institutes | 19 | 2 | 2 | 4 | 2 | 1 | 2 | 5 |
| Medical institutes | 11 | 0 | 0 | 2 | 1 | 0 | 0 | 2 |
| Specialised institutes | 14 | 0 | 0 | 3 | 1 | 0 | 0 | 2 |
| Central universities | 48 | 3 | 5 | 16 | 7 | 1 | 7 | 15 |
| State universities | 264 | 11 | 9 | 35 | 17 | 8 | 7 | 42 |
| All | 423 | 18 | 16 | 79 | 34 | 13 | 19 | 82 |

The library-by-library audit table (Library audit 3.5) lists, for every scored library, the pages read in each release, whether the library home, the portal or rendered pages were used, the checks newly found, M9 and M10, and score, band and place before and after. Every new mark is listed with its page and excerpt in the table New evidence 3.5.

## 16. Release 3.6: social media engagement, user feedback and NIRF context

**Social media accounts.** Every social media link found on the 1,847 pages read in release 3.5 was listed for each of the 423 libraries (284 libraries carry at least one link). Each account was classed as a library account (the handle, channel title or profile name refers to the library, its knowledge resource centre or its learning resource centre) or an institution account; one personal account of a librarian was excluded. The pages were read on 24 December 2026 under the same rule for every library. YouTube channel pages and their public feeds give the channel title, subscribers, videos and the dates of the 15 most recent uploads; 179 of 193 YouTube links could be read and 14 returned HTTP 404. Public X profile pages give the follower count but not post dates; 13 library X profiles were read and one returned 404. Facebook, Instagram and LinkedIn return a login page to automated readers, so those accounts are recorded as linked only and no figures are given for them. Library accounts were found for 31 libraries, on two or more platforms for 16, and a library YouTube channel with an upload in the last 12 months for 10. Institution accounts were linked from the library pages of 265 libraries.

**User feedback.** The feedback scan was repeated on every page read for all 423 libraries (1,852 pages), not only the main library page, and each new excerpt was checked by hand. Fifteen new excerpts were found; thirteen were accepted and two rejected (an empty reader-comments widget and a committee role list). The four survey-result matches were again institution IQAC feedback reports and were not accepted as library survey results.

| Peer group | Scored | Feedback channel | Library testimonials | Suggestion service |
|---|---|---|---|---|
| Technology institutes | 67 | 32 | 5 | 6 |
| Management institutes | 19 | 14 | 5 | 2 |
| Medical institutes | 11 | 5 | 1 | 0 |
| Specialised institutes | 14 | 8 | 1 | 2 |
| Central universities | 48 | 28 | 3 | 4 |
| State universities | 264 | 127 | 3 | 6 |
| All | 423 | 214 | 18 | 20 |

Libraries with at least one accepted signal: 219 of 423. Published library survey results accepted: 0. This table replaces the release 3.4 counts given in section 12.

**Engagement and Outreach Index.** The evidence above, together with the outreach record already measured in the LIBRA score, forms a separate Engagement and Outreach Index (EOI) from 0 to 100: E1 library account linked from its pages (20 points); E2 a library account with activity in the last 12 months, verified from YouTube upload dates (20); E3 library accounts on two or more platforms (10); E4 an institution account linked from the library pages (5); E5 an institution YouTube channel active in the last 12 months (5); outreach record, 15 x D6/100 + 5 x D8/100 (20); F1 a feedback channel (10); and F2 published testimonials or a book-suggestion service (10). The EOI is shown beside the LIBRA score and ranked within each peer group. It is not added to the LIBRA score, for two reasons. Only two of the five main platforms can be read without login, so a weight on social media would favour libraries that happen to use YouTube or X over those active on Facebook or Instagram. Follower and subscriber counts also reflect the size and fame of the parent institution more than the library's service.

| Peer group | Mean EOI | Highest EOI |
|---|---|---|
| Technology institutes | 25.9 | IIT Delhi 90.5; Maulana Azad NIT, Bhopal 79.5; IIT Bombay 65.0 |
| Management institutes | 33.1 | IIM Ahmedabad 79.5; IIM Bangalore 78.0; IIM Kozhikode 65.5 |
| Medical institutes | 17.3 | AIIMS Raipur 38.5; Jawaharlal Institute of Postgraduate Medical Education and Research 28.5; AIIMS New Delhi 27.0 |
| Specialised institutes | 21.1 | Indian Statistical Institute 33.5; SPA (Andhra Pradesh) 29.0; NIPER Ahmedabad 26.5 |
| Central universities | 24.8 | Central Sanskrit University 83.0; University of Delhi 74.0; Tezpur University 58.5 |
| State universities | 17.1 | Kashmir University 61.0; Cotton University 48.5; Mahatma Gandhi Unversity 48.5 |

**NIRF context.** The NIRF 2025 ranks of the parent institution (National Institutional Ranking Framework, 2025) are shown on each library profile and in the ranking tables. Libraries of NIRF-ranked institutions scored higher on average (48.9 against 32.9; n = 88 and 335; permutation p = 0.0005, 2,000 relabellings), and the LIBRA score correlates moderately with the best NIRF rank of the institution (Spearman rho = 0.281, p = 0.008; best rank across the matched NIRF lists).

| Peer group | NIRF-ranked | Mean score | Not ranked | Mean score | Permutation p | rho with best NIRF rank |
|---|---|---|---|---|---|---|
| Technology institutes | 35 | 51.4 | 32 | 35.7 | 0.0015 | 0.47 |
| Management institutes | 18 | 47.9 | 1 | 53.8 | n/a | 0.395 |
| Medical institutes | 1 | 31.1 | 10 | 32.6 | n/a | n/a |
| Specialised institutes | 1 | 48.3 | 13 | 34.1 | n/a | n/a |
| Central universities | 9 | 58.0 | 39 | 42.0 | 0.045 | -0.033 |
| State universities | 24 | 43.3 | 240 | 30.9 | 0.0005 | 0.1 |
| All libraries | 88 | 48.9 | 335 | 32.9 | 0.0005 | 0.281 |

The agreement supports the expectation that strong institutions tend to run stronger libraries, but NIRF is not weighted in the LIBRA score. NIRF ranks whole institutions, mainly on teaching, research output, graduation outcomes and perception, and does not rank libraries; adding it would count institutional reputation twice, would lower every library whose institution NIRF does not rank (240 of the 264 state university libraries), and would remove the independent check that the correlation now provides.

## 17. Score planner

Each library profile carries a score planner. When a check that was not found is ticked, the browser works out the dimension values, the Core and Module indices, the score, the band and the place within the peer group again, using the published formula (Score = 0.75 x Core + 0.25 x Module; Core = weighted mean of the eleven dimension percentages; rounding to one decimal place). Every other library is held at its published score, so a projected place is an estimate that assumes no other library changes. The planner lists each missing check with the points it would add (0.75 x dimension weight / checks in the dimension for core checks; 25 / 8 for module checks) and the share of peer libraries that already show it, gives the shortest route to the next band, shows a dimension profile against the peer-group median, and lists the checks shown by the three libraries just above. A plan can be shared as a link.

The planner was tested against the published data before release. It reproduced all 423 published scores, Core and Module indices, dimension values and places exactly, reproduced the projected score of all 413 published 'next band' plans, and gave the expected gain for every missing core check in a sample of 40 libraries. A projection is not a score: a mark is given only when the service is shown on the library's own public pages at the next reading, under the same rule for every library.

## 18. Release 3.7: comparison, guidance and research downloads

Release 3.7 changes no check, weight, mark, score, band or place. It adds three ways of using the published record.

The Compare page (portal address #/compare) places two to six libraries from any peer group side by side. It shows the score, the Core and Module indices, the band, the place within the library's own peer group, the number of checks met, the Engagement and Outreach Index and the NIRF 2025 rank of the institution, followed by the eleven dimension percentages, the five parameter heads and a check-by-check matrix that can be limited to the checks where the libraries differ. All of these values are copied from the published record. The only calculation is the gain a library would show if it published a check that another library in the comparison already shows; it uses the published formula with every other library held at its published score. When libraries from different peer groups are compared, the page states that places are not comparable across groups. A comparison can be shared by its address and downloaded as Excel, CSV or JSON.

The Better services page (#/improve) gives an editorial action for each of the 67 checks. The actions are sorted into four kinds of work: publishing a service that already exists, linking a national or subscribed resource (for example INFLIBNET, NDLI or Shodhganga), starting or extending a service, and outreach. For each check the page reports the share of the 423 libraries where it is found and names up to three libraries where it can be seen, all read from the published data. For a chosen library the open checks are ordered by score gain within each kind of work, and the components of the Engagement and Outreach Index are shown with the points available. The guidance adds no marks; a mark is given only when the service is visible on the library's own public pages at the next reading.

The Data page has a file builder. Libraries can be selected by peer group, state, band, NIRF status or name; the file can be laid out with one row per library or one row per library and check; and it can be written as Excel (.xlsx), CSV or JSON. The file is made in the browser from the same data file that drives the portal and carries a note of its source, release and filters. The download set adds one CSV file per peer group, a workbook with one sheet per peer group and a long-format file of all 28,341 library-check pairs with their excerpts.

Before release, files written by the builder and the comparison export were read back and compared with the published data: scores, places, bands, dimension values, Engagement and Outreach Index values and all 67 marks agreed for every library, with no mismatch.

## 19. Release 3.8: good practice and a pilot service desk

Release 3.8 changes no check, weight, mark, score, band or place. It adds a reading of the published record that shows what the leading libraries do, and a pilot for reader feedback.

The Parameters section of the home page is redrawn as a weight strip, in which each dimension occupies its share of the score, and twelve dimension cards (eleven core dimensions and the Academic module). Each card gives the national average and, for every check, the share of the 423 scored libraries where the check is found. These values are calculated in the browser from the published data; all 67 were compared with the data before release and agreed.

The Good practice page (portal address #/practice) groups checks into seven habits: open science and the institutional repository; research visibility of the faculty; open-source library software; social media, marketing and outreach; new technologies; user feedback and continuous improvement; and a professional culture among library staff. Leading libraries are defined as the top tenth of each of the six peer groups by LIBRA score (45 libraries); they are compared with the other 378. On average the leading libraries meet 73 per cent of the open-science checks against 36 per cent for the others, 59 against 20 per cent for faculty research visibility, 65 against 26 per cent for new technologies, 52 against 26 per cent for feedback and improvement, and 46 against 19 per cent for staff culture. The median Engagement and Outreach Index is 29.5 for the leading libraries and 17.5 for the others. Quotations are taken from the evidence excerpts recorded for each library; the practice steps are editorial guidance and add no marks.

Open-source software is not a scored check. It is counted from software names found in the captured evidence: Koha is named by 63 libraries, DSpace by 19, EPrints by 3, VuFind by 2 and Greenstone by 1; 80 libraries name at least one. These are lower bounds, because a library may use a system without naming it on the pages read.

The pilot service desk (#/desk) lets a reader report a problem with a library service. The library acknowledges it, may mark it in progress, and closes it with a note; the reader then confirms whether the problem was solved. In this static release the records are held only in the reader's browser and can be exported to Excel, CSV or JSON, or imported from JSON. The number of reports is deliberately not proposed as a measure, since it would penalise busy and open libraries and could be inflated by a few users. A responsiveness index is proposed instead: 40 × the share acknowledged within 3 days + 40 × the share closed within 30 days + 20 × the share of closures confirmed by the reader, shown only when a library has at least 10 reports in twelve months. The route to a scored indicator is set out in three steps: the browser pilot; desks run by libraries themselves that publish monthly acknowledgement and closure figures on their own sites, which LIBRA can read as public web evidence under the same rule as every other check; and consultation with libraries before the index enters the engagement layer. It would not enter the main LIBRA score before a full year of testing.

## 20. Release 3.9: further service pages, user interaction and innovation

A review of the University of Delhi profile showed that two services were published but had not been credited. The National Digital Library of India was linked on the library's open educational resources page, which had not been read because of the page limit, and the regulations page offered "Information Literacy and Competency Programmes" and "Assistance in the use of Electronic Resources", wording that the training check (IL3) did not recognise. Both causes were general, so both were corrected by rule for every library rather than for one.

Each scored library was read on up to six further pages of its own site whose link text names a service (open access, e-resources, events, training, rules, feedback and similar). 330 pages were added, and the existing checks were applied to them with unchanged patterns. Check IL3 was widened to recognise information literacy programmes on e-resources and training sessions on a named database, such as SCC Online, J-Gate, EBSCO or SciFinder.

Two checks were added. E1 (dimension D2, user interaction and engagement evidenced, online or offline) credits published evidence that users actually engaged with the library: footfall or visit figures, numbers of enquiries, chat or chatbot sessions answered, attendance at library sessions, user meets, and action taken on user feedback. Offering a channel such as a chat box or feedback form is already credited by U4, I1 and U6, so E1 counts use, not provision, and nothing is counted twice. Website hit counters and institution-wide action-taken reports are not counted. I6 (dimension D7) credits a library virtual tour, makerspace, innovation lab, media or recording studio, or learning commons. Databases and subscriptions are basic provision of every library and are not treated as innovation. Marks were only added, never removed. Weights are unchanged, and the Core now has 61 checks (69 with the academic module).

In total 203 checks were newly evidenced for 80 libraries; 19 libraries met E1, 8 met I6 and 12 gained IL3. Because two checks were added to the Core, a library that shows neither scores slightly lower: 55 libraries rose, 331 fell and 37 were unchanged. The University of Delhi moved from 77.5 (place 2 of 48) to 79.6 (place 1 of 48). Its remaining unseen checks, including self-service technology such as RFID, a library-linked question-paper archive, room booking, a citizen's charter, an open-access policy and evidence of user interaction, were searched for on its library sites and on the open web and were not found; the question-paper archive is published by the university examination branch rather than by the library. The profile page now describes such items as not yet seen on the pages read, not as missing services, and a library can send the page that states a service through the right-of-reply route.

The per-library changes and the text that supports each new mark are published as score_changes_v39.csv and new_marks_evidence_v39.csv. The tables in sections 3 and 4 of the findings report have been updated to release 3.9; other figures in this report refer to the release in which their section was written.

## 21. Release 4.0: library documents and a global reference benchmark

A review of the Indian Institute of Technology Delhi profile questioned why basic provision such as INFLIBNET services and a library committee was listed as not yet seen. The library's own documents showed that several of these were published but sat in PDF files rather than on web pages: the Library Handbook 2025 refers to theses being made available at Shodhganga@INFLIBNET Centre, the staff page lists the Advisory Committee for Library, and the 2024 best-practice document lists a Virtual Library Tour. The same review showed that no published statement could be found for an NDLI link, an open-access deposit policy, a citizen's charter or service standards, staff qualifications or staff strength.

From this release, PDF documents linked from the pages already read are read for every library under one rule. A document counts only when its address or link text names the library, it mentions the library at least twice, and it is not a vendor manual, title list, prospectus, form or institution-wide regulation. In documents only checks that such documents record are tested (governance, staffing, national services, programmes, opening hours and plagiarism service), with stricter context so that passing mentions are not counted. 44 documents were read for 36 libraries; 25 linked documents were scanned images without a text layer and were not read, since no OCR is used. Check Q1 now also recognises the wording 'Advisory Committee for the Library', and check I6 a 'Virtual Library Tour', on all pages read.

In total 33 checks were newly evidenced for 17 libraries; 17 scores rose and none fell. IIT Delhi moved from 83.3 to 89.4 and remains first of 67 technology institutes.

A global reference benchmark was added. Five research libraries outside India were read on their home page and up to 30 linked service pages on their own sites, with the same patterns as Indian libraries: MIT Libraries (31 pages); Cambridge University Libraries (31 pages); University of Toronto Libraries (24 pages); UCLA Library (14 pages); HKU Libraries (31 pages). They are not scored or ranked. A check met by at least four of the five is treated as a global must-have (34 checks); India-specific checks (INFLIBNET, ONOS and N-LIST, NDLI, Shodhganga, Hindi content, Indian professional bodies, Indian qualifications and question-paper archives) are not applicable. Even these libraries seldom publish a citizen's charter or service standards (0 of 5), an open-access deposit policy on the library site (1 of 5) or staff strength (1 of 5). Each profile now lists global must-haves not yet seen first and other provision second, and offers a live re-check of the library's own pages that does not change the published score until the next capture.

The per-library changes and the text that supports each new mark are published as score_changes_v40.csv and new_marks_evidence_v40.csv, and the benchmark as global_benchmark_v40.csv. The tables in sections 3 and 4 of the findings report have been updated to release 4.0.

## Revision 4.0.1: data audit corrections (24 December 2026)

Every register record was checked again before public release. The checks compared each record with the UGC university lists, the list of Institutes of National Importance, the institution's own website and the state boundary of its map position. Establishment years are now recorded for the 164 Institutes of National Importance, taken from the Founded column of the Wikipedia list (a secondary source, not checked against the founding Acts; the year may refer to a predecessor body). The UGC lists hold no establishment year, so universities show "Not available". UGC recognition status (2(f) or 2(f) and 12B) is recorded for 578 of the 580 universities whose UGC record matched one-to-one. Contact details are not held and were not inferred. Scores and places are unchanged; 63 corrections were added to the corrections log, which now holds 119 entries.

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

**Record verification.** Each record now carries a verification level: Verified (453) where the name and type match an official list and the website answered or a library page was read; Partially verified (271) where the record matches an official list but the website could not be confirmed; Verification pending (21) where a record was added or corrected in this audit and has not yet been read to the same depth as the others.

**Limits of this audit.** The Ministry of Education list of Institutes of National Importance could not be read automatically; the count of 173 was taken from Wikipedia. Of these, 8 are Central universities already on the UGC list, one (the arbitration centre) is outside the academic scope, and the other 164 are on the register. The three libraries with corrected addresses and the four added Institutes will be read at the next full capture under the same rules as every other library.

## Revision 4.0.2: register coverage check (24 December 2026)

The register was compared again, by normalised name and by website domain, with every source list. The UGC lists of Central and State universities were fetched again on 24 December 2026 and were identical to the copies of 23 December (57 and 523 universities; all on the register). The table of Institutes of National Importance (173 rows; last edited 14 November 2026) is fully covered: eight rows are UGC Central universities already listed, Rashtriya Raksha University and National Forensic Sciences University are on the register as Specialised institutes, and the India International Arbitration Centre was removed in revision 4.0.1.

| Issue found | Records | Action |
|---|---|---|
| Functioning AIIMS with an official website but absent from the source table (AIIMS Rewari, Haryana; AIIMS Awantipora, Jammu and Kashmir) | 2 | Added (in0762, in0763) as "Verification pending"; libraries not yet assessed and not scored |
| AIIMS Darbhanga, Bihar: no official website answered on 24 December 2026; last official status found (PIB, 19 December 2023) is that land had not been handed over | 1 | Not added; recorded on the portal as checked but not yet added |

**Groups not on the register.** Private universities (561 on the UGC list) are outside the scope of government institutions. Deemed-to-be universities (166 on the UGC list) are not included, apart from IISc, because the UGC list does not state which are government-funded and each would need a documented funding check. Affiliated colleges are not ranked, and public, national and special library bodies were removed in release 3.4. The portal page *Method* now lists each group with its reason and gives a route for reporting a missing institution.

The register now holds 747 institutions, 423 of them scored. Scores and ranks are unchanged.

## References

Association of College and Research Libraries. (2016). *Framework for information literacy for higher education*. American Library Association. https://www.ala.org/acrl/standards/ilframework

Association of College and Research Libraries. (2026). *Standards for libraries in higher education* (Rev. ed.). American Library Association. https://www.ala.org/acrl/standards/standardslibraries

DataMeet. (n.d.). *Maps: Indian state boundaries* [Data set]. https://github.com/datameet/maps

GeoNames. (n.d.). *Postal codes: India (IN)* [Data set]. https://download.geonames.org/export/zip/

Government of India. (n.d.). *Guidelines for Indian Government Websites and Apps (GIGW 3.0)*. https://guidelines.india.gov.in/

IFLA & UNESCO. (2022). *IFLA-UNESCO Public Library Manifesto 2022*. International Federation of Library Associations and Institutions. https://www.ifla.org/public-library-manifesto/

Indian Library Association. (2026). *72nd Annual ILA Conference: FLARE 2027, Future libraries: Advancing research and excellence, 7-9 January 2027, Indira Gandhi Memorial Library, University of Hyderabad* [Conference brochure]. https://ilaindia.co.in/pdf/brochure72Conference.pdf

Indian Library Association. (n.d.). *List of publications*. Retrieved December 24, 2026, from https://ilaindia.co.in/pdf/listofpublications.pdf

INFLIBNET Centre. (n.d.). *CALIBER convention*. Retrieved December 24, 2026, from https://www.inflibnet.ac.in/convention/caliber.php

International Organization for Standardization. (2014). *Information and documentation: Methods and procedures for assessing the impact of libraries* (ISO 16439:2014). https://www.iso.org/standard/56756.html

International Organization for Standardization. (2022). *Information and documentation: International library statistics* (ISO 2789:2022). https://www.iso.org/standard/78525.html

International Organization for Standardization. (2023). *Information and documentation: Library performance indicators* (4th ed., ISO 11620:2023). https://www.iso.org/standard/83126.html

International Ranking Expert Group. (2006). *Berlin principles on ranking of higher education institutions*. Institute for Higher Education Policy. https://www.ihep.org/publication/berlin-principles-on-ranking-of-higher-education-institutions/

National Institutional Ranking Framework. (2025). *India rankings 2025*. Ministry of Education, Government of India. https://www.nirfindia.org/Rankings/2025/Ranking.html

University Grants Commission. (2018). *UGC Regulations on minimum qualifications for appointment of teachers and other academic staff in universities and colleges and measures for the maintenance of standards in higher education, 2018*. Gazette of India.

University Grants Commission. (2018). *University Grants Commission (Promotion of Academic Integrity and Prevention of Plagiarism in Higher Educational Institutions) Regulations, 2018*. https://indiacode.ecourtsindia.com/rules/university-grants-commission-promotion-of-academic-integrity-and-60b9c422/

University Grants Commission. (n.d.). *University details: Central and State universities*. Retrieved 23 December 2026, from https://www.ugc.gov.in/universitydetails/university
