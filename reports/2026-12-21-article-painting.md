# Report: writer, painting estimate template (us), 2026-12-21

Article: `site/src/content/articles/us/painting-estimate-template.md` (keyword row 38, status now `drafted`).
Also added: `site/public/templates/us/painting-estimate-template.csv` (formulas), `site/public/examples/us/painting-estimate-template.json` (numbers match the article), `data/link-map.json` entry.

## Sources used
- Texas Comptroller Pub. 94-116 (re-read 2026-12-21 via scripts/fetch-doc).
- NJ Division of Taxation Tax Topic Bulletin S&U-2, rev. 9/17. The brief's open question is settled: the full page shows "Painting interior or exterior of house" under the list of examples of maintenance services; labor is taxed on maintenance, materials are not charged tax if separated, a lump sum is taxed in full.

## Checks
- Worked example recomputed by hand: walls 381, ceiling 180, 1,122 sq ft, 4 gal, 7.5 h, $620.95 cost, $827.93 price (quoted as $828), markup comparison $776.19 (20.0% margin). Tax table: $828.00 / $843.78 / $861.90 / $877.68. Exterior lines sum to $4,110; rooms sum to $2,078.
- CSV formulas: row references checked by hand; not opened in a spreadsheet program in this run.
- The painting PNG is not created; the pipeline renders it (scripts/make-images).
- unslop-ui not run (article is prose, no component changes).
- Fact-check agent not yet run.

## Left out / open questions for Sankar
- Lead-safe (pre-1978) rule: epa.gov is not on the allowlist, so the page only says to check the federal rules and states no specifics. Please consider adding epa.gov to `data/sources-allowlist.md`, then a follow-up can add the details.
- The Sankar marker for electrical items in a repaint is in the article; no experience invented.
- `links_in` in link-map.json lists pages that should link to this one; those pages were not edited in this run (one-article scope). They need a link added.
- Reddit/PAA were unreachable in the brief, so FAQ questions come from competitor FAQs, not user quotes.
- Texas: whether a given repaint is "repair/remodel" or "maintenance" is not resolved on the page; the article tells readers to check the definitions.
