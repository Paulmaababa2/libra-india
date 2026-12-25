# LIBRA India release 4.2: blue and white palette, feature guide and visibility

Note dated 24 December 2026. Portal: https://YOUR-USERNAME.github.io/libra-india

## 1. Colour

The interface now uses a single blue scale on white. It is based on the graded blue-warm vivid family of the U.S. Web Design System, whose grade differences predict WCAG contrast (U.S. General Services Administration, n.d.).

| Role | Colour | Used for |
|---|---|---|
| Primary | #1a4480 | headings, primary buttons, card header |
| Deep | #162e51 | top bar, footer, hero gradient start |
| Bright | #2672de | accents, active tab, search button, "India" in the wordmark |
| Strong | #0050d8 | small capital labels, focus ring |
| Link | #005ea2 | links |
| Light | #a1d3ff, #58b4ff | text and stripes on dark backgrounds; logo details |
| Tint | #f1f6fc, #e8f1fb | soft panels and icon tiles |
| Lines | #dfe7f1, #c8d5e6 | borders and dividers |

Some colours were kept because they carry meaning:

- the Okabe-Ito chart colours, which are colour-blind safe;
- the score band colours;
- the gold, silver and bronze place medals;
- error and warning tints;
- search highlights.

The logo keeps its shape. Its two amber elements and one rust element are now in two blues from the same scale. Every stylesheet, script and image link carries a version tag (?v=4.2), so returning visitors receive the new files instead of a cached copy.

## 2. Review findings and fixes

| Finding | Action |
|---|---|
| The social preview image still showed 758 institutions and 409 scored libraries, against 745 and 423 in the data. | Rebuilt with the current figures (745, 423, 69 checks) in the new palette. |
| The PNG favicon kept the old colours. | Regenerated from the updated SVG. |
| Three elements had dark text on the new blue (pilot label, desk icon, carousel dot), and one failed contrast at 3.36:1. | Changed to white text. 0 contrast violations remain on 14 routes. |
| The portal's distinctive features were spread across many pages. | Added a home-page guide, "Built to be checked". |
| Profiles could not be shared, and libraries had no way to show their result. | Added a share panel and an evidence card to every scored profile. |
| The portal did not name its author, although the release metadata does. | Added a footer credit and an author-first citation. |

## 3. Home-page guide: "Built to be checked"

Six tiles, each linked to the working feature. The counts are computed from the live data.

1. Open the evidence behind every mark (2,197 library web pages read).
2. One rule book for every library (69 checks with published weights).
3. Re-check a library now (live reading in the browser).
4. See innovation, with sources.
5. Reply and correct (119 logged corrections).
6. Share and reuse the results (CC BY 4.0).

## 4. Share panel and evidence card

Each scored profile has a "Share and evidence card" panel. It offers:

- copy link, the device's own share option where available, and LinkedIn, WhatsApp and X links;
- an evidence card as SVG, as PNG (960 × 504), or as embed code that links back to the profile.

The card repeats only published values: score, band, peer-group place, peer group and capture date. It states "Independent; not an official ranking". It is described as a card, not an award.

QS invites ranked institutions to use its ranking badges in their communications, on condition that they show only the rank received and link back to the rankings (QS Quacquarelli Symonds, 2026). The LIBRA card follows the same two conditions. Each card a library publishes links back to LIBRA, which is the route by which the project gains visibility.

## 5. Credit for the work

- **Footer:** "Developed and maintained by Snehasish Paul", taken from the author field of CITATION.cff.
- **Recommended citation on the Method page:** Paul, S. (2026). *LIBRA India: Service quality ranking of government libraries in India* (Release 4.0.1) [Web portal and data set]. https://YOUR-USERNAME.github.io/libra-india
- **Citable DOI, not yet issued:** Zenodo can archive a public GitHub repository and issue a new DOI for each release (GitHub, n.d.). It has to be done from the owner's accounts:
  1. Make the repository public and keep the licence file.
  2. Sign in to Zenodo with GitHub and authorise it.
  3. Switch the repository on at zenodo.org/account/settings/github/.
  4. Publish a GitHub release (for example v4.2).
  5. Add the DOI to CITATION.cff and to the citation on the Method page.

## 6. Unchanged and tested

- **Unchanged:** scores, ranks, checks and the register. data/libra.json is byte-identical (SHA-256 prefix 4cec85f36a7d, local and live).
- **Tests:**
  - 333 routes with no errors;
  - 0 XSS triggers and 0 console errors in the adversarial test;
  - 20 of 20 release validations; 47 of 47 independent audit checks;
  - axe WCAG 2.2 AA: 0 violations on 14 routes, including the new panel in English and Hindi;
  - no horizontal overflow at 360 px;
  - share copy, SVG and PNG downloads and embed copy tested in Chromium.

## References

GitHub. (n.d.). *Referencing and citing content*. GitHub Docs. Retrieved 24 December 2026, from https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content

QS Quacquarelli Symonds. (2026). *2027 QS World University Rankings badges*. QS Support. Retrieved 24 December 2026, from https://support.qs.com/hc/en-gb/articles/27529234006556-2027-QS-World-University-Rankings-Badges

U.S. General Services Administration. (n.d.). *Using color*. U.S. Web Design System. Retrieved 24 December 2026, from https://designsystem.digital.gov/design-tokens/color/overview/
