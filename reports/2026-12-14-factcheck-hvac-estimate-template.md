# Fact-check: us/hvac-estimate-template (2026-12-14)

Result: 0 FAIL, 0 unresolved. No article edits needed. `published` unchanged. `reviewBy: 2027-06-14` kept (6-month max; Texas Pub. 94-116 is dated 03/2007, flagged in the article).

| Claim | Source | Verdict | Note |
|---|---|---|---|
| CA licensed contractors must include license number in all construction contracts, subcontracts, calls for bid and all advertising | cslb.ca.gov Advertising Guidelines (read via scripts/fetch-doc) | PASS | Exact text found. Article labels it a California rule. |
| FTC Cooling-Off Rule: door-to-door sales over $25, 3 business days to cancel | ftc.gov rule page | PASS | Page says "more than $25" for door-to-door. |
| In-home sales threshold $25 or more | ftc.gov 2015 press release | PASS | "retains coverage for sales made at a buyer's residence that have a purchase price of $25 or more". |
| Texas separated contract: collect tax on materials, labor not taxable; lump-sum: pay tax on supplies, don't charge customer | comptroller.texas.gov Pub. 94-116 | PASS | Residential repair/remodel labor not taxable confirmed. Date 03/2007 confirmed and disclosed. |
| New York: all material and labor charges for repair/maintenance/installation, incl. expenses and markups, taxable; capital improvements not; some case by case | tax.ny.gov repair_maintenance | PASS | Exact wording confirmed. |
| Repair example: $89 + $56 + (1.5 x $95 = $142.50) + $3.92 (7% of $56) = $291.42 | arithmetic | PASS | Recomputed. |
| Replacement: materials $420; labor 12 x $95 + $75 = $1,215; Good $5,302.60; Better $6,180.00; Best $7,549.60 | arithmetic | PASS | All three recomputed, incl. 7% tax ($257.60 / $315.00 / $404.60). |
| 30% deposit $1,854.00; balance $4,326.00 | arithmetic | PASS | |
| Margin/markup: $300/$1,300 = 23.1%; $1,000/0.7 = $1,428.57; table 20/30/40% = 25.0/42.9/66.7% markup, $1,250/$1,428.57/$1,666.67 | arithmetic | PASS | |
| CSV template formulas (D12..D29 cell refs, tax, total, balance) | file inspection | PASS | Row references match layout; total = D18+D23+D24+D26. |
| 7% tax, 30-day validity, 30% deposit | none | PASS | Labelled hypothetical or practice, not presented as rules. |
| CTA copy and "Made with Quotation Maker Pro" | data/product-facts.md | PASS | Uses AppCta component (waitlist variant while unpublished); only one CTA; no unsupported features. |
| No invented stats, quotes, testimonials | full read | PASS | None found. |

Notes for Sankar:
- SANKAR comment placeholder for electrical items on HVAC jobs remains open (intended).
- Sources are general contractor guidance, not HVAC-specific; the article says so.
- Not checked: image `/images/examples/us/hvac-estimate-template.png` rendering and the quote-maker `?example=` loading (outside fact scope).
