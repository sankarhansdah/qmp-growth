# Editor + linker: quote template australia (au, id 9) — 2026-12-01

## Edits
- Title (50 chars) and description (about 152 chars) are within limits. Headings, voice and en-AU spelling checked. No banned phrases.
- No cited facts or numbers changed.
- Reworded the quote-maker line so it links once, and added a link to /templates/.

## Links
- Out: /au/ (hub), /tools/quote-maker/, /templates/. `data/link-map.json` updated.
- In: none added. There are no other AU articles yet, and other markets must not be linked (no market mixing).
- hreflangGroup left empty: no equivalent page in another market.
- `node scripts/check-links.mjs`: all internal links OK.

## Ship
- Keyword id 9 set to `published`.
- `npm run build` FAILED for a reason outside this change: `@fontsource-variable/plus-jakarta-sans` cannot be resolved from `site/src/pages/og-card/index.astro` (dependency not installed in this environment). I did not install packages. Needs `npm install` in `site/`, then a re-run of the build.
- `scripts/make-images` needed approval and was skipped, so `/images/examples/au/quote-template-australia.png` does not exist yet. The article would show a broken image until it is generated.
- No UI components were changed, so unslop-ui was not run.

## For Sankar
- Fill the `<!-- SANKAR -->` marker on quoting variations on site.
- Run `scripts/make-images` and the build before merging.
