# Brief: solar installation estimate template (us)

- Keyword row id: 40 (several rows tie at score 36. Chose row 40 because `us` is the top-priority market and no solar brief exists. Row 30 `ca` contractor quote template is the next tie by file order)
- Market / language / currency: US / en-US / USD
- Search intent: A solar installer or electrician adding PV wants a fill-in estimate to send a homeowner: system size, equipment by model, labor, permit/interconnection, panel upgrade, incentives, payment terms, validity. Needs to know what goes on it without a software account.
- Winning format on the SERP: free template (fillable PDF / editable doc) plus a "what to include" explainer. Many are proposal-software templates (PandaDoc, Qwilr, Proposify).
- Target URL: /us/solar-installation-estimate-template/
- hreflangGroup: none (UK `reonic.com` solar quote guide exists, MCS-specific; do not mix markets)
- Volume: not recorded in keywords.csv (volume_source `estimate`). Not re-queried; `gum` Keyword Planner not run this session. Flag in report.
- Cannibalisation check: `us/electrical-estimate-template`, `us/free-estimate-template`, `us/construction-estimate-template` exist. This page is solar-specific: kW/DC size, production estimate, equipment by model, panel upgrade, interconnection, incentives. Link to generic pages for "what is an estimate".

## Current top results
SERP via WebSearch 2026-12-28 (two queries). Reddit and PAA unreachable. 4 pages read in full.

| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://projul.com/blog/free-solar-installation-estimate-templates/ | Landing page + form (form did not load for the fetch), ~250 words body | Search snippet claims an 8 kW example at about $21,990 (snippet only) | Page text had no line items, no tax/permit/warranty/validity, no FAQ. Example NOT verified. Gated by a form as far as I could tell |
| 2 | https://www.pandadoc.com/templates/quotes/solar-quote/ | Template preview + free-in-app use, ~1.0-1.2k words | Parties, property, system details, cost table, permits/interconnection/net metering, disclaimer, 2 signatures | Sample table items sum to $430 but subtotal shows $230; $23 tax matches no rate; unfilled "(Number of days)" placeholder; typo "Weather"; no payment terms, deposit, warranty, incentives. Needs account to edit |
| 3 | https://templates.platoforms.com/pdf/solar-panel-installation-estimate | Fillable PDF + in-browser editor, ~1.2-1.4k words of template copy, 10-Q FAQ | Energy assessment (kWh, kW, +/-10% variance), equipment table, labor, incentives, gross/net summary, non-binding disclaimer, validity | No sample numbers, no current ITC percentage, page count inconsistent (1 vs 3), account requirement unclear |
| 4 | https://aurorasolar.com/home-solar/blog/solar-101/what-should-a-solar-quote-include | Homeowner checklist blog, ~2.0k words, 5-Q FAQ | Equipment models, installer licence/insurance, timeline, main panel upgrade, permit/interconnection fees, financing, UCC liens, roof damage | Written for buyers, not installers. No incentives, no cost per watt range, no price benchmarks. Vendor (quote marketplace), undisclosed bias. Cites $1,500-$4,000+ panel upgrade, vendor figure, not a fact for us |
| 5 | pandadoc.com/templates/proposals/solar-panel-installation-proposal/, qwilr.com/templates/solar-installation-proposal-template/, proposify.com/proposal-templates/solar-proposal-template, template.net/editable/302750/solar-panel-installation-contractor-estimate, greenlancer.com/post/include-in-solar-panel-proposal, solargraf.com/things-include-solar-proposal/ | Proposal-software templates / guides | Snippets only: GreenLancer structure (project info, PV system, production estimate, pricing, financing, incentives, timeline, warranties, exclusions, next steps); "scope must match the plan set" | NOT READ. TODO next run |

SERP pattern: proposal-software and sales-deck templates; the one with example numbers (PandaDoc) does not add up. None shows a worked residential estimate whose totals add up, none has a $/W check, none handles the federal credit ending for homeowners, none covers sales tax on solar by state.

## Real questions (exact wording)
No Reddit thread loaded. `site:reddit.com` returned articles only. Items below are from competitor FAQs/headings and forum titles. NOT user quotes except where marked "title". Writer: use as FAQ prompts, do not present as user quotes.

