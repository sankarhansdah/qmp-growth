# Fact-check: painting estimate template (us), 2026-12-21

Article: `site/src/content/articles/us/painting-estimate-template.md`. Result: **0 unresolved FAILs**. 5 claims FIXED (4 unsourced generalisations reworded or removed, 1 omission added). `reviewBy` stays 2027-06-21 (max 6 months; both cited bulletins can change).

Sources re-read today with `scripts/fetch-doc` (WebFetch not used; both are allowlisted: comptroller.texas.gov, nj.gov state revenue).

| Claim | Source | Verdict | Note |
|---|---|---|---|
| TX residential repair/remodel, lump sum: contractor pays tax on supplies, does not charge customer | TX Comptroller 94-116 | PASS | Exact text |
| TX separated contract: collect tax on materials charge, charge at least what paid, labor not taxable | 94-116 | PASS | Exact text |
| TX: repair or remodeling includes reroofing and repainting; nonresidential total charge taxable | 94-116 | PASS | |
| TX: repainting that is maintenance has no tax on labor | 94-116 | FIXED | Source says this and the article omitted it; added with quote |
| NJ: painters are contractors; "Painting interior or exterior of house" listed under maintenance services | NJ S&U-2 rev. 9/17, pp.1, 3 | PASS | |
| NJ: bill should separately state materials and labor; tax on labor for maintenance; no tax on materials; lump sum taxed in full | S&U-2 p.3 | PASS | |
| "Local rates (city, county) are added on top in many states" | none | FIXED | Unsourced generalisation. Now limited to Texas, where 94-116 says "plus any local tax" |
| "State limits on deposits vary" | none | FIXED | Reworded to "check your state" with no claim |
| "A painting warranty is practice, not law" | none | FIXED | Reworded to "decide yourself; check your state" |
| Pre-1978: sanding/scraping old paint "may fall under" federal lead rules | none (epa.gov not allowlisted) | FIXED | Specific removed; page now only says check the federal rules |
| Worked example: 432-51=381, +180=561, x2=1,122; /350=3.21 so 4 gal; 7.48 h to 7.5; labor $367.50; cost $620.95; $827.93; markup trap $776.19, 20.0% margin, gap $51.74 | arithmetic | PASS | Recomputed by hand |
| Split $197/0.75=$262.67 to $263; $828-$263=$565; deposit $248.40; balance $579.60 | arithmetic | PASS | |
| Tax table (6% hypothetical): $828.00, $843.78, $861.90, $877.68 | arithmetic | PASS | |
| Rooms $2,078; exterior $4,110; markup table 25.0/33.3/42.9/66.7 | arithmetic | PASS | |
| CSV formulas (rows 9-50) | arithmetic | PASS | References traced by hand: wall area, ceiling, paint area, gallons, hours, cost, price, split, tax CHOOSE, balance. Not opened in a spreadsheet |
| Product: CTA says details, tax, totals, PDF, free 5 docs/month; waitlist variant | product-facts.md | PASS | AppCta component text; no unsupported features claimed (no area/gallon calculation claimed for the app) |
| Invented stats, quotes, testimonials | n/a | PASS | None. Prices, speeds, coverage, 1-year warranty, 30-day validity, 30% deposit all labelled illustrative |
| Estimate/quote/bid/invoice definitions | none | PASS | Presented as everyday usage with advice to state fixed or not; no legal claim |
| Single CTA, one quote-maker link, SANKAR marker, last-reviewed line, tax-advice line | CLAUDE.md | PASS | |

## Open items
- `site/public/images/examples/us/painting-estimate-template.png` does not exist yet; `scripts/make-images` renders it in the pipeline. The article references it.
- epa.gov is not on the allowlist, so the lead-safe details stay out until Sankar decides.
- `links_in` pages (free-estimate, construction-estimate, roofing, landscaping) do not yet link to this article.
- Texas: the page does not decide whether a given repaint is repair/remodel or maintenance; it tells the reader to check.
