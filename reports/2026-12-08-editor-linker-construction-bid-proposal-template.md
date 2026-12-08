# Editor + linker: us/construction-bid-proposal-template (2026-12-08)

Target `next` resolved to the in-progress row 12 (score 36, status `drafted`), which already had a brief, an article and a passing fact-check on this branch.

## Edit
- Read the article against the voice rules and banned list. No banned phrases, no market mixing, US spelling. No numbers or cited facts changed.
- Title is 50 characters. Description is about 140 characters.
- No prose edits were needed beyond what the writer and fact-check left.

## Links
- Out: US hub, free estimate template, electrical estimate template, quote maker (once), templates library.
- In (new): `us/free-estimate-template` and `us/electrical-estimate-template` now link to the article.
- `data/link-map.json` updated both ways.
- `node scripts/check-links.mjs`: all internal links OK.
- No `hreflangGroup`: there is no equivalent page in another market.

## Ship
- Keyword row 12 set to `published`. The article's `published` date is set and the fact-check did not block it.

## Problems (need a human or an approved run)
1. **Build did not pass.** `npm run build` in `site/` fails on `Rollup failed to resolve import "@fontsource-variable/plus-jakarta-sans"` from `src/pages/og-card/index.astro`. The dependency is missing from `node_modules` in this environment. My changes are only markdown, JSON and CSV. Run `npm install` in `site/` and rebuild before merging.
2. **Missing image.** `/images/examples/us/construction-bid-proposal-template.png` still does not exist. `scripts/make-images` needs approval and cannot run unattended. Run it before merge or the page ships with a broken image.
3. unslop-ui not run: no site components or pages changed.

## For Sankar
- Fill the `<!-- SANKAR -->` marker in the scope section: what gets left out of electrical bids (trenching, permits, utility work).
- The bid/estimate/quote/proposal table is labelled practice, not law.
- Other states' license rules, deposit caps and the binding effect of a bid are deliberately left out as unverified.
