# Editor-linker 2026-12-03: quotation-template (global, keyword 51)

Target "next" resolved to the only drafted, fact-checked, unpublished article: keyword 51. No new backlog row was started.

## Edited
- Cut the opening definition paragraph (repeated by "What is a quotation template?") and a redundant sentence after the download list. No numbers or cited facts changed.
- Title 54 chars, description under 155. No banned phrases found. Global spelling kept neutral.

## Links
- Out: how-to guide, quote maker (once), templates hub, AU, IN and US articles.
- In (new): how-to-make-a-quotation, au/quote-template-australia, in/quotation-format-for-electrical-work, us/electrical-estimate-template.
- `data/link-map.json` updated. `node scripts/check-links.mjs`: all internal links OK.
- hreflangGroup: none, no equivalent in another market.

## Ship
- Keyword 51 set to `published`. Fact-check had zero unresolved fails.
- `npm run build` FAILED in this environment: `@fontsource-variable/plus-jakarta-sans` is not installed (imported by `site/src/pages/og-card/index.astro`). Not caused by this change; I did not install packages. Please run `npm install` in `site/` and rebuild before merging.
- unslop-ui not run: only Markdown content changed.

## Open for Sankar
- `<!-- SANKAR: ... -->` marker in the line items section of quotation-template.
- No real .xlsx/.docx files; only CSV and HTML ship.
- Example image `/images/examples/global/quotation-template.png` is rendered by the pipeline; confirm it exists.
