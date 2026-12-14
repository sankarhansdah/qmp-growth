# Brief: cis invoice template (gb)

- Keyword row id: 17
- Market / language / currency: United Kingdom / en-GB / GBP (£). Spelling: colour, organisation. Tax: VAT (never "sales tax" or "GST"). Terms: "invoice", "subcontractor", "contractor", "sole trader".
- Search intent: A UK construction subcontractor (often a sole trader) wants a free invoice they can fill in today that works under CIS: labour and materials split, VAT right, and a clear idea of what the contractor will deduct and what they will receive.
- Winning format on the SERP: free downloadable invoice template (Word/Excel/Sheets/PDF) with a short explainer on the CIS deduction, plus a filled example.
- Target URL: /uk/cis-invoice-template/ (content path per CLAUDE.md is /uk/ although market code is gb)
- hreflangGroup: none (CIS and the domestic reverse charge are UK only).
- Volume/competition: not validated (no Semrush data for this cluster; keywords.csv volume blank). Winnability 2 from SERP check 2026-12-01.
- Cannibalisation: id 20 (sole trader invoice template, crowded), id 19 (electrician quote UK), id 5 (VAT on quotes), id 4 (UK quote template). This page is invoice-for-CIS only. Not a quote page.
- Scope guard: a **subcontractor-side** page. Do not write a contractor monthly-return guide (CIS300, verification, paying HMRC). Mention only to say what the contractor does.

## Current top results
Source of list: SERP 2026-12-01 in keywords.csv notes and WebSearch 2026-12-10. Only snippets were read this run (WebFetch of competitor pages not run, time budget spent on primary sources). Mark "not fetched" cells as unknown, not as findings.

| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://www.sumup.com/en-gb/invoices/invoicing-essentials/invoice-templates-for-construction/ | Template page | Construction invoice templates; one example shows "CIS deduction: 20% of £800.00 -160.00" (search snippet) | Not fetched. Check whether it applies the deduction to labour only and handles VAT/reverse charge. |
| 2 | https://freshbooks.com/en-gb/invoice-templates/sub-contractor | Template (Excel/Word/Sheets/PDF) | Subcontractor invoice template (snippet) | Not fetched. Likely gated/software pitch. |
| 3 | https://www.enerpize.com/templates/cis-invoice-template | Template download | Free download in several formats; labour and materials separated (snippet) | Not fetched. Page says "Posted on 17 August 2026". |
| 4 | https://www.zoho.com/uk/invoice/help/cis/cis.md | Software help doc | How to set up CIS in Zoho Invoice | Product documentation, not a template or explainer. |
| 5 | https://freshbooks.com/en-gb/hub/taxes/cis-deductions | Explainer | CIS deduction maths; example of £500 labour + £100 VAT + £200 materials (snippet) | Not fetched; blog not a primary source. |

Observed in 2026-12-01 SERP note: no HMRC template in results, so the field is thinner than other trades. Gap we can fill: a worked example that shows the same job three ways (not VAT registered; VAT registered, normal VAT; VAT registered, domestic reverse charge), with the deduction base and net payment spelled out from HMRC's own method. Verify gap by fetching rows 1-3 before drafting (open item for the writer/fact-checker).

## Real questions (exact wording)
Reddit and PAA unreachable (no reddit.com results returned for `site:reddit.com`). Fallbacks b) to d) used. Items marked "title" are thread/page titles from results; items marked "paraphrase" are not verbatim and must not be presented to readers as quotes. Only 3 verbatim, so the 5-question minimum is met only by including paraphrases; Sankar or a later run could add real threads.

