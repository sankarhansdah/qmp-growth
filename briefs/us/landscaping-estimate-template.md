# Brief: landscaping estimate template (us)

- Keyword row id: 39 (highest score among `backlog` rows is 36, a tie across ~20 rows; picked the one with measured volume: 590/mo vs painting 320. Other score-36 rows have no volume data)
- Market / language / currency: US / en-US / USD
- Search intent: A landscaper or lawn-care owner wants a fill-in estimate for a job (install, refresh, hardscape, or recurring maintenance) to send today, and wants to know what to put on it: measurements, plant and mulch quantities, labor, equipment, disposal, exclusions, plant warranty, tax, deposit, validity, signature.
- Winning format on the SERP: free template download (PDF/Excel/Word) plus a "what to include" explainer. No result shows a filled-in landscaping estimate with numbers that add up.
- Target URL: /us/landscaping-estimate-template/
- hreflangGroup: none
- Volume: landscaping estimate template 590/mo (KD 18), Semrush US 2026-12-09 (from keywords.csv, not re-queried). Secondary: lawn care quote template, landscaping bid template.
- Cannibalisation check: `us/free-estimate-template`, `us/construction-estimate-template`, `us/construction-bid-proposal-template`, `us/roofing-estimate-template`, `us/hvac-estimate-template`, `us/electrical-estimate-template` exist. This page is landscaping-specific: area-based line items (beds, turf, hardscape), mulch/soil cubic yards, plants and plant warranty, maintenance contracts vs one-off installs, and the state-by-state sales tax split. Do not re-explain "what is an estimate"; link to the generic page.

## Current top results
SERP via WebSearch 2026-12-17. Word counts are fetch-tool estimates. Reddit and PAA unreachable. 6 pages read in full.

| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://pro.houzz.com/pro-learn/blog/landscape-estimate-template | Blog + Word/Excel/PDF template (gating not stated on page), ~2k words, reviewed 2026-05-20 | Estimate vs quote vs bid vs proposal, cost factors, required/optional items, 7-step process, fixed/variable/profit costs | No dollar figures anywhere (says the template has a completed example but the page has none). No tax, deposit/payment schedule, plant warranty, permits, change orders. Markup step has no formula |
| 2 | https://getjobber.com/free-tools/estimate-template/landscaping/ | Landing page, PDF + Excel direct download (no gate), ~1.3-1.5k words, 10-Q FAQ | What to include, best practices, estimate vs quote vs bid vs invoice, software comparison | No worked example. Tax "calculated automatically in the software", no rates. Deposit mentioned, no guidance. No plant warranty or exclusion wording. FAQ is product-led |
| 3 | https://www.youraspire.com/templates/landscaping/estimate | Gated article (download form asks revenue band, industry), ~2k words, vendor | Spreadsheet vs software, contract vs work order, one $12,000/yr mowing example ($1,000/mo) | Template itself is gated. No FAQ, no real estimate content, no tax, no rates. Product pitch |
| 4 | https://www.housecallpro.com/resources/how-to-bid-landscaping-jobs/ | Blog, ~2.5k words | 7 steps, formula (materials + labor + equipment + overhead + profit), follow-up cadence | No numbers. "Small contingency" with no %. Square-footage method omitted. Unsourced IBISWorld/vendor stats. No template |
| 5 | https://www.freshbooks.com/hub/estimates/estimate-landscaping-jobs | Blog, ~1.1-1.2k words | 7 steps, markup 15-20% residential / 10-15% commercial (secondhand), labor $45-75/hr | Internally inconsistent: quarter-acre $10,000 average = ~$0.92/sq ft vs stated $5-20/sq ft; median wage $6.55 below stated low end $11.62. Sales tax one sentence. No contract/deposit/change-order guidance |
| 6 | https://www.jotform.com/table-templates/standalone/landscape-estimate-template | Online table template | Fields: work ID, description, landscaper, unit cost, hours | No totals, no tax, no FAQ, no terms |
| 7 | skynova.com/template/estimate/landscape, template.net/estimate/landscaping, monday.com/blog/construction/landscaping-estimate-template/, invoicefly.com/academy/landscaping-estimate/ | Template pages | Snippets only; monday notes an area-based layout (by area, not materials/labor) | NOT READ. TODO next run |

