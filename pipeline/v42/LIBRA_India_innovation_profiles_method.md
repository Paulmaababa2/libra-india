# LIBRA India release 4.1: Innovation and Emerging Practices profiles

Method note, 24 December 2026. Portal: https://YOUR-USERNAME.github.io/libra-india

## 1. What was added

Every scored library profile (423 libraries) now has an Innovation tab (Hindi: नवाचार), placed after the Holdings tab. The 322 register records without a scored library show a plain note that no innovation profile exists, because no library pages were read for them. The tab contains:

1. a maturity matrix of services by stage, in which every row and column button filters the evidence explorer;
2. recently introduced innovations (2024 or later, with an implementation verb near the year);
3. documented outcomes and service impact;
4. an implementation timeline;
5. an evidence explorer, filterable by service, stage, evidence type and free text, showing the excerpt, highlighted matched term, original source link, retrieval date and hand-check label;
6. a peer comparison against the library's own peer group;
7. evidence-based opportunities;
8. retrieval and verification dates, with links to the related LIBRA checks;
9. a live re-read of the library home page, whose results are shown as provisional and never stored.

## 2. What was left unchanged

Scores, ranks, indicators, checks, the register and the design are unchanged. The data file `libra.json` is byte-identical to the previous release (SHA-256 prefix 4cec85f36a7d, local and live). The innovation data sits in separate per-library files (`data/innov/inXXXX.json` and `_summary.json`), loaded only when the tab is opened.

The request refers to an "existing trend registry". No component of that name exists in the LIBRA code or data. The profiles were therefore connected to what does exist:

- the institution register and record ids;
- the evidence-based checks I1, I2, I4, I5, I6, A2 and R1;
- each library's list of pages read.

## 3. Sources

Only pages already captured by the LIBRA pipeline were used. These are 2,244 texts, covering library home pages, sub-pages and linked PDF documents such as annual reports and newsletters where the library had published them. No new crawl was run for this release. Ten pages in the pages-read list have no stored text and were skipped. Each excerpt keeps its source URL and retrieval timestamp.

## 4. Recognising equivalent services

A lexicon of 20 services in six areas maps the different wording that libraries use for the same service to one service id. For example, remote access covers RemoteXs, Knimbus, EZproxy, OpenAthens, Shibboleth, INFED remote login, MyLOFT and "off-campus access".

| Area | Services |
|---|---|
| Access | remote access; discovery service; One Nation One Subscription; mobile app or mobile catalogue |
| Self-service | RFID and self-service circulation; chat or virtual enquiry; extended or round-the-clock access |
| Research support | institutional repository; research data management; researcher profiles and identifiers; bibliometric and research analytics |
| Open scholarship | digitisation and digital heritage; open-access publishing support; electronic theses deposit |
| Spaces | makerspace or 3D printing; media studio; learning commons; virtual tour |
| Inclusion and new tools | assistive technology for print-disabled users; AI tools and AI literacy |

Three services (One Nation One Subscription, Shodhganga deposit and researcher identifiers) are national platforms, and they are flagged as such in the tab. MOOC mentions were removed from the lexicon because most of them were bare links to national portals.

The matching is rule based and fully inspectable. Every expression is published in `_summary.json`, and the same expressions run unchanged in the browser for the live re-read. The JavaScript and Python implementations gave identical results on 12 test pages.

## 5. Stages

A stage is assigned only when the wording that justifies it appears in the same sentence as the service term, and only in running prose.

| Stage | Rule |
|---|---|
| Planned | future or intent wording, for example "will be introduced", "proposed" or a tender notice |
| Experimental | "pilot", "trial basis", "beta version" |
| Operational | the service is described or linked as available (the default) |
| Integrated | wording that ties it to institutional systems, for example single sign-on, LDAP or institute login |
| Impact demonstrated | a numeric usage or outcome figure about the service; capacity, seating and visitor counters do not count |

A mention that is only a link or menu item counts as operational, but it is labelled "Link or menu item only". Text from research papers, citations, external platform descriptions and training notices is excluded. So is text on pages that are not about the library.

The current output covers 1,417 service and library pairs: 4 planned, 0 experimental, 1,377 operational, 28 integrated and 8 impact demonstrated. The timeline holds 76 dated events in 29 libraries, 6 of them recent.

## 6. Peer comparison and opportunities

Peers are the libraries in the same LIBRA peer group. A peer counts as offering a service only at operational stage or above. An opportunity is listed only when at least three peers, and at least 30% of the group, show the service and this library's captured pages do not. Each opportunity carries the note that a service not seen in captured pages is not evidence that it is absent.

## 7. Checking the extraction

Random samples of 40 pairs were judged by reading each excerpt with the matched term highlighted. "Weak" means the mention is real but is only a link or a passing reference.

| Round | Correct | Weak | Wrong |
|---|---|---|---|
| 1 | 25 | 6 | 9 |
| 3 | 29 | 4 | 7 |
| 4 | 32 | 4 | 4 |

The rules were tightened after each round. The four wrong items from round 4 were excluded and confirmed removed. The 46 hand-judged items carry their label in the explorer.

Even so, 8 of the 40 round-4 items were weak or wrong. The tab should therefore be read as automated discovery with linked evidence, not as verified institutional claims. The tab says this in both languages.

## 8. Testing

- Browser tests were run at 1280 px and 360 px, in English and Hindi, on IIT Delhi, SNDT Women's University, IIM Bangalore, IIT (ISM) Dhanbad, an unscored record and an invalid key. They covered the matrix filters, explorer filters and search focus, peer links, the arrow-key tab order and the live re-read.
- One mobile overflow, caused by hidden matrix labels, was fixed.
- axe found 0 WCAG 2.2 AA violations in either language. There were 0 console errors.
- Regression results: 333 routes with no errors; 0 XSS triggers in the adversarial test; 20 of 20 release validations passed; 47 of 47 independent audit checks passed.

## 9. Limitations

- Only captured pages were read. Newsletters, annual reports and repositories that LIBRA has not captured are not covered until the next full capture.
- Stage labels depend on explicit wording. Many operational services may in fact be integrated or have impact that the library has not published.
- The Hindi service names and stage labels were written for this release and would benefit from review by a Hindi-speaking librarian. Excerpts stay in the language of the source.
- The innovation evidence is not yet in the Downloads page. This keeps the checksummed download set of 48 files unchanged.
- The request text ended mid-sentence after section 1. Any further sections were not received and have not been implemented.