| Question | Where | URL |
|---|---|---|
| CIS invoices Labour / Materials | AAT forum thread title (verbatim) | https://forums.aat.org.uk/Forum/discussion/33854/cis-invoices-labour-materials |
| Do I have to put in the CIS payment 20% the builder I work for | QuickBooks community thread title (verbatim) | https://quickbooks.intuit.com/learn-support/en-uk/transactions/do-i-have-to-put-in-the-cis-payment-20-the-builder-i-work-for/01/1610658 |
| Show CIS tax on invoices | QuickFile community thread title (verbatim) | https://community.quickfile.co.uk/t/show-cis-tax-on-invoices/41169 |
| CIS - Supply Only Invoices | AAT forum thread title (verbatim) | https://forums.aat.org.uk/Forum/discussion/450409/cis-supply-only-invoices |
| CIS and VAT not reverse charge | QuickBooks community thread title (verbatim) | https://quickbooks.intuit.com/community/vat-30/cis-and-vat-not-reverse-charge-123999 |
| Do I show the CIS deduction on my invoice? | Paraphrase of the question disputed across the QuickBooks and QuickFile threads above | same URLs |
| Does the CIS deduction apply to materials? | Paraphrase; answered by GOV.UK subcontractor guide "What does not count as your pay" | https://www.gov.uk/what-you-must-do-as-a-cis-subcontractor/get-paid |
| Can I add a mark-up on materials on a CIS invoice? | Paraphrase; QuickFile community and Menzies guide disagree (non-primary), CISR15060 settles it | https://www.gov.uk/hmrc-internal-manuals/construction-industry-scheme-reform/cisr15060 |
| What rate of CIS will be deducted from me? | Paraphrase | https://www.gov.uk/what-you-must-do-as-a-cis-subcontractor/get-paid |
| When do I charge VAT and when is it reverse charge? | Paraphrase | https://www.gov.uk/guidance/vat-reverse-charge-technical-guide |

## Pain points from reviews/threads
Play Store review mining not possible with available tools; none of the competitors in data/competitors.md is UK/CIS specific. Disagreement in forum threads is itself the pain: subcontractors do not know whether to show the deduction, and whether to split materials.

| Quote (short) | Source | URL |
|---|---|---|
| "Yes, you must show the 20% CIS deduction on your invoice." (an answer, claim disputed; do not repeat as fact) | QuickBooks community answer | https://quickbooks.intuit.com/learn-support/en-uk/transactions/do-i-have-to-put-in-the-cis-payment-20-the-builder-i-work-for/01/1610658 |
| Opposite view: invoice the full value; no need to show deductions (paraphrased from snippet) | QuickFile support | https://support.quickfile.co.uk/t/cis-subcontractors/12095 |

## Verified facts (primary sources only)
All read via scripts/fetch-doc on 2026-12-10 unless marked.

| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| Standard deduction rate 20% if registered for CIS and contractor can verify you; otherwise 30%; 0% with gross payment status | https://www.gov.uk/what-you-must-do-as-a-cis-subcontractor/get-paid | "they'll take deductions at the standard rate of 20% if both of these apply: you're registered for CIS; they can verify you. If either do not apply, contractors will take deductions at a higher rate of 30%." / "If you have gross payment status, the contractor will not take deductions from your payments." | 2026-12-10 | VERIFIED. Rates change over time; GOV.UK Oct 2026 employer bulletin mentioned in search results was NOT read. Writer must flag review_by, fact-checker re-check. |
| HMRC tells the contractor which rate to use when they verify you | https://www.gov.uk/what-you-must-do-as-a-cis-contractor/make-deductions-and-pay-subcontractors | "HM Revenue and Customs (HMRC) will tell you how much to deduct from a subcontractor's payments when you verify them." | 2026-12-10 | VERIFIED |
| Give the contractor your UTR and legal business or trading name exactly as registered | https://www.gov.uk/what-you-must-do-as-a-cis-subcontractor/get-paid | "give them the exact details you gave when you registered for the Construction Industry Scheme (CIS). Include your: Unique Taxpayer Reference (UTR); legal business or trading name" | 2026-12-10 | VERIFIED (use as a checklist item for the invoice header; the page does not say these must be on the invoice, so word it as "match the details you registered with") |
| Not deducted from: VAT, consumable stores, plant hired for the job, manufacturing/prefabricating materials, materials you paid for directly | same | "Contractors will not take CIS deductions from amounts you charge on your invoice for: VAT; equipment which is now unusable ('consumable stores'); plant hired for the job; manufacturing or prefabricating materials; materials that you have paid for directly" | 2026-12-10 | VERIFIED |
| Contractor may ask for receipts; with no evidence they estimate materials | same | "Your contractor may ask for evidence of payments you have made for materials (for example, receipts). If you do not have any evidence, the contractor will estimate the cost of the materials." | 2026-12-10 | VERIFIED |
| Calculation method: start with gross invoice, subtract VAT, consumables, fuel (not travel), plant hire, manufacturing/prefab, materials paid for directly, then apply rate | https://www.gov.uk/what-you-must-do-as-a-cis-contractor/make-deductions-and-pay-subcontractors | "start with the total (gross) amount of the subcontractor's invoice. Take away the amount the subcontractor has paid for: VAT ... materials (only if they paid for them directly) ... Finally, deduct the CIS percentage rate (as given to you by HMRC) from the amount left." | 2026-12-10 | VERIFIED |
| "Direct cost" means what you can show you paid | https://www.gov.uk/hmrc-internal-manuals/construction-industry-scheme-reform/cisr15060 | "'Direct cost' means what the subcontractor can demonstrate what they directly paid for the materials." | 2026-12-10 | VERIFIED. So a mark-up above cost is not "direct cost" and falls inside the deduction base. Writer: state as the consequence of this definition, attributed to HMRC's manual, and do not cite the Menzies/QuickFile views. |
| Withholding or overstating materials cost lets the contractor estimate it | same | "if the subcontractor withholds this information the contractor will be entitled to estimate the cost of materials." / "If the equipment cost is not specified, the contractor must estimate it to determine what part of the overall payment is subject to deduction." | 2026-12-10 | VERIFIED. Useful warning: a "supply and fix" invoice where install is shown as free or materials look inflated. |
| Contractor must give a payment and deduction statement within 14 days of end of each tax month; keep statements | https://www.gov.uk/what-you-must-do-as-a-cis-subcontractor/get-paid | "They must give it to you within 14 days of the end of each tax month." / "Keep a record of your statements, as HMRC might ask for evidence of your deductions" | 2026-12-10 | VERIFIED |
| HMRC CIS 340 Appendix D has worked examples at 20% (D1 labour-only £200 payment, £40 deducted; D2 supply and fix, £600 payment, £72 deducted) | https://www.gov.uk/government/publications/construction-industry-scheme-cis-340/construction-industry-scheme-a-guide-for-contractors-and-subcontractors-cis-340 | "Total payment £600 Amount deducted £72" (Example D2); D1 labour-only: "Total payment £200 Amount deducted £40" | 2026-12-10 | PARTLY VERIFIED. fetch-doc with --grep dropped the table rows, so the line-by-line D2/D3 figures are not confirmed. Writer: do NOT reproduce D2/D3 numbers; use our own invented example figures (labelled illustrative) and cite the method page. Fact-checker may re-fetch Appendix D in full. |
| Reverse charge applies to most building/construction services reported within CIS, standard or reduced rate | https://www.gov.uk/guidance/vat-domestic-reverse-charge-for-building-and-construction-services | "The VAT domestic reverse charge must be used for most supplies of building and construction services." / "The charge applies to standard and reduced rate VAT services: reported within the Construction Industry Scheme" | 2026-12-10 | VERIFIED |
| Reverse charge does not apply to private householders (not VAT registered) | https://www.gov.uk/guidance/vat-reverse-charge-technical-guide | "if services are provided to a private domestic customer, the reverse charge does not apply because the customer will not be VAT registered." | 2026-12-10 | VERIFIED |
| End user / intermediary supplier: no reverse charge only if customer tells you in writing | same | "The reverse charge does not apply for supplies to end users when the end user tells their supplier or building contractor in writing that they're an end user." / "If you're a supplier, and you believe your customer is an end user but they have not notified you in writing, you should still apply the reverse charge" | 2026-12-10 | VERIFIED |
| Invoice for a reverse charge supply must include the reference "reverse charge"; wording not prescribed; examples | https://www.gov.uk/hmrc-internal-manuals/vat-reverse-charge-for-building-and-construction-services-manual/vatrevcon37100 | "invoices for reverse charge supplies must include the reference 'reverse charge'." Examples: "reverse charge: VAT Act 1994 Section 55A applies", "reverse charge: Customer to pay the VAT to HMRC." | 2026-12-10 | VERIFIED |
| Reverse charge VAT amount should be stated but not included in total VAT charged | same | "the amount of VAT to be accounted for under the reverse charge should be clearly stated on the invoice but should not be included in the amount shown as total VAT charged." | 2026-12-10 | VERIFIED |
| Supplier must still show all normal VAT invoice information on a reverse charge invoice | same | "the supplier must show all the information normally required to be shown on a VAT invoice" | 2026-12-10 | VERIFIED |
| Reverse charge: 5% disregard for a minor element in a single supply | https://www.gov.uk/guidance/vat-reverse-charge-technical-guide | "If the reverse charge part of the supply is 5% or less of the whole supply value this can be disregarded" | 2026-12-10 | VERIFIED but optional; may skip (edge case) |
| Security systems supplied on their own are outside the reverse charge | https://www.gov.uk/guidance/vat-domestic-reverse-charge-for-building-and-construction-services | "Do not use the charge for the following services, when supplied on their own: installing security systems, including burglar alarms, closed circuit television and public address systems" | 2026-12-10 | VERIFIED; relevant only if a trade section mentions CCTV/alarm installers |
| Invoice must include a unique identification number; sole traders add own name/business name; limited companies the full company name; VAT invoices need more | https://www.gov.uk/invoicing-and-taking-payment-from-customers/invoices-what-they-must-include | "Your invoice must include: a unique identification number" / "If you're a sole trader, the invoice must also include: your name and any business name being used" / "If your company is a limited company, you must include the full company name as it appears on the certificate of incorporation." | 2026-12-10 | PARTLY VERIFIED. fetch-doc output dropped most of the bullet list (only first/last items visible). Writer must not list other required fields (date, address, description, amount, payment terms) as "required by GOV.UK" until the full page or the VAT invoice page is read. Fact-checker: re-fetch with WebFetch. |
| VAT invoice must show VAT number and display VAT separately | https://www.gov.uk/charge-reclaim-record-vat (from partial read) | "invoices must include your VAT number and display the VAT separately" | 2026-12-10 | VERIFIED |
| CIS applies to payments to local authorities/public bodies: out of scope from 6 April 2026 | CIS 340 | "From 6 April 2026, payments made to subcontractors who are local authorities or public bodies will be outside the scope of the CIS." | 2026-12-10 | VERIFIED but not needed for this page |
| Whether a subcontractor must or should show the CIS deduction on the invoice | none found | n/a | 2026-12-10 | UNVERIFIED. GOV.UK says the contractor calculates it and issues the statement; no primary source requires the subcontractor to show it. Writer: say "GOV.UK puts the calculation on the contractor"; offer the deduction lines as an optional "for your records" block, or leave off. Do not tell readers they must. |
| Subcontractor's invoice must split labour and materials | none found | n/a | 2026-12-10 | UNVERIFIED as a legal requirement. What IS verified: materials you cannot evidence get estimated by the contractor (CISR15060). So splitting and keeping receipts protects the reader. Frame as that. |
| VAT registration threshold (£90,000) | not read this run | n/a | n/a | UNVERIFIED; leave out unless the writer fetches gov.uk/vat-registration/when-to-register |
| Reverse charge only between VAT-registered, CIS-registered businesses | technical guide (partly seen) | "VAT and Construction Industry Scheme registered" appears in the end-user definition only | 2026-12-10 | UNVERIFIED as a full statement; writer should fetch the "supply" how-to page (URL not found, 404 on guessed paths) or phrase narrowly using the verified private-householder line |

