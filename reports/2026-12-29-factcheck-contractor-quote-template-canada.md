# Fact-check 2026-12-29: contractor-quote-template-canada (ca)

Both CRA pages re-read today with `scripts/fetch-doc`. Verdict: **no unresolved FAILs**. Article stays `published: 2026-12-29`.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Small supplier: $30,000 or less in any single calendar quarter and in the last four consecutive quarters; need not register | RC4022 | PASS | Matches text. |
| Over the threshold: must collect on the supply that took you over; register within 29 days | RC4022 | PASS | Matches text. |
| Rates: 5% GST non-participating, 13% ON, 14% NS from April 1, 2025, 15% other participating | CRA place-of-supply page | PASS | Matches the four rate bullets. |
| Alberta, Manitoba, Quebec, Saskatchewan are 5% GST | same | PASS | Each called "non-participating" in the page's examples. |
| NB, NL, PEI are HST at the "other participating" rate | same | PASS | Each called participating in examples; the page does not print 15% beside them by name. Implied by "any other participating province". |
| BC and territories not covered | same | PASS | Left out of the table, as the brief required. |
| "Place of supply is where the job is, not where you live" | same | FIXED | Overbroad. The page says services relating to real property follow where the property is (largest-proportion rule for multi-province jobs). Reworded, with the page's own Quebec company / Ontario warehouse example. |
| Tell customers on invoices, contracts, receipts or signs whether GST/HST is included or added | RC4022 | PASS | Matches. |
| Where HST applies, show total HST rate, not federal and provincial parts | RC4022 | PASS | Matches. |
| Registrant customers need specific details to support ITC/rebate claims; depends on sale amount | RC4022 | PASS | Matches. Tiers deliberately not listed. |
| 30 x 78 = 2,340; subtotal 4,020.00 | arithmetic | PASS | Recomputed. |
| 13% = 522.60, total 4,542.60; 5% = 201.00, total 4,221.00 | arithmetic | PASS | Recomputed. |
| 30% deposit 1,362.78; balance 3,179.82 | arithmetic | PASS | Recomputed; sums to 4,542.60. |
| "Valid until 29 January 2027" beside a 30-day example | arithmetic | FIXED | 30 days from 29 Dec 2026 is 28 Jan 2027. Changed. |
| CSV formulas | template file | PASS | Cell references match layout (items rows 10-15, subtotal E16, tax E19, total E20, deposit E22, balance E23). |
| Product claims | product-facts.md | PASS | Only the free quote maker and AppCta (waitlist variant). No Canada tax profile claimed. |
| Invented stats, quotes, testimonials | n/a | PASS | None. Example figures labelled illustrative. |

## Other checks
- Allowlist: canada.ca only (ca list). Market purity: no VAT or sales tax wording; en-CA spelling.
- `reviewBy` 2027-03-29 is within 6 months. Unchanged.
- One CTA block; no banned phrases found.

## Not done / open
- `/images/examples/ca/contractor-quote-template-canada.png` does not exist. `scripts/make-images` was not run (needs approval unattended). Render it before merge or the image is broken.
- One `<!-- SANKAR -->` marker remains.
- Open for Sankar from the brief: Semrush CA volume, and whether the app has a Canada GST/HST profile.
