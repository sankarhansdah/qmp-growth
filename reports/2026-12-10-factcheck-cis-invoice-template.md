# Fact-check 2026-12-10: gb/cis-invoice-template

Result: 0 unresolved FAILs. Article stays `published: 2026-12-10`, `reviewBy: 2027-03-10` (CIS rates and VAT rules are the likeliest to change; 3 months is within the 6-month cap).
Method: every cited GOV.UK page re-read today with scripts/fetch-doc (--grep to get past the cookie banner). Domain gov.uk is on the allowlist.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Invoice needs a unique ID number | GOV.UK invoices page | PASS | "a unique identification number" |
| Sole trader: name and any business name; limited company: full name per certificate of incorporation | same | PASS | Text matches |
| Give contractor exact registered details incl. UTR and legal/trading name | CIS get-paid | PASS | Article correctly says the page does not require them on the invoice |
| VAT invoices include VAT number and show VAT separately | charge-reclaim-record-vat | PASS | Previously only partly read; now confirmed |
| Contractor method: gross invoice, minus VAT and materials paid directly, then apply rate | CIS contractor page | PASS | |
| Fuel (not travel) is taken away | CIS contractor page | PASS | "fuel used, except for travelling" |
| No deduction from VAT, consumable stores, plant hire, manufacturing/prefab, materials paid directly | CIS get-paid | PASS | |
| 20% / 30% / gross payment status no deduction | CIS get-paid | PASS | Rates re-read today. Oct 2026 bulletin still not read; reviewBy covers it |
| Contractor may ask for receipts, otherwise estimates | CIS get-paid; CISR15060 | PASS | |
| "Direct cost" definition; mark-up falls inside the deduction base | CISR15060 | PASS | Consequence is the article's inference from the quoted definition and is attributed as such |
| Payment and deduction statement within 14 days of tax month end; keep statements | CIS get-paid | PASS | |
| Standard VAT rate 20% | gov.uk/vat-rates | PASS | |
| Reverse charge must be used for most building services; standard and reduced rate, reported within CIS | reverse charge guidance | PASS | |
| End users: no reverse charge if they notify in writing; if not notified, still apply | technical guide | PASS | |
| Private domestic customer: reverse charge does not apply | technical guide | PASS | |
| Invoice must include reference "reverse charge"; wording not prescribed; examples | VATREVCON37100 | PASS | |
| Reverse charge VAT amount stated but not in total VAT charged | VATREVCON37100 | FIXED | Source begins "Unless otherwise agreed with HMRC"; qualifier added |
| Must still show all normal VAT invoice information | VATREVCON37100 | PASS | |
| Example arithmetic A, B, C (£1,040 / £1,280 / £1,040; deductions £160) | recomputed | PASS | |
| 30% variant: £240 deducted, £960 received | recomputed | PASS | |
| £100 mark-up variant: base £900, deduction £180, receive £1,120, mark-up costs £20 | recomputed | PASS | |
| CSV formulas (rows 10-30) | recomputed | PASS | Subtotal, VAT, total, reverse charge VAT, deduction base and net payment all reference the right cells |
| Product claims in CTA (documents, free 5 a month, PDF export) | data/product-facts.md | PASS | Waitlist variant shows while app unpublished. No CIS or reverse charge claims. |
| No invented stats, quotes or testimonials | whole article | PASS | Forum views described without quotes; illustrative figures labelled |

## Other fixes
- Added the missing blank line before the "Worked example" heading.

## Open items (not fact issues)
- The example image `site/public/images/examples/gb/cis-invoice-template.png` and the og card `site/public/og/gb/cis-invoice-template.png` do not exist yet. scripts/pipeline.sh runs scripts/make-images after the run, which should create them. Check the PR build for a broken image before merging.
- Hub links from /uk/ and /templates/ not confirmed (writer note).
- Brief gap check (competitor pages 1-3) was never fetched. The "thin SERP" claim is not in the article, so nothing to fix.
- unslop-ui not run by writer; the article is copy only, no component changed.