Date-sensitive: the CIS rate set, VAT thresholds and CIS 340 appendix examples ("20% was the rate in force at the time of writing") change. `review_by` max 2027-06-10; suggest 2027-03-10 given a rate-based page.

## Our angle (why ours will be the best answer)
- Worked example (writer recompute and label as illustrative figures):
  - Job: 3 days rewiring a small commercial unit as subcontractor to a main contractor. Labour £800.00, materials bought by the subcontractor at cost £400.00 (receipts held), CIS rate 20%.
  - A. Not VAT registered: invoice £1,200.00. Deduction base £1,200 - £400 = £800. Deduction £160.00. Net £1,040.00.
  - B. VAT registered, normal VAT (e.g. customer is an end user who has notified in writing): net £1,200 + VAT £240 = £1,440. Base = £1,440 - £240 VAT - £400 = £800. Deduction £160. Contractor pays £1,280.00.
  - C. VAT registered, domestic reverse charge: invoice £1,200 net, VAT line shows reverse-charge text, 0 charged. Base £800. Deduction £160. Contractor pays £1,040 and accounts for the £240 VAT to HMRC.
  - D. Same job with £100 mark-up on materials (invoice materials £500, cost £400): base £900, deduction £180 at 20%. Shows why mark-up is inside the base (CISR15060 "direct cost" definition).
  - E. Same job, no receipts: contractor estimates materials; the deduction can be higher.
  - Show 30% variant of A for the unregistered case: £240 deducted.
- Asset: ungated invoice template at /templates/gb/cis-invoice-template.csv (labour, materials at cost, mark-up, VAT, reverse charge text toggle, optional "CIS deduction for my records" block, formula totals; follow the pattern in /templates/au and /templates/global). Plus a checklist of header fields. Note CLAUDE.md requires templates under /templates/. Link /tools/quote-maker/ at most once.
- First-hand detail needed from Sankar: not his market (he is not UK-based per notes; experience-notes.md has no UK/CIS content). Do NOT fabricate. Optional marker only where electrical examples are used: `<!-- SANKAR: add 1-2 lines of field experience about how labour vs materials are split on electrical jobs -->`. Safe to omit.
- Gaps to fill vs SERP: three VAT treatments of the same job; mark-up consequence; no-receipts consequence; what the contractor must give back (statement within 14 days); reverse-charge wording from HMRC; a printable plain-English "what the contractor does with your invoice" section; honest line that GOV.UK doesn't say you must show the deduction.
- Do not give advice on whether the reader should be VAT registered or CIS registered or apply for gross payment status. State what GOV.UK says, link to the page.

