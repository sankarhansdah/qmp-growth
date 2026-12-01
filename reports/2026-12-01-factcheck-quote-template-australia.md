# Fact-check 2026-12-01: au/quote-template-australia

Sources fetched today (WebFetch): business.gov.au display-prices and GST registration pages. Both on the AU allowlist.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Total price must include all charges, taxes, duties, levies or fees (GST given as example) | display-prices | PASS | Matches page text. |
| Part price must be accompanied by total as single figure, as noticeable | display-prices | PASS | Matches. |
| FAQ: "'$500 plus GST' headline does not meet that" | display-prices | FIXED | Page never mentions "plus GST"; this went beyond the source. Reworded to say the page does not address it. |
| GST turnover $75,000 or more; register within 21 days of becoming aware | GST registration | PASS | Matches. Added a note that the page gives a higher threshold for non-profits (figure left out). |
| Include GST in price of most goods and services once registered | GST registration | PASS | Matches. |
| GST at 10% | GST registration | FIXED | Was uncited. Page says "a tax of 10% on most goods, services and other items sold or consumed in Australia"; citation added. |
| Worked example: 6x95=570; 570+412+80=1,062; GST 106.20; total 1,168.20; 30% deposit 350.46; balance 817.74 | recomputed | PASS | All correct. Matches the JSON example and CSV formulas (rows 9-21 checked). |
| Expiry example "31 January 2027" vs 30-day validity | internal | FIXED | Inconsistent with 30 days from 2026-12-01; changed to 31 December 2026. |
| Checklist items, 30% deposit, 30-day validity | n/a | PASS | Labelled practical advice / illustrative, not legal claims. |
| Product claims (CTA, quote maker, free 5 docs/month) | product-facts.md | PASS | CTA component shows the "coming soon" text while the app is unpublished. No extra feature claims. |
| Invented stats/testimonials | n/a | PASS | None. |

## Remaining issues
- 0 unresolved FAILs. reviewBy 2027-05-31 is within 6 months, kept.
- `/images/examples/au/quote-template-australia.png` is not in the repo yet; the writer report says scripts/make-images renders it. Confirm before merge or the image 404s.
- SANKAR marker on variations is still open.
- unslop-ui not run: no UI components changed.
- A scripted edit (python3) needed approval and was skipped; edits were made with the edit tool instead.
