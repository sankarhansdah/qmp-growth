# Fact-check 2026-12-26: tax-invoice-requirements-australia (au)

Both cited pages were fetched live on 2026-12-26 (WebFetch). Both domains are on the au allowlist.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Tax invoice shows "tax invoice", business name, ABN, issue date, description with quantity and price, GST amount | business.gov.au how-to-invoice | PASS | Page lists all six. This resolves the writer's truncated-list concern. |
| Buyer identity or ABN required on sales over $1000 | same | PASS | Page wording: "over $1000". Resolves the writer's open question on "$1,000 or more". |
| Tax invoice due when taxable sale is more than $82.50 incl. GST | same | PASS | |
| 28 days to give one if the customer asks, any amount | same | PASS | |
| Non-registered businesses use "invoice" with no tax, must not say "tax invoice" | same | PASS | |
| No law sets out regular invoice contents; common practice items | same | PASS | Page's common-practice list is longer; the article's shorter list is not contradicted. |
| Receipt required if over $75 or on request, even if not GST-registered | same | PASS | |
| Wrong or incomplete invoice is not valid; replace when buyer asks | same | PASS | |
| Buyer needs a valid tax invoice to claim GST credits | same | PASS | |
| GST registration at GST turnover of $75,000 or more; different non-profit threshold | business.gov.au register-for-GST | PASS | Non-profit figure on page is $150,000; the article does not state it. |
| Worked example: 6 x 95 = 570; 570+412+80 = 1,062; GST 106.20; total 1,168.20 | n/a | PASS | Recomputed. Matches the CSV formulas, the example JSON and the image alt text. |
| Over $1000 and over $82.50 conclusions in the example | n/a | PASS | |
| CTA and product claims | data/product-facts.md | PASS | Generic: auto tax and totals, PDF, free 5 documents a month. No claim of a "Tax invoice" label or ABN field. Waitlist variant is used until the app is published. |
| Invented stats, quotes, testimonials | n/a | PASS | None found. |

## Result

0 FAIL, 0 FIXED. The article text is unchanged.

`reviewBy` stays 2027-06-26 (the 6-month maximum). The thresholds ($75,000, $82.50, $75, $1000) change rarely.

## Notes for Sankar

- The ATO page is still unread (403), so no ATO-only rules are in the article. This is stated in the article.
- The example image `/images/examples/au/tax-invoice-requirements-australia.png` is rendered by the pipeline. It was not in `site/public/images/examples/au/` when I checked, so confirm it renders before merge.
- Reciprocal links from the other AU pages and the /au/ hub are still missing (writer's report).
- The field-experience marker is left in place for Sankar.
- No site components changed, so unslop-ui was not needed.
