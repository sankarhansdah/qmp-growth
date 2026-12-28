# Fact-check 2026-12-28: solar-installation-estimate-template (us)

Sources re-read today with `scripts/fetch-doc`. Verdict: **no unresolved FAILs**. Article stays `published: 2026-12-28`.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| 25D credit "will not be allowed for any expenditures made after December 31, 2025" | IRS OBBB FAQ | PASS | Quote matches. |
| Expenditure treated as made when original installation is completed; paying early does not help | IRS OBBB FAQ, Q7 | PASS | Matches 25D(e)(8)(A) wording. |
| No federal credit line for homeowner-owned system completed in 2026 | IRS OBBB FAQ | PASS | Scope limited to residential 25D; leased/PPA/commercial explicitly not covered. |
| NY: residential solar equipment exempt from 4% state and 3/8% MCTD tax; may be exempt from local tax | tax.ny.gov bulletin | PASS | Matches intro text. Labelled as a NY rule only. |
| FTC Cooling-Off Rule: door-to-door sales over $25, disclosure of 3-business-day cancel right | ftc.gov rule summary | PASS | Matches Rule Summary. Exceptions not claimed. |
| 20 x 400 W = 8.0 kW; equipment 10,200; labor 5,680; subtotal/total 17,130 | arithmetic | PASS | Recomputed. |
| Payments 3,426 + 8,565 + 5,139 = 17,130 | arithmetic | PASS | Recomputed. |
| $17,130 / 8,000 = $2.14/W; 6% on 10,200 = 612; 17,742 / 8,000 = $2.22/W | arithmetic | PASS | 2.14125 and 2.21775, rounded correctly. |
| CSV formulas (rows/columns) | template file | PASS | Cell references match the layout; totals reproduce 17,130 and $2.14/W. |
| "Thirty days is a common choice" (FAQ) | none | FIXED | Unsourced norm. Reworded to say the example uses 30 days. |
| "Utility sets its own interconnection requirements, licensing rules differ by state" | none | FIXED | Unsourced factual claim. Reworded as an instruction to check utility and state board. |
| "States set their own limits on deposits for home improvement work" | none | FIXED | Unsourced. Reworded to "check your state's rules". |
| Product claims | product-facts.md | PASS | Body mentions only the free quote maker tool; CTA via AppCta (waitlist variant). |
| Invented stats, quotes, testimonials | n/a | PASS | None found. Market price per watt deliberately omitted. |

## Other checks
- Allowlist: irs.gov, tax.ny.gov, ftc.gov are all on the US list.
- Market purity: no GST/VAT wording; US spelling.
- `reviewBy` 2027-06-28 is within 6 months. Set unchanged.
- Internal links resolve: free-estimate, electrical, construction estimate, bid proposal articles exist.

## Not done / open
- The example PNG `/images/examples/us/solar-installation-estimate-template.png` does not exist yet. `scripts/make-images` needed approval in this run and was skipped. It must be rendered before merge or the article shows a broken image.
- Three `<!-- SANKAR -->` markers remain for Sankar.
- `data/link-map.json` and inbound links still to add (from the writer report).
- Editor and unslop-ui passes have not run.
