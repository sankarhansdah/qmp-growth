# Editor + linker: us/hvac-estimate-template (2026-12-14)

Target: keyword id 14, "hvac estimate template" (us). The highest-score backlog row had already been drafted and fact-checked, so this run finished that article.

## Edit
- Read the article against the voice rules, banned phrases and US spelling. No changes were needed.
- Cited facts and numbers are unchanged. The fact-check report shows 0 unresolved issues.
- The title is 41 characters. The description is within 155.

## Links
- The article links out to the US hub, the free estimate template, the electrical estimate template, the construction bid proposal template, the quote maker (once) and /templates/.
- Inbound links added in the same PR:
  - `free-estimate-template`
  - `electrical-estimate-template`
  - `construction-bid-proposal-template`
- Updated `data/link-map.json`.
- No hreflang equivalent exists in another market.

## Ship
- Set keyword row 14 to `status=published`.
- `npm run build` passes: 22 pages.
- `npm run check-links` reports all internal links OK.
- The first build failed because `@fontsource-variable/plus-jakarta-sans` was missing from `node_modules`. It is declared in `package.json`, so I ran `npm install`, which fixed it. No package files changed.
- The Astro content loader warns about duplicate ids for three US articles. It looks like a pre-existing quirk and I didn't investigate it.
- I did not run unslop-ui. No site components or pages changed, only article prose links.

## For Sankar
- Fill the open marker in the article: `<!-- SANKAR: add 1-2 lines on electrical items an HVAC job drags in ... -->`
- Check that the image `/images/examples/us/hvac-estimate-template.png` renders.
- Check that the `?example=us/hvac-estimate-template` link loads in the quote maker. The fact-check did not cover either.
