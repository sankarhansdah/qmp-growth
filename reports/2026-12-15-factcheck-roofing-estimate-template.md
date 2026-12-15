# Fact-check: us/roofing-estimate-template (2026-12-15)

Sources opened today: FTC, Texas Comptroller, NY Tax Dept. (WebFetch); both CSLB PDFs via `scripts/fetch-doc` (WebFetch could not read PDFs). All domains are allowlisted for the US.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Cooling-Off Rule: door-to-door sales over $25, disclosure of 3-business-day cancel right | FTC | PASS | Matches page. Article correctly declines to cover exceptions or the notice form. |
| TX separated contract: tax collected on materials, labor not taxable; lump-sum: no tax charged to customer | Texas Comptroller 94-116 | PASS | Matches. Dated 03/2007, and the article says so. The residential section does not name roofing, and the article already says the guidance is general. |
| TX lump-sum tax on $2,742.00 at 7% = $191.94 | arithmetic | PASS | 2,742 x 0.07 = 191.94. |
| NY: capital improvement work not taxable, unlike repair, maintenance and installation services | NY Tax Dept. | PASS | Verbatim. |
| NY: a re-roof's status is case by case | NY Tax Dept. | FIXED | The page says case-by-case review applies and points to Pub. 862. It also lists "replacing damaged roof shingles" as taxable repair, which the article left out. Added, since it bears on the repair example. |
| CA: license number in all contracts, subcontracts, calls for bid and all advertising | CSLB Advertising Guidelines | PASS | Verbatim. |
| CA: down payment $1,000 or 10%, whichever is less, unless blanket performance and payment bond | CSLB Nailing Down | PASS | Verbatim. |
| CA: written contract for projects of $500 or more in combined labor and material | CSLB Nailing Down | PASS | Verbatim. |
| 10% of $6,879.03 = $687.90 | arithmetic | PASS | |
| Pitch multipliers 1.0833 (5:12) and 1.1180 (6:12) | geometry | PASS | sqrt(169)/12 = 1.0833. sqrt(180) = 13.416, /12 = 1.1180. |
| 40x30 at 6:12: 1,341.6 sq ft, 13.42 squares, +10% = 14.76, order 15, 45 bundles | arithmetic | PASS | 1,200 x 1.118 = 1,341.6. 13.416 x 1.1 = 14.76. |
| 5:12 roof: 1,300 sq ft, 13.0 squares | arithmetic | PASS | |
| Re-roof materials: lines and $2,742.00 subtotal | arithmetic | PASS | 1,710 + 220 + 170 + 126 + 84 + 156 + 96 + 180 = 2,742. |
| Markup 15% = $411.30, base $3,153.30, tax 7% = $220.73 | arithmetic | PASS | 3,153.30 x 0.07 = 220.731. |
| Total $6,879.03; deposit $1,719.76; balance $5,159.27 | arithmetic | PASS | 3,153.30 + 2,880 + 450 + 175 + 220.73 = 6,879.03. 25% = 1,719.7575, rounded to 1,719.76. |
| Repair example: $107.00 materials, tax $7.49, total $354.49 | arithmetic | PASS | |
| Decking 6 x $95.00 = $570.00 | arithmetic | PASS | |
| Margin vs markup: $5,000 at 30% markup gives $6,500 and 23.1% margin; 30% margin gives $7,142.86, markup 42.9%; table 25.0 / 42.9 / 66.7% | arithmetic | PASS | |
| 1 square = 100 sq ft; 10% waste; 3 bundles per square; 30-day validity | not sourced | PASS | Flagged in the article as practice or rules of thumb, not as rules. |
| Product claims (CTA, quote maker, Made with QMP footer) | product-facts.md | PASS | No unsupported feature claims. Waitlist CTA variant should be confirmed in the component. |
| Invented stats, quotes or testimonials | n/a | PASS | None found. |
| CSV template formulas | recomputed | PASS | Cell references (D9-D18, D29-D42, D44) line up with the labels. Total = D29 + D30 + D36 + D37 + D39. |

## Result
0 unresolved FAILs, 1 FIXED. `reviewBy` stays 2027-06-15 (6 months out, the maximum). The earliest likely change is state tax guidance. `published` is unchanged.

## Notes for Sankar
- `/images/examples/us/roofing-estimate-template.png` does not exist yet. `construction-estimate-template.png` is also missing, so the image appears to be generated in a separate step. Check that the page does not show a broken image.
- Texas 94-116 is dated 2007. The article already tells readers to check current guidance.
- The SANKAR comment on electrical items is still open.
- unslop-ui was not re-run, because only one prose sentence changed.
- python3 was denied approval in this run, so the arithmetic was checked by hand.
