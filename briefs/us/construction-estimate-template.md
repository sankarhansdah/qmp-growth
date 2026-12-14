# Brief: construction estimate template (us)

- Keyword row id: 57 (added in PR #19; mark it published with target_url once #19 and this PR are merged)
- Market / language / currency: US / en-US / USD
- Volume: 1,000/mo, KD 12 (Semrush US via SEO Tool Adda, 2026-12-09). Secondary: construction cost estimate template, construction estimate form, building estimate template (320, KD 34), commercial construction estimate template.
- Search intent: a contractor or builder wants a free estimate sheet that turns plans into a price, and wants to know how to fill it in (takeoff, unit costs, labor, subs, contingency, overhead and profit).
- Target URL: /us/construction-estimate-template/
- Cannibalisation check: `us/construction-bid-proposal-template` is the customer-facing signed document (payment schedule, acceptance). `us/free-estimate-template` is a short generic estimate. This page is the costing step: takeoff, direct cost, contingency, O&P. Each page links to the others.

## Current top results
SERP checked 2026-12-14 via WebSearch; Smartsheet and Levelset read in full (fetch summaries).

| # | URL | Format | Misses |
|---|---|---|---|
| 1 | https://www.smartsheet.com/content/construction-estimate-templates | 9 template downloads (Excel/Word/PDF/Sheets), soft trial modal, ~1.2k words | No worked example, no dollar figures, no overhead, no allowances, no takeoff method |
| 2 | https://www.levelset.com/blog/free-construction-estimate-template/ | Sheets + PDF, ungated, ~850 words | No worked example; "10-10 rule" with no margin math; tax only implied; no allowances, change orders or validity |
| 3 | jotform, adobe, capterra, getjobber, servicetitan, freshbooks, venngage, xero, housecallpro, coconstruct, projectmanager | Template pages | Not read this run |

Semrush 2026-12-09 snapshot: top 10 (Scribd, template.net, Pinterest x2, Jotform, SimplyWise, Mastt, Sinnaps, Proposable) all have 0-4 referring domains.

## Verified facts (primary sources only)
| Claim | Source URL | Proof | Accessed |
|---|---|---|---|
| TX: separated contract, collect tax on materials charge; labor not taxable; lump-sum: pay tax on supplies, don't charge customer. Covers building, repairing or remodeling homes | https://comptroller.texas.gov/taxes/publications/94-116.php | "Under a lump-sum contract, you pay tax on all your supplies, materials, equipment, and taxable services when you buy them." Page dated 03/2007, modified 2025-01-31 | 2026-12-14 |
| NY: materials and labor on repair, maintenance, installation taxable; capital improvements not | https://www.tax.ny.gov/pubs_and_bulls/tg_bulletins/st/repair_maintenance.htm | carried from HVAC brief (2026-12-14) | 2026-12-14 |
| CA: home improvement down payment max $1,000 or 10%, whichever is less; no exception for special-order materials | https://www.cslb.ca.gov/Consumers/Hire_A_Contractor/Home_Improvement_Contracts/What_Is_A_Contract.aspx | "The down payment cannot be more than $1,000 or 10 percent of the contract price, whichever is less" | 2026-12-14 |
| CA: later payments must not exceed value of materials and work performed | https://www.cslb.ca.gov/Resources/IndustryBulletins/2022/Industry_Bulletin_Progress_Payment_Restrictions.pdf | "subsequent payments must not exceed the value of materials and work performed" (Bulletin 22-14, 2022-11-22) | 2026-12-14 |
| CA: contract should identify contractor, address, license no.; written; rights to cancel; who gets permits; completion date | CSLB page above | quoted in article | 2026-12-14 |
| Contingency %, O&P %, waste %, validity | none | practice only | - |

## Our angle
- Worked takeoff for a 24 x 24 ft detached garage (concrete cu yd, pitch factor, squares, OSB sheets, siding, trusses), every formula shown.
- Full cost-to-price walk: direct cost, 5% contingency, 20% O&P, permit at cost, 7% hypothetical tax on the materials share, CA deposit cap applied to the example.
- Markup vs margin table; "10 and 10" = 16.7% margin.
- Asset: ungated CSV with formulas for every subtotal, contingency, O&P and tax.
- Sankar experience marker on takeoffs from drawings.

## Product fit
Estimate documents, saved items and clients, tax lines, PDF with logo and signature (data/product-facts.md). Waitlist CTA until package ID is set. Do not claim takeoff, plan reading or contingency features.

## Run notes
- Written by Claude in the qmp-growth thread on 2026-12-14, outside the agent pipeline, at Sankar's request. Not fact-checked by agent 04; arithmetic checked with Python (Decimal).
- Example image not generated (no Playwright here). Run `scripts/make-images --only us/construction-estimate-template` on the VM and add the image line under step 3.
