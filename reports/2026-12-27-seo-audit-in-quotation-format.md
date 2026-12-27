# 2026-12-27 seo-audit: India quotation format page and hub copy

## What changed
- New article `/in/quotation-format/` targeting "quotation format" (India, Semrush 27.1K/mo, KD 19), with a formula CSV at `/templates/in/quotation-format.csv` and an example JSON for the quote maker link.
- Hub pages `/in/`, `/us/`, `/uk/`, `/au/`: market-specific title, meta description, H1 and intro, plus CollectionPage + ItemList schema. The old title "Quotes, estimates and invoicing guides: <market>" did not contain any keyword people search.
- `data/keywords.csv`: row 63 for the new page.

## Why
Search Console (28 days to Dec 26): 630 impressions, 3 clicks site-wide. India "quotation format" is the largest low-KD term in the niche; the SERP is template galleries (refrens, canva, taskip, smallpdf, billdu, saleshade.in, raseedapp). The page competes with a working formula download, a worked GST example and a field guide.

## Sources
- CBIC, What is GST?: https://cbic-gst.gov.in/about-gst.html (IGST on inter-State supply; Centre levies CGST and IGST, States levy SGST).
- No GST rate is stated; the example uses a labelled 18% placeholder.

## Open questions for Sankar
- The example image `/images/examples/in/quotation-format.png` is not generated (needs `scripts/make-images --only in/quotation-format` with Playwright); the article does not embed it yet.
- PR #27 adds solar and interior formats. Once it merges, link them from the "Formats for specific trades" section.
- og card for the new article is also produced by `make-images`.