| Question | Where | URL |
|---|---|---|
| What should a solar quote include? | Aurora FAQ | https://aurorasolar.com/home-solar/blog/solar-101/what-should-a-solar-quote-include |
| What is a main panel upgrade, and do I need one? | Aurora FAQ | same |
| What is a UCC filing on a solar system? | Aurora FAQ | same |
| How do I compare solar quotes from different companies? | Aurora FAQ | same |
| Is this estimate template legally binding? | PlatoForms FAQ | https://templates.platoforms.com/pdf/solar-panel-installation-estimate |
| How long should a solar installation estimate remain valid? | PlatoForms FAQ | same |
| How should I calculate the incentives and rebates section? | PlatoForms FAQ | same |
| Can I use this template for both residential and commercial solar projects? | PlatoForms / PandaDoc FAQ | same / https://www.pandadoc.com/templates/quotes/solar-quote/ |
| is this a reasonable solar bid and other questions | Green Building Advisor forum, thread title | https://greenbuildingadvisor.com/question/is-this-a-reasonable-solar-bid-and-other-questions |
| Why did my solar costs increase after a site visit? | EnergySage article title | https://www.energysage.com/solar/solar-cost-increase-after-site-visit/ |

Gap for report: no real installer wording. Ask Sankar for r/solar / r/electricians thread titles, or rerun with Reddit access.

## Pain points from reviews/threads
None collected. No Play review mining this run and no Reddit access. Nothing fabricated. SERP themes only (not quotes): panel upgrade appears as a surprise after signing; price rises after the site visit; quote total not comparable across system sizes (hence $/W); scope not matching the plan set.

## Verified facts (primary sources only)
| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| Federal residential clean energy credit (25D) not allowed for expenditures after 12/31/2025; expenditure counts when installation is completed, not when paid | https://www.irs.gov/newsroom/faqs-for-modification-of-sections-25c-25d-25e-30c-30d-45l-45w-and-179d-under-public-law-119-21-139-stat-72-july-4-2025-commonly-known-as-the-one-big-beautiful-bill-obbb | "The credit will not be allowed for any expenditures made after December 31, 2025." and "an expenditure with respect to an item is treated as made when the original installation of the item is completed. If installation is completed after December 31, 2025, the expenditure will be treated as made after December 31, 2025, which will prevent the taxpayer from claiming the section 25D credit." | 2026-12-28 (scripts/fetch-doc) | VERIFIED. Consequence for the template: a homeowner estimate must NOT show a 30% federal credit line for residential owner-purchased systems installed in 2026. Many competitor templates still carry that line. Writer: state this plainly, link IRS, and tell the reader to check which incentives apply to their customer (leases/commercial are different) |
| Business/commercial solar credits (48E etc.) and leased/PPA systems after OBBB | irs.gov | - | - | UNVERIFIED (not read). Exclude, or fetch before use |
| NY: sale and installation of residential solar energy systems equipment exempt from 4% state and 3/8% MCTD sales tax; local exemption varies | https://www.tax.ny.gov/pubs_and_bulls/tg_bulletins/st/solar_energy_equipment.htm | "The sale and installation of residential solar energy systems equipment is exempt from: the 4% New York State sales and use tax, and the 3/8% sales and use tax imposed in the Metropolitan Commuter Transportation District (MCTD). Residential solar energy systems equipment may also be exempt from local sales tax, depending on the taxing jurisdiction." | 2026-12-28 | VERIFIED, NY only. Use as a state example; the NY rate wording may change, set `review_by` |
| WA: exemption covers up to 100 kW AC; buyer pays tax then applies to DOR for a refund for larger categories | https://dor.wa.gov/forms-publications/publications-subject/tax-topics/clean-energy-renewable-energy-equipment | "In both categories, the buyer must pay sales tax to the contractor, and then apply for a refund directly from the Department of Revenue." (applies to the over-100 kW categories) | 2026-12-28 | PARTIAL. Page read via grep only; the sub-100 kW rule and 2029 end date are from a search summary. Re-read fully before using; or use NY only |
| Other states' tax treatment of solar | state DORs | - | - | UNVERIFIED. Say "varies by state; check your department of revenue" |
| FTC Cooling-Off Rule: in-home sales over $25 need a 3-business-day right-to-cancel disclosure | https://www.ftc.gov/legal-library/browse/rules/cooling-period-sales-made-home-or-other-locations | "...unfair and deceptive for sellers engaged in 'door-to-door' sales valued at more than $25 to fail to provide consumers with disclosures regarding their right to cancel the sales contract within three business days of the transaction." | 2026-12-15 (prior roofing brief, not re-fetched) | VERIFIED (rule summary). Writer reads the rule text on exclusions (sales at seller's place of business, etc.) before elaborating. Door-to-door solar sales are common, so this is relevant |
| Main panel upgrade cost, cost per watt ranges ($3-$5/W), warranties (25 yr panel, 10-12 yr inverter), 2-4 month timeline | vendor / marketplace blogs only | - | - | UNVERIFIED as fact. Not for use as numbers. Use only hypothetical example prices, labelled illustrative |
| Interconnection / net metering rules | utility / state PUC | - | - | UNVERIFIED. State PUCs and utilities are not on the allowlist. Say "your utility sets its own interconnection requirements" without detail, or omit |
| Electrical code (NEC 690, 705), licensing | nfpa.org / state boards | - | - | UNVERIFIED (nfpa.org not allowlisted). Licence rules vary: "check your state licensing board" |
| Quote validity 15-30 days, deposit %, markup % | vendors | - | - | UNVERIFIED; labelled examples only |
| Estimate is/is not binding | vendors conflict | - | - | UNVERIFIED; omit or "ask a lawyer" |

