LIBRA India: Service Quality Ranking of Government Libraries in India
A service-quality measurement based on public evidence of library services.
Release 4.0.2 (criteria version 4.0). Evidence captured 2026-12-23. Portal: https://YOUR-USERNAME.github.io/libra-india
Independent research prototype (pilot assessment); not an official government ranking.

Files
  LIBRA_India_2026.xlsx  [Excel]  All tables in one workbook (29 sheets), with filters, frozen headers and a self-check sheet with live formulas
  LIBRA_India_Findings_and_Data_Report.docx  [Word]  Principal findings with the tables needed to check them, peer-group leaders, state summary, corrections and limitations
  LIBRA_India_method_and_coverage.docx  [Word]  Purpose, coverage, criteria, procedure, validation, Berlin Principles, map, limitations, audit and findings
  data_dictionary.csv  [CSV]  Meaning of every column in the main tables
  libraries_scores.csv  [CSV]  423 scored libraries: place in peer group, score, band, 11 dimension scores (D11 library staff included), page address, capture time, map position, stated holdings
  evidence_marks.csv  [CSV]  Every check for every library (1 found, 0 not found, N/A not applicable) with the matching excerpt
  user_feedback.csv  [CSV]  Context layer, not weighted: feedback channel (U6), library testimonials, suggestion service, survey results and external-rating status for the 423 scored libraries
  register.csv  [CSV]  All listed government institutions with status, score where scored, website, library page and map position
  framework_criteria.csv  [CSV]  Every check with Hindi label, weight, standard basis and the text pattern used
  findings.csv  [CSV]  Each finding as measure, value, denominator, method and how to reproduce it
  peer_groups.csv  [CSV]  Listed, scored, mean, median and highest score by peer group
  states.csv  [CSV]  States with ten or more scored libraries
  item_statistics.csv  [CSV]  Prevalence and corrected item-total correlation for the 61 core checks, by peer group
  validation.csv  [CSV]  Coverage, reliability, hand audit and NIRF criterion checks
  berlin_principles.csv  [CSV]  The 16 principles with status and how each is met
  data_corrections.csv  [CSV]  121 corrections (versions 3.1 to 4.0.1) with before, after and reason
  recheck_register.csv  [CSV]  171 institutions whose websites did not answer at first capture, with both check times, result, website used and its source
  score_changes_v34.csv  [CSV]  Every library whose score changed when linked library pages were read, with old and new score, place and the checks added
  score_changes_v35.csv  [CSV]  Every library with its 3.4 and 3.5 score, place and band and the checks newly evidenced in the 3.5 re-read (blank 3.4 values: library added in 3.5)
  library_audit_v35.csv  [CSV]  For every scored library: pages read in 3.4 and 3.5, library home, portal and rendered pages, audit notes, M9 and M10, and score, band and place before and after
  new_marks_evidence_v35.csv  [CSV]  Every mark newly found in release 3.5 with the page address and the matching excerpt
  association_hosts.csv  [CSV]  Institutions recorded as hosts of the ILA annual conference or the INFLIBNET CALIBER convention, 2016 to 2027, with the source document
  pages_read.csv  [CSV]  Every library page read for each scored library (main page and up to 12 linked library pages)
  parameter_heads_and_improvement_plan.csv  [CSV]  Five NIRF-style parameter heads for every library (regrouped dimensions, weights unchanged) and every unmet check with the marks it would add
  nirf_linked_indicators.csv  [CSV]  Six indicators taken from NIRF sub-parameters, read on the same pages for every library, with the matching excerpt; reported, not weighted
  nirf_mapping.csv  [CSV]  How NIRF parameters were mapped, which were adopted, which were not and why
  social_engagement.csv  [CSV]  Every social media link on the pages read, classed as library or institution account, with YouTube and X figures where readable without login (24 Dec 2026)
  engagement_index.csv  [CSV]  EOI (0 to 100) for every library with its eight components, peer-group place, LIBRA score and NIRF 2025 ranks; shown beside the score, not weighted
  nirf_context.csv  [CSV]  Mean LIBRA score of libraries in NIRF-ranked and unranked institutions by peer group, with permutation p and Spearman rho; context only
  self_check_template.csv  [CSV]  Academic library checklist; enter 1 where the service is shown (formulas work when opened in a spreadsheet)
  libra_full_data.json  [JSON]  Everything the portal shows, in one machine-readable file
  libra_register_points.geojson  [GeoJSON]  747 institutions as points (WGS 84) with status, score and position source
  LIBRA_India_method_and_coverage.md  [Markdown]  The method and coverage note as plain Markdown
  compute_findings.py  [Python]  Recomputes every finding from the JSON file with a fixed random seed (2026); run: python3 compute_findings.py
  libraries_technology.csv  [CSV]  67 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_management.csv  [CSV]  19 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_medical.csv  [CSV]  11 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_specialised.csv  [CSV]  14 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_central_universities.csv  [CSV]  48 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_state_universities.csv  [CSV]  264 libraries of this peer group in order of place, with score, dimensions, parameter heads, NIRF-linked indicators, EOI, NIRF 2025 context and all 67 checks
  libraries_by_peer_group.xlsx  [Excel]  One sheet per peer group with the same columns as the peer-group CSV files, filters and frozen headers
  checks_long.csv  [CSV]  One row per library and check (423 x 69 rows) with the matching excerpt; for pivot tables, R or Python
  score_changes_v39.csv  [CSV]  Score, place and band of every library in releases 3.8 and 3.9, with the checks newly evidenced
  new_marks_evidence_v39.csv  [CSV]  Each check newly credited in release 3.9 with the page and the text that supports it
  score_changes_v40.csv  [CSV]  Score, place and band of every library in releases 3.9 and 4.0, with the checks newly evidenced
  new_marks_evidence_v40.csv  [CSV]  Each check newly credited in release 4.0 with the page or library document and the text that supports it
  global_benchmark_v40.csv  [CSV]  Checks seen at five reference research libraries outside India (MIT, Cambridge, Toronto, UCLA, HKU), the global must-haves (met by at least 4 of 5) and the share of Indian libraries meeting each check