## Outline
- H2 Download the free CIS invoice template (top, ungated file link; one-line what's inside)
- H2 What a CIS invoice needs to show (checklist: unique number, your name/business name matching your CIS registration + UTR, customer, description, labour, materials at cost, VAT if registered, total; only mark fields "required" where a verified source says so)
  - facts: invoice must-include (partial), UTR/name (get-paid page); Q: Show CIS tax on invoices
- H2 How the CIS deduction is worked out (contractor's method, step list; what is not deducted from)
  - facts: method page, get-paid "does not count as your pay"; Q: Does the CIS deduction apply to materials?
  - H3 Rates: 20%, 30%, 0% (review_by flag)
  - H3 Do I show the deduction on my invoice? (answer from what is verified: contractor calculates; optional for your records)
- H2 Labour and materials: why to split them
  - facts: CISR15060 direct cost, estimate rule, receipts; mark-up consequence; Q: Can I add a mark-up on materials?; Q: CIS invoices Labour / Materials
- H2 VAT on a CIS invoice
  - H3 Not VAT registered: no VAT line
  - H3 VAT registered, normal VAT
  - H3 Domestic reverse charge: wording, how to show the VAT amount
  - H3 Private householder customers: reverse charge does not apply
  - facts: reverse-charge rows; Q: CIS and VAT not reverse charge
- H2 Worked example: one job, three ways (table A/B/C, plus mark-up and no-receipts notes)
- H2 After you send it: payment and deduction statement (14 days; keep statements)
- H2 Common mistakes (materials with unexplained mark-up; name mismatch with registration; VAT on reverse-charge invoice; missing receipts), only items backed by verified rows
- H2 Frequently asked questions (the Q table above; paraphrases must not be shown as user quotes)
- Single CTA block (waitlist variant: app not yet published, PACKAGE_ID is TODO), then tax disclaimer "This is general information, not tax advice. Check with a tax professional for your situation.", then "Last reviewed: 2026-12-10" line.
- Frontmatter: market gb, reviewBy 2027-03-10.

## Internal links
- Out: /uk/ (hub), /tools/quote-maker/ (once), /templates/, /quotation-template/ (generic quote; global), /how-to-make-a-quotation/ optional.
- Future out (do not link until published): ids 5 (VAT on quotes), 19 (electrician quote UK), 4 (UK quote template), 20 (sole trader invoice).
- In (existing pages that should link here): /templates/ hub (add), /uk/ hub (add). No existing UK article yet. Add entry to data/link-map.json at writer/linker stage (not done in the brief run).

## Product fit (where QMP genuinely helps the reader next)
Reader invoices for every job and recalculates labour, materials and VAT each time. QMP (per data/product-facts.md): saves client and item details, VAT tax profile with tax-inclusive/exclusive pricing, discounts and other charges, PDF export with logo and signature, shares via any app, works offline. Free plan 5 documents a month. Use the waitlist CTA variant (no <PACKAGE_ID>). Do NOT claim: a CIS-specific feature, a CIS deduction line, reverse charge wording, UTR field, or quote-to-invoice conversion; none is in product-facts.md. Do not suggest QMP computes the deduction. Honest option: the CTA can say it saves labour and materials items as separate lines and applies VAT, nothing about CIS.

## Open questions for Sankar
1. UK content path: CLAUDE.md says /uk/ for market gb; confirm (brief uses /uk/cis-invoice-template/).
2. Is it acceptable that this page has no first-hand Sankar detail (not UK/CIS)? Plan assumes yes.
3. Does QMP have a UTR/reference field or a "reverse charge" note field? If yes add to product-facts.md and the CTA can mention it.
4. Fetch gaps for the next agent: full GOV.UK invoice must-include list and VAT invoice fields, CIS 340 Appendix D table rows, the "supply" side of the reverse charge guide, and the three competitor pages (rows 1 to 3), and the Oct 2026 employer bulletin to confirm no CIS rate change. None blocks the draft but the writer must exclude UNVERIFIED rows.