SERP pattern: vendor pages; one gated; none has a worked example whose numbers add up; none covers sales tax by state or how contract structure changes it; none shows plant-warranty or exclusion wording. The area-based layout (monday) is a useful idea: clients choose which areas to do.

## Real questions (exact wording)
Reddit and PAA unreachable (`site:reddit.com` returned only vendor pages). Items below are from competitor FAQs/headings and a forum thread title. NOT verified user quotes; writer: use as FAQ prompts, do not present as user quotes.

| Question | Where | URL |
|---|---|---|
| What should an estimate include? | Jobber FAQ | https://getjobber.com/free-tools/estimate-template/landscaping/ |
| How do I estimate the cost of a job? | Jobber FAQ | same |
| What's the difference between quotes and estimates? | Jobber FAQ | same |
| What makes a bid different from an estimate? | Jobber FAQ | same |
| What's the difference between an estimate and an invoice? | Jobber FAQ | same |
| How long does an estimate take to make? | Jobber FAQ | same |
| How Much Does a Landscaper Charge Per Hour? | FreshBooks heading | https://www.freshbooks.com/hub/estimates/estimate-landscaping-jobs |
| How Much Does Landscaping Cost Per Square Foot? | FreshBooks heading | same |
| What to charge for landscaping job | Jobber Community thread title | https://community.getjobber.com/discussions/green-and-exterior-services/what-to-charge-for-landscaping-job/5791 |
| Pricing advice / client management tips for new landscaper | Jobber Community thread title | https://community.getjobber.com/discussions/finances-forum/pricing-advice--client-management-tips-for-new-landscaper/4904 |
| What are the drawbacks to using downloadable landscaping estimate forms? | Aspire heading | https://www.youraspire.com/templates/landscaping/estimate |

Gap for report: no real user wording from Reddit. Ask Sankar to paste r/lawncare / r/landscaping thread titles, or rerun with Reddit access. The mulch question (how many yards do I need) and the sales tax on materials question are themes from search summaries, not verified quotes.

## Pain points from reviews/threads
None collected. Play Store review mining for landscaping apps found only iScape (design app, reviews cite paywalls/trials; not read) and a removed app (Landscape Pro Estimator, delisted 2025-12-08). Nothing fabricated. SERP themes only (not quotes): gated downloads, no worked numbers, product pitches.