Notes
  CSV files are UTF-8 with a byte-order mark so that Excel shows Hindi text correctly.
  Scores are comparable only within a peer group. Unscored institutions are never zero.
  Holdings are reported as stated on library pages and are never scored.
  Academic libraries only. Each library is read on its main page, the library home above it, its own e-library portal (even on another domain) and up to 12 of its own linked pages, by one rule for all libraries; pages that need a browser are rendered first. Marks found on any page other than the main page carry its address.
  Release 3.5 adds two outreach checks (M9 conferences or seminars organised by the library; M10 professional association engagement such as ILA, IASLIC and CALIBER), 18 libraries found by a register re-check, and a library-by-library audit table.
  Release 3.6: social media accounts, user feedback on every page read and NIRF 2025 context form a separate Engagement and Outreach Index. It is shown beside the LIBRA score and is not added to it; NIRF ranks are not weighted.
  Release 3.7: the portal adds a Compare page (#/compare), a Better services page (#/improve) and a file builder on the Data page; libraries_<group>.csv, libraries_by_peer_group.xlsx and checks_long.csv are research-ready extracts. No score changed.
  Release 3.8: a Good practice page (#/practice) compares the top tenth of each peer group with the rest on seven habits, and a pilot service desk (#/desk) records reader problems in the browser. Neither changes any score.
  Release 3.9: each library is read on up to six further linked service pages of its own site; the training check IL3 is widened; two checks are added, E1 (user interaction and engagement evidenced, online or offline) and I6 (library virtual tour, makerspace, innovation lab or learning commons). Marks are only added from published text; see score_changes_v39.csv and new_marks_evidence_v39.csv.
  Release 4.0: library documents (handbooks, annual reports, rules, policies, staff and committee lists) linked from the pages read are read for every library under one rule; Q1 and I6 recognise two further wordings; a global reference benchmark of five research libraries outside India marks the checks met by at least four of them as global must-haves (not scored or ranked); each profile offers a live re-check that does not change the published score. Marks are only added; weights are unchanged.
  Release 4.0.1 (24 Dec 2026): data audit before public release. Four omitted Institutes of National Importance added (verification pending), one non-academic body removed, malformed or wrong website addresses corrected, duplicate and merged UGC listings flagged, map positions outside their state re-geocoded, and a verification level, establishment year (Institutes only, Wikipedia list) and UGC status added to each record. Scores and places are unchanged. See data_corrections.csv.
  Score planner: each library profile on the portal (#/library/<id>?tab=planner) recalculates score, band and place when a missing check is ticked, with the published formula; it reproduces all 423 published scores exactly. A projection is not a score.
  A score records what a library publishes on its website. It does not measure the skill or experience of staff.
  Right of reply: a library may submit public pages that show services the reading missed (portal, #/reply). Accepted evidence is applied at the next capture under the same rule and logged.
  Map boundaries: DataMeet (CC BY 4.0). Postal positions: GeoNames (CC BY 4.0). Place search: OpenStreetMap contributors (ODbL).

Verifying the files
  Each file has a SHA-256 checksum in SHA256SUMS.txt.
  Linux or macOS:  sha256sum -c SHA256SUMS.txt     (macOS: shasum -a 256 -c SHA256SUMS.txt)
  Windows PowerShell:  Get-FileHash .\register.csv -Algorithm SHA256

