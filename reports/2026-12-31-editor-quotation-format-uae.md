# Editor/linker 2026-12-31: /ae/quotation-format-uae/

Result: **left as draft (`published: false`).** Fact-check did not clear Arts. 7, 27 and 59 (Executive Regulation PDF unreadable unattended), so nothing was published and no cited number was changed.

## Site bug fixed
`published: false` was being coerced to a date (1970) by the content schema, so the "held" draft was **built live** at /ae/quotation-format-uae/ (found by building). Fix: schema now accepts `false`, new `site/src/lib/articles.ts` (`getArticles()`) filters drafts, and all five page files use it. Verified: build is 35 pages, no `dist/ae/quotation-format-uae/`, the /ae/ hub still builds, `check-links` OK. Any future draft works the same way.

## Edit
Title 46 chars, description within 155. Voice, banned phrases and market wording (AED, VAT 5%, no GST/sales tax) checked; no changes needed. Single CTA block present (waitlist variant until PACKAGE_ID is set).

## Links
- Out: /ae/, /tools/quote-maker/, /templates/, /how-to-make-a-quotation/, /quotation-template/ (all exist; link-map already records them).
- In: **not added on purpose.** Links from the global quotation-template and how-to-make-a-quotation articles, the /ae/ hub and /templates/ would point to a 404 while this is a draft. When Sankar clears it, add one contextual link in each of those two global articles (their "Country versions" paragraphs) and update `links_in` in `data/link-map.json`.
- No hreflang equivalent exists in another market.

## For Sankar (to publish)
1. Re-read Arts. 7, 27, 59 from the MoF PDF (or paste them), then set `published: 2026-12-31` (or the real date).
2. Run `scripts/make-images` to create `/images/examples/ae/quotation-format-uae.png` (missing).
3. Fill the `<!-- SANKAR -->` field-experience marker.
4. Check for Executive Regulation amendments after Cabinet Decision No. 100 of 2024.
5. Add the inbound links above and set keyword 32 to `published`.