## Verified facts (primary sources only)
| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| TX: landscaping and lawn care are generally taxable; designers and architects are not | https://www.comptroller.texas.gov/taxes/publications/94-112.php (Pub. 94-112, 03/2022) | "If you do landscaping or lawn or plant care, you should be collecting sales and use taxes." and "The professional services of landscape designers and architects are not subject to sales and use tax." | 2026-12-17 (WebFetch, paraphrased by fetch model) | VERIFIED via fetch summary. Re-read the page with `scripts/fetch-doc ... --grep` at write time to confirm exact quotes |
| TX: separated vs lump-sum contract on residential repair/remodel (labor not taxable; tax on materials only when separated) | https://comptroller.texas.gov/taxes/publications/94-116.php | "The construction labor charge is not taxable." and "Under a lump-sum contract ... You don't charge your customer tax." (from prior roofing brief, read 2026-12-15) | 2026-12-15 | VERIFIED for 94-116 (remodel). For landscaping specifically use 94-112, and do not merge the two. Fetch summary of 94-112 says "the contractor collects sales tax from the customer on the charges for materials but not for labor" for separated contracts; confirm context (residential vs nonresidential: "Nonresidential real property repair or remodeling is a taxable service") |
| NY: maintaining/servicing/repairing real property taxable; capital improvement not charged to customer; repair job charges tax on materials AND labor | https://tax.ny.gov/pubs_and_bulls/tg_bulletins/st/landscapers.htm | "When landscaping work qualifies as a capital improvement, the customer should not be charged sales tax." and "a landscaper must charge tax to the customer on both materials and labor for the job." | 2026-12-17 (WebFetch) | VERIFIED via fetch summary. The bulletin has an example ($155 materials + $150 labor = $305 at 8%): do not reuse its figures; confirm quotes by re-reading |
| IA: landscaping, lawn care, tree trimming/removal subject to sales tax; lump-sum taxed on entire gross receipts; tax paid to supplier does not reduce tax charged to customer | https://revenue.iowa.gov/taxes/tax-guidance/sales-use-excise-tax/landscaping-lawn-care-snow-removal-tree-services | "Landscaping, lawn care, and tree trimming and removal services are subject to Iowa sales and use tax." and "the entire gross receipts are subject to tax." | 2026-12-17 (WebFetch) | VERIFIED via fetch summary. Use as the "strictest" contrast to TX/NY |
| States differ; some tax the whole job, some only materials, some exempt maintenance (MA) | NJ, MA, KS, NE, WI, MO pages appeared in search | - | 2026-12-17 | NOT READ. Only TX, NY, IA read. Writer: say "three states, three answers; check your state revenue department", do not generalise |
| FTC Cooling-Off Rule: in-home sales over $25 need 3-business-day right-to-cancel notice | https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations | see roofing brief | 2026-12-15 | VERIFIED (rule summary) but relevance to landscaping unconfirmed (many landscape jobs are signed at the customer's home). Read the rule text on exclusions first, or omit |
| CA: down payment cap $1,000 or 10%, whichever less, on home improvement contracts; written contract at $500+ | https://www.cslb.ca.gov/Resources/Consumer%20Education/NailingDownHomeImprContracts.pdf | see roofing brief | 2026-12-15 | VERIFIED for CA home improvement, but whether landscaping falls under the CSLB definition is NOT checked (C-27 landscape contractor licence exists; unread). Omit unless verified |
| Contractor licensing for landscaping by state | - | - | - | UNVERIFIED: say "check your state licensing board" |
| Mulch/soil: cubic yards = area (sq ft) x depth (ft) / 27; 1 cu yd covers 324 sq ft at 1 in | arithmetic (27 cu ft per cu yd; 27 x 12 = 324) | - | - | Arithmetic, writer shows the formula and recomputes. Round up to a whole yard (practice) |
| Markup vs margin: price = cost / (1 - margin); 20% margin on $9,800 costs -> $12,250 | arithmetic | - | - | Arithmetic. 30% margin = 42.9% markup |
| Overhead >= 20% of sales; markup 15-20% residential; labor $45-75/hr; $5-20 per sq ft; $50-100/hr maintenance; 50% non-refundable deposit; plant warranties 6 months / 1 year | vendor blogs, Thumbtack listings, unnamed surveys | - | - | UNVERIFIED as fact; vendor data with internal inconsistencies. Do not state as benchmarks. Use only labelled example numbers |
| Plant warranty terms, deposit %, validity period (30 days), contingency % | vendors | - | - | Practice, not law. Present as "decide and write down", labelled |
| Federal/state pesticide/fertiliser applicator licence rules | - | - | - | Not researched; exclude, propose as separate page |
| Sales tax rates | none | - | - | Labelled hypothetical rate only (use a round 6%, say so) |

## Our angle (why ours will be the best answer)
- Worked example (fictional, labelled illustrative; recompute twice before publish):
  - Front-yard refresh, area-based lines (client can drop an area): Bed A mulch 1,200 sq ft at 3 in = 1,200 x 0.25 = 300 cu ft / 27 = 11.11 cu yd, order 12. Sod 800 sq ft (sold by sq ft or pallet; labelled). Shrubs/perennials by count with unit cost, edging by linear foot, soil amendment, haul-away/disposal, equipment day rate, labor (crew hours x rate), subtotal cost, margin line using price = cost / (1 - margin), then tax.
  - Tax shown three ways with the same job and a hypothetical 6% rate: (1) separated pricing, tax on materials only (TX-style residential); (2) tax on materials and labor (NY repair/maintenance); (3) lump-sum with tax on the whole amount (IA). Make clear which states do which only as cited, and that the reader's state may differ. Include a check line proving totals.
  - A second small example: recurring maintenance (monthly fee = visits x per-visit price, mirrors the $1,000/mo idea but with our numbers), plus a one-off spring cleanup line.
  - Margin vs markup table.
- Asset: no-gate CSV with working formulas under `site/public/templates/us/` (area/mulch calculator tab, install estimate, maintenance contract, tax scenario selector) so `template_download` fires. "Before you send" checklist: scope by area, exclusions (irrigation repair, utilities location, soil problems, drainage), plant substitutions and availability, plant warranty wording, disposal, access/equipment, permits, change-order rule, deposit, validity, signature. Small "Made with Quotation Maker Pro" footer. Link `/tools/quote-maker/` once.
- Differentiators: sums that add up (FreshBooks figures contradict themselves; Houzz and Housecall Pro give none), mulch yards formula, area-based options, tax split cited to three state .gov pages, plant warranty and exclusion wording that no competitor gives, no gate (Aspire is gated).
- First-hand detail from Sankar: landscaping is outside his field and `data/experience-notes.md` has no entries. Optional marker only: `<!-- SANKAR: add 1-2 lines on electrical items a landscape job touches (low-voltage lighting transformers, outdoor receptacles, irrigation controller power, buried cable depth/locating before digging) -->`. Do not invent.

## Outline
- H1 Landscaping estimate template (free download); writer's wording, no banned words
  - Short answer + download buttons
- H2 What goes on a landscaping estimate (checklist table)
  - answers: What should an estimate include? What makes a bid different?
- H2 Measure and convert quantities (area, mulch cubic yards, sod, edging)
  - answers: How do I estimate the cost of a job? How much does landscaping cost per sq ft? (answer: it depends; show the method, no benchmark)
- H2 Filled-in example with real numbers
  - H3 Front-yard refresh, priced by area
  - H3 Maintenance contract (monthly fee)
  - H3 Plant warranty and exclusions: wording to write down
- H2 Sales tax on landscaping: same job, three states (TX, NY, IA facts; hypothetical 6%)
- H2 Pricing the job: margin vs markup; hourly vs per-job
  - answers: How much does a landscaper charge per hour? (method, not a number); what to charge for a job
- H2 Deposits, validity and change orders (practice, flagged)
- H2 Estimate vs quote vs bid vs invoice (short, link to generic page)
  - answers: the four difference questions
- H2 Using the file in Excel, Sheets or Word
- H2 FAQ (from the questions table)
- One CTA block after value (waitlist variant until package ID is set)
- Closing: "This is general information, not tax advice. Check with a tax professional for your situation."
- "Last reviewed: 2026-12-17"; `review_by` no later than 2027-06-17 (tax-rule page).

## Internal links
- Out: `/us/free-estimate-template/`, `/us/construction-estimate-template/`, `/us/construction-bid-proposal-template/`, `/us/roofing-estimate-template/`, `/us/hvac-estimate-template/`, `/tools/quote-maker/` (once), `/templates/`, `/us/`. Optional `/us/electrical-estimate-template/` if the Sankar marker is used.
- In: `/us/free-estimate-template/`, `/us/construction-estimate-template/`, `/us/construction-bid-proposal-template/`, `/templates/`, `/us/`. Add `us/landscaping-estimate-template` to `data/link-map.json` at write time.

## Product fit
Retyping business and customer details per estimate; hand-added totals and tax; logo + signature on a PDF; sharing by WhatsApp/email; works offline in a customer's yard; saved clients and items (plants, mulch, labor lines); discounts and other charges; tax-inclusive/exclusive; free plan 5 documents/month (all in `data/product-facts.md`). Waitlist CTA until package ID is set. Do not claim: landscape-specific templates, measurement or area/yard calculation, e-signature acceptance, per-state tax automation, scheduling, maintenance-contract recurring billing.

## Run notes / tool failures
- Reddit and PAA unreachable; no real user quotes; Play review mining found nothing usable.
- 6 SERP pages read in full; others snippet-only. Volume taken from keywords.csv.
- Tax facts from fetch-tool summaries, not full text: re-verify exact quotes with `scripts/fetch-doc` at write time. Only TX, NY, IA read.
- Not researched: state landscape contractor licensing, pesticide applicator rules, insurance, FTC cooling-off applicability to landscaping.
