# Brief: tax invoice requirements australia (au)

- Keyword row id: 25
- Market / language / currency: Australia / en-AU / AUD. Spelling: colour, organisation. Term: "tax invoice". Tax: GST 10%. Never say "sales tax" or "VAT".
- Search intent: A small business owner or tradie wants to know exactly what a tax invoice must contain (ABN, "tax invoice" wording, GST, buyer details), when one is required, and wants a correct layout to copy.
- Winning format on the SERP: official ATO / business.gov.au guidance plus accounting-brand guides (Xero, QuickBooks, Stripe, Wise, Airwallex) with a checklist.
- Target URL: /au/tax-invoice-requirements-australia/
- hreflangGroup: none (other markets have different tax rules)
- Volume/competition: not validated (Keyword Planner not run).
- Cannibalisation: row 27 (do quotes need GST) and row 26 (tradie quote). This page is about invoices only; link to those once published.
- Run note: score tie at 36 (rows 25, 30, 32, 40-49); picked the first in file order.

## Current top results
ATO pages returned HTTP 403 to WebFetch and scripts/fetch-doc. Only row 2 was read (business.gov.au). Others are from search results/snippets only, not full reads.

| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices/what-your-invoice-needs-to-include | Official guidance | Seven details under $1,000; buyer identity/ABN at $1,000 or more; mixed taxable items (per snippet) | Not fetched (403). No worked example |
| 2 | https://business.gov.au/finance/payments-and-invoicing/how-to-invoice | Official guidance | When required, contents, buyer rule, "tax invoice" vs "invoice" wording (read) | Short; no example; says "over $1000" where ATO snippet says "$1,000 or more" |
| 3 | https://www.ato.gov.au/Issuetaxinvoice | Official guidance | When to provide (snippet) | Not fetched |
| 4 | https://stripe.com/en-lu/resources/more/australian-tax-invoice-requirements | Guide | Contents, timing (snippet) | Not fetched; gap analysis only |
| 5 | https://www.xero.com/au/guides/tax-invoice-requirements/ | Guide | Requirements (snippet) | Not fetched |
| 6 | https://quickbooks.intuit.com/au/blog/taxes/what-is-a-tax-invoice/ | Blog | What is a tax invoice (snippet) | Not fetched |
| 7 | https://wise.com/au/blog/how-to-make-tax-invoice | Blog | How to create (snippet) | Not fetched |
| 8 | https://www.airwallex.com/en-au/blog/tax-invoice-requirements | Blog | Requirements (snippet) | Not fetched |
| 9 | https://stripe.com/gb/resources/more/tax-invoice-vs-regular-invoice-in-australia | Guide | Tax invoice vs invoice (snippet) | Not fetched |

SERP pattern (low confidence, snippets): official pages list fields without a filled example; brand guides repeat the list. Opening: a filled example with real numbers, an "invoice or tax invoice" decision, and an ungated template. Re-read rows 1-3 in full once ATO is reachable.

## Real questions (exact wording)
Reddit/PAA unreachable; a reddit-targeted search returned no threads. Fallbacks (a)/(d) only. Wording below is from page titles or derived, NOT verbatim user posts; the writer must not present them as user quotes. Fewer than 5 verbatim user questions: flagged for Sankar.

| Question | Where | URL |
|---|---|---|
| What must a tax invoice include? | ATO page title "what your invoice needs to include" (paraphrase) | https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/tax-invoices/what-your-invoice-needs-to-include |
| When do I have to give a tax invoice? | ATO page title "When to provide a tax invoice" (paraphrase) | https://www.ato.gov.au/Issuetaxinvoice |
| Tax invoice vs regular invoice: what is the difference? | Stripe page title | https://stripe.com/gb/resources/more/tax-invoice-vs-regular-invoice-in-australia |
| What is a tax invoice? | QuickBooks AU title | https://quickbooks.intuit.com/au/blog/taxes/what-is-a-tax-invoice/ |
| How to create a tax invoice in Australia | Wise title | https://wise.com/au/blog/how-to-make-tax-invoice |
| Invoice with no GST | PropertyChat thread title | https://www.propertychat.com.au/community/threads/invoice-with-no-gst.17963/ |
| Do I need an ABN on my invoice? | Derived from business.gov.au contents list | https://business.gov.au/finance/payments-and-invoicing/how-to-invoice |
| Do I need the buyer's ABN on a tax invoice? | Derived from the $1,000 rule | same |

## Pain points from reviews/threads
Play Store review access unavailable; none retrieved. Not fabricated.

| Quote (short) | Source | URL |
|---|---|---|
| none retrieved | | |

