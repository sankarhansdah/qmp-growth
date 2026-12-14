# Editor/linker 2026-12-10: gb/cis-invoice-template

Target: keyword id 17 (cis invoice template). The highest-scoring backlog row was already drafted and fact-checked on an earlier branch, so this run finished it (edit, link, ship).

## Edit
- Read the whole article against the voice rules, banned phrases and UK spelling. No changes needed, and no cited numbers were touched.
- Title is 33 characters and the description is about 145, both within limits.

## Links
- Out: the /uk/ hub, /tools/quote-maker/ (once), /templates/ and /quotation-template/. All exist.
- In: added a link from `global/quotation-template` to `/uk/cis-invoice-template/` in its country-versions line, and fixed a missing comma in that sentence.
- No other related gb articles exist yet, and the US, AU and IN pages were not linked because markets must not mix.
- `data/link-map.json` updated for both pages.
- No hreflang group, since there is no other-market equivalent.

## Ship
- Keyword row 17 set to `published`.
- **`npm run build` and `scripts/check-links.mjs` were NOT run.** The build command needed approval and this run is unattended. Check the PR build.
- The example image `site/public/images/examples/gb/cis-invoice-template.png` and the og card don't exist yet (see the fact-check report). scripts/make-images should create them. Check for a broken image before merging.
- unslop-ui was not run, since only article copy and data changed.

## Open questions for Sankar
- Fill the `<!-- SANKAR -->` marker in "What a CIS invoice needs to show": 1-2 lines on how labour and materials are split on electrical jobs.
- Does the /uk/ hub list this article? It is not confirmed.
