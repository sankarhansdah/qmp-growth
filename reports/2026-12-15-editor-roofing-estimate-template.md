# Editor + linker: us/roofing-estimate-template (2026-12-15)

Target: "next" resolved to keyword id 58, "roofing estimate template" (us). It was the highest-score row and was already drafted and fact-checked (0 unresolved, 1 FIXED), so this run finished it.

## Edit
- Read against the voice rules, banned phrases and US spelling. No changes needed. Cited facts and numbers are untouched.
- The title is 51 characters and the description is under 155.

## Links
- Outbound links (hub, free estimate, construction estimate, bid proposal, electrical, HVAC, quote maker once, /templates/) were already in place.
- Inbound links already existed from `construction-estimate-template`, `free-estimate-template` and `construction-bid-proposal-template`. This run added links from `hvac-estimate-template` and `electrical-estimate-template`.
- Updated `data/link-map.json`. No hreflang equivalent exists.

## Ship
- Keyword row 58 set to `published`.
- `npm run build` passes (26 pages). `npm run check-links` reports all internal links OK.
- I did not run unslop-ui. No components or pages changed, only article prose links.

## For Sankar
- Fill the open marker: `<!-- SANKAR: add 1-2 lines on electrical items a roof job touches ... -->`
- The image `/images/examples/us/roofing-estimate-template.png` is missing from `site/public`. Check that the page does not show a broken image.
- Check that `?example=us/roofing-estimate-template` loads in the quote maker.
- Confirm that the waitlist CTA variant in `AppCta` is intended.
