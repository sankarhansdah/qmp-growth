# Editor + linker: us/landscaping-estimate-template (2026-12-17)

Target: "next" resolved to keyword id 39, "landscaping estimate template" (us, score 36, volume 590). It was drafted and fact-checked today (0 unresolved, 2 FIXED). Row 6 (India, also score 36) still shows `drafted` although its page has `published: 2026-11-30`. I did not touch it; Sankar may want to check that status.

## Edit
- Read against the voice rules, banned phrases and US spelling. No changes needed. Cited facts and numbers are untouched.
- Title is 53 characters. Description is about 150 characters.

## Links
- Outbound links were already in place: US hub, free estimate, construction estimate, bid proposal, roofing, electrical, HVAC, quote maker (once) and /templates/.
- Inbound links already existed from `free-estimate-template`, `construction-estimate-template` and `construction-bid-proposal-template`. This run added links from `roofing-estimate-template` and `hvac-estimate-template`.
- Updated `data/link-map.json`. No hreflang equivalent exists.

## Ship
- Keyword row 39 set to `published`.
- `npm run build` passes (27 pages). `npm run check-links` reports all internal links OK.
- I did not run unslop-ui. No components or pages changed, only article prose links.

## For Sankar
- Fill the open marker: `<!-- SANKAR: add 1-2 lines on electrical items a landscape job touches ... -->`
- The image `/images/examples/us/landscaping-estimate-template.png` is missing from `site/public/images/examples/us/`, so the page shows a broken image until it is added.
- Check that `?example=us/landscaping-estimate-template` loads in the quote maker.
- Check the keyword row 6 status noted above.
