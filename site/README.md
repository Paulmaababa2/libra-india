# LIBRA India: Library Index for Benchmarking, Ranking and Assessment

Static site (HTML, CSS, vanilla JavaScript). Two data files drive every view: `data/libra.json` (framework, libraries, evidence, register, validation) and `data/india_map.json` (state outlines, Mercator projection parameters).

## Scope
Libraries of central and state government institutions in India: all 57 UGC Central and 523 UGC State universities, Institutes of National Importance (with IISc) and national and state library bodies. 747 institutions on the register; 423 libraries scored on 69 checks (release 4.3, 24 December 2026). Private and deemed universities are excluded.

## Run locally
`npx serve -l 4173 .` and open http://localhost:4173

## Routes
`#/` home · `#/explore` · `#/register` · `#/library/<id>` · `#/map` · `#/dashboard?group=<peer group>` · `#/guide` (criteria) · `#/item/<id>` · `#/check` (quality checklist) · `#/measure` (live measurement) · `#/ranking` (for agencies; Berlin Principles) · `#/checks` (method and validation).

## Rebuild the data (`pipeline/` in the source repository)
1. `crawl.py`, `crawl3.py`, `jcrawl.py`, `merge.py`: capture each library page.
2. `recrawl4.py`, `recrawl5.py`, `recrawl6.py`, `recrawl/validate.py`, `merge_recrawl.py`: second check of websites that did not answer (address variants, official addresses from public sources, library pages inside the main website, hand identity check); writes `recrawl/recheck_register.json`.
3. `verify/framework_v3.json`: the v3.2 framework (eleven core dimensions; D11 library staff and expertise).
4. `node score3.js`: scores with `assets/measure.js` (`LIBRAMeasure`).
5. `geo_final.py`, `mapgeo.py`: positions and map geometry.
6. `python3 build_libra.py && python3 fix_v31.py && python3 fix_v32.py && python3 insights.py && python3 fix_v32.py`: writes `data/libra.json`.
7. `python3 build_xlsx4.py` (workbook), `build_report_md.py` and `build_method_md.py` with `docx/md2docx.py` (Word reports), `build_downloads.py` (CSV, JSON, GeoJSON, checksums, ZIP).

## Tests (`verify/` in the source repository)
`PART=a|b|c python3 site_tests.py` (route sweep, score recomputation, interactions, live reading); `python3 site_eval.py` (axe-core WCAG 2.1 AA, performance, mobile overflow).

Previous Granthalaya Shreni and global GLPIR files are kept in `build/previous/`.

## Changes in release 3.2.1 (24 December 2026)
- Library explorer: rewritten introduction and a "How to read a result" guide (score, place, band, not scored) in English and Hindi.
- Number display rounds half up consistently (the Specialised institutes median now shows 32.6, not 32.5).
- Peer-group means and medians are stored with the same half-up rounding (Library bodies mean 41.9, not 41.8). No score, place or band changed.
- Independent audit added: `verify/audit/independent_audit.py` (42 data checks) and `verify/audit/chart_checks.py` (rendered charts).