## Our angle (why ours will be the best answer)
- Worked example (fictional, labelled illustrative; recompute twice): 8.0 kW DC residential roof system, e.g. 20 modules x 400 W = 8,000 W. Lines: modules (qty x unit), inverter or microinverters, racking/rails, wire/conduit/disconnects/breakers, monitoring, labor (crew hours x rate; licensed electrician hours separate), permit and interconnection fees as pass-through, optional main panel upgrade as a separate line, subtotal, tax (NY-style exempt example; and a labelled hypothetical taxable example), total, $/W check (total / 8,000 W) so the reader can compare bids by size, deposit and milestone payments (labelled example), validity. A check line proving totals add. Show incentives line = $0 federal credit for homeowner-owned systems installed in 2026, with the IRS rule, and a "state/utility incentive: enter only if confirmed" blank.
- Asset: no-gate CSV with working formulas (system size from module count x watts, $/W, subtotal/tax/total, milestone payments) under `site/public/templates/us/` so `template_download` fires. "Before you send" checklist: model numbers, DC kW, estimated annual kWh with the assumptions stated, panel upgrade in or out, permit/interconnection in or out, roof condition/repair exclusion, warranties by component, timeline, exclusions, validity, signature, 3-day cancellation notice for in-home sales. Small "Made with Quotation Maker Pro" footer. Link `/tools/quote-maker/` once.
- Differentiators: totals that add (PandaDoc's don't), $/W cross-check, the 2026 credit change (competitor templates still show an incentives line without saying it ended for homeowners), tax on solar varies by state with NY as a sourced example, no gate.
- First-hand detail from Sankar (electrical/substation engineer; strongest fit of any US page): `data/experience-notes.md` is empty, so none used. Place markers: `<!-- SANKAR: add 1-2 lines of field experience about main panel / service capacity checks before quoting PV -->`, `<!-- SANKAR: add 1-2 lines on wire, conduit, disconnects and labor that get missed in a PV quote -->`, `<!-- SANKAR: add 1-2 lines on inspection and utility sign-off delays -->`. Do not invent.

## Outline
- H1 Solar installation estimate template (free download); writer's wording, no banned words
  - Short answer + download. answers: Q "What should a solar quote include?", asset
- H2 What goes on a solar installation estimate (checklist table)
  - answers: Aurora / PlatoForms questions; SERP gaps
- H2 Worked example: 8 kW residential system (full table with totals)
  - answers: "is this a reasonable solar bid"; $/W check
- H2 Compare bids by price per watt (formula, example, caution: rule of thumb, no benchmarks stated)
- H2 Incentives line: what changed for 2026 (IRS fact #1)
  - answers: "How should I calculate the incentives and rebates section?"
- H2 Sales tax on solar installs (fact #3, NY example; "varies by state")
- H2 Main panel upgrade and other items that change the price after the site visit (Sankar marker)
  - answers: "What is a main panel upgrade, and do I need one?", "Why did my solar costs increase after a site visit?"
- H2 Payment terms, validity and cancellation notice (labelled examples; FTC fact)
  - answers: "How long should an estimate remain valid?", "Is this estimate legally binding?" (answer: depends; check state / lawyer)
- H2 Before you send: checklist
- H2 FAQ (>=5 questions from the table above)
- Single CTA block after value (waitlist variant until PACKAGE_ID is set). End with the tax disclaimer line. Last reviewed + `review_by` (<=6 months; rate/law based)

## Internal links
- Out: `/us/`, `/us/electrical-estimate-template/`, `/us/free-estimate-template/`, `/us/construction-estimate-template/`, `/us/construction-bid-proposal-template/`, `/tools/quote-maker/` (once), `/templates/`
- In (existing pages that should link here): `/us/electrical-estimate-template/`, `/us/free-estimate-template/`, `/us/construction-estimate-template/`, `/templates/`

## Product fit (where QMP genuinely helps the reader next)
Installers who send several estimates a week and retype equipment lines, tax and totals. QMP (per `data/product-facts.md`): saves clients and items, handles tax-inclusive/exclusive pricing, discounts and other charges, exports PDF with logo and signature, works offline. Do not claim solar-specific features (no production calculator, no $/W field). Free plan: 5 documents a month. Use waitlist CTA until `<PACKAGE_ID>` is filled.

## Open items for the writer / report
- Re-read WA DOR page fully or drop WA.
- Read the six unread SERP results.
- Volume unconfirmed.
- Reddit / real installer wording missing.