## Verified facts (primary sources only)
| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| GST-registered business must give a tax invoice for a taxable sale over $82.50 incl. GST | https://business.gov.au/finance/payments-and-invoicing/how-to-invoice | "a taxable sale is more than $82.50 (including GST)" | 2026-12-26 | VERIFIED |
| Must give one on request, any amount, within 28 days | same | "a customer asks for one (regardless of the amount) – you have 28 days to give it to them." | 2026-12-26 | VERIFIED |
| Tax invoice must carry the words "tax invoice", business name, ABN, issue date, description with quantity and price, GST amount | same | "By law, you must include these details on all tax invoices:" | 2026-12-26 | VERIFIED (read via WebFetch summary; fact-checker re-read exact list) |
| Buyer identity or ABN needed on higher-value sales | same | "You must also include the buyer’s identity or ABN on invoices for sales over $1000." | 2026-12-26 | VERIFIED as "over $1000". ATO snippet says "$1,000 or more": boundary UNVERIFIED; avoid stating the exact-$1,000 case |
| Non-GST business uses "invoice", never "tax invoice" | same | "the word ‘invoice’ – you must not use ‘tax invoice’" | 2026-12-26 | VERIFIED |
| GST registration threshold $75,000 ($150,000 non-profit) | https://business.gov.au/registrations/register-for-taxes/register-for-goods-and-services-tax-gst | "You must register for GST if: your business has a GST turnover of $75,000 or more" | 2026-12-01 (prior brief) | VERIFIED; recheck date before ship |
| Seven details for sales under $1,000 incl. GST-amount-or-"includes GST" statement and taxable flag | ATO what-your-invoice-needs-to-include | Snippet only | 2026-12-26 | UNVERIFIED: ATO 403. Exclude until read |
| Mixed taxable and GST-free items must show which are taxable | same ATO page | Snippet only | 2026-12-26 | UNVERIFIED |
| Buyer needs a valid tax invoice to claim GST credits | legislation.gov.au GST Act 1999 s29-70 | Not read | 2026-12-26 | UNVERIFIED: fact-checker to read https://www.legislation.gov.au/C2004A00446/ |
| A document headed "Invoice" may still qualify | ATO | Search summary only | 2026-12-26 | UNVERIFIED and conflicts with business.gov.au wording; exclude |
| Detailed rules: GST Regulations 2019 | https://www.legislation.gov.au/F2019L00417/2025-11-01/2025-11-01/text/original/epub/OEBPS/document_1/document_1.html | Not read | 2026-12-26 | UNVERIFIED: try fetch-doc --grep "tax invoice" |

## Our angle (why ours will be the best answer)
- Worked example: illustrative figures, writer recomputes: labour 6 h x $95.00 = $570.00; materials $412.00; call-out $80.00; subtotal ex-GST $1,062.00; GST $106.20; total $1,168.20 (over $1,000, so show buyer identity or ABN). Add a small-sale layout and a mixed taxable/GST-free example only once the ATO wording is verified.
- Asset: ungated CSV/Excel template at /templates/au/tax-invoice-template-australia.csv with formula totals (same pattern as existing AU templates), plus a field checklist keyed to the $82.50 / $1,000 rules. Decision box: "Invoice or tax invoice?" from verified rows.
- First-hand detail from Sankar: generic page; optional `<!-- SANKAR: add 1-2 lines of field experience about invoicing progress claims or chasing payment on site -->`. Check data/experience-notes.md first.
- Gaps to fill: filled layout with numbers, GST-registered vs not, 28-day rule, quote is not a tax invoice.

## Outline
- H2 Download the free tax invoice template (ungated, first)
- H2 What a tax invoice must include (checklist; verified rows only)
  - H3 Higher-value sales: buyer identity or ABN
  - answers: What must a tax invoice include? Do I need an ABN on my invoice?
- H2 Tax invoice or invoice? (GST-registered vs not; $75,000 threshold)
  - answers: Tax invoice vs regular invoice; Invoice with no GST
- H2 When you have to give one ($82.50 incl. GST; on request within 28 days)
  - answers: When do I have to give a tax invoice?
- H2 Worked example (full arithmetic table)
- H2 Quote vs tax invoice (short; link to row 27 once published)
- H2 Frequently asked questions (5+, paraphrased)
- Single CTA block (waitlist variant until <PACKAGE_ID> set), then "This is general information, not tax advice. Check with a tax professional for your situation." and "Last reviewed" line
- Frontmatter reviewBy: max 2027-06-26

## Internal links
- Out: /au/, /au/quote-template-australia/, /au/construction-quote-template/, /tools/quote-maker/ (once), /templates/
- Do not link until published: rows 26, 27, 45
- In: /au/quote-template-australia/, /au/construction-quote-template/, /au/ hub, /templates/

## Product fit (where QMP genuinely helps the reader next)
The reader invoices repeatedly. QMP saves business details and items, applies GST (inclusive or exclusive), exports PDF, shares via WhatsApp/email, works offline. Free plan: 5 documents/month. Waitlist CTA. Do not claim an ABN field or "tax invoice" label compliance; neither is in data/product-facts.md.

## Open questions for Sankar
1. ATO pages return 403 to WebFetch and fetch-doc. Can you paste "what your invoice needs to include" text, or confirm the seven items and whether the buyer rule is "$1,000 or more" or "over $1000"?
2. Verbatim r/AusFinance or tradie-forum questions on invoices would fill the questions table.
3. Does the app label documents "Tax invoice" and have an ABN field? If not, the template must not imply it does.
