# Fact-check: landscaping-estimate-template (us), 2026-12-17

Sources re-read today with `scripts/fetch-doc` (full text via --grep): TX Pub. 94-112, NY landscapers bulletin, Iowa landscaping page. All three are on the allowlist (state revenue departments, .gov).

| Claim | Source | Verdict | Note |
|---|---|---|---|
| TX: should collect tax on landscaping/lawn/plant care; state plus local on total charge | TX 94-112 | PASS | Matches text |
| TX: designers'/architects' services not taxable; separate them or total presumed taxable | TX 94-112 | FIXED | Source adds "if the taxable portion is greater than 5 percent"; added |
| TX: landscaping excludes decks, retaining walls, fences, pools, underground sprinklers | TX 94-112 | PASS | |
| TX: new residential structure for contractor, lump-sum vs separated | TX 94-112 | PASS | |
| "Mowing/maintenance taxable in all three states" | TX, NY, IA | FIXED | TX exempts self-employed with no employees and $5,000 or less over four quarters; exception added with citation |
| IA: services subject to tax; lump sum taxed in full; supplier tax does not reduce customer tax | IA page | PASS | "Paying Tax to A Landscaping Supplier" section |
| IA: structures (retaining walls, lawn lighting, irrigation, walkways) generally exempt if invoiced separately | IA page | PASS | |
| NY: capital improvement not charged; new lawn and perennials are examples | NY bulletin | PASS | |
| NY: mowing and replacing small sod sections taxable on materials and labor incl. markups | NY bulletin | PASS | |
| NY: tax paid on materials is an expense that can be passed through (capital improvement); Pub. 862 | NY bulletin | PASS | |
| Worked examples, mulch, sod, margin/markup, deposit, maintenance, hourly | arithmetic | PASS | Recomputed: $1,711 + $1,036 + $345 = $3,092; $2,444 + $1,480 + $493 = $4,417; tax $265.02; total $4,682.02; deposit $1,404.61; balance $3,277.41; 7 x $233.20 = $1,632.40 = $1,540 x 1.06; markups 25.0/42.9/66.7%; $28/0.70 = $40 |
| CSV formulas and row references; example JSON sums to $4,417 | files | PASS | Checked by hand, not opened in a spreadsheet |
| Practice items (5% waste, 30% margin/deposit, 30 days, 90-day warranty, 6% tax) | none | PASS | Labelled illustrative in the article |
| Product claims | product-facts.md | PASS | Only the free quote maker and waitlist CTA component; no app features claimed |
| Invented stats, quotes, testimonials | | PASS | None found |

## Other fixes
- The quote maker was linked twice; CLAUDE.md allows once. Removed the text link in the Excel section; the example link stays.

## Result
Zero unresolved FAILs; the article stays published. `reviewBy` 2027-06-17 kept (state guidance can change; within 6 months).
Pub. 94-112's revision date is not shown on the fetched page, so no date is cited.
