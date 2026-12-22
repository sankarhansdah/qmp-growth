# Brief: cleaning estimate template (us)

- Keyword row id: 59 (highest `backlog` score is 36, a tie across ~20 rows. Picked 59 as the first US row with measured volume not yet briefed; solar (40) is next)
- Market / language / currency: US / en-US / USD
- Search intent: A house cleaner, maid-service owner or small commercial cleaner wants a fill-in estimate to send after a walk-through, and wants to know what goes on it: scope by room, frequency, first-visit vs recurring price, add-ons, exclusions, supplies, access, cancellation, deposit, validity, sales tax.
- Winning format on the SERP: free template download (PDF/Word/Excel) plus a "what to include" explainer. No result shows a filled-in cleaning estimate whose numbers are built up and checked; most show no dollar amounts.
- Target URL: /us/cleaning-estimate-template/
- hreflangGroup: none
- Volume: cleaning estimate template 320/mo (KD 16), Semrush US 2026-12-09 (from keywords.csv, not re-queried). Secondary: cleaning quote template, cleaning bid template.
- Cannibalisation check: `us/free-estimate-template` (generic) and the trade pages (roofing, landscaping, painting, auto repair, hvac, electrical, construction) exist. This page is cleaning-specific: scope by room/task, frequency and first-visit pricing, add-ons, exclusions, supplies, and sales tax on cleaning (varies sharply by state). Do not re-explain "what is an estimate"; link to the generic page.

## Current top results
SERP via WebSearch 2026-12-22. Word counts are fetch-tool estimates. Reddit and PAA unreachable. 4 pages read in full.

| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://getjobber.com/free-tools/estimate-template/cleaning/ | Landing page, PDF + Excel ungated (customizing needs signup), ~1.4-1.6k words, 7-Q FAQ | 7 steps, element checklist (frequency, add-ons, exclusions, validity, T&C, signature) | No dollar amounts, no filled example. Tax "applicable taxes", no rates or jurisdictions. No validity or deposit values. No insurance/licence/cancellation. Product-led |
| 2 | https://www.youraspire.com/templates/cleaning/estimate | Article, ~1.3k words, template behind a lead form (name, email, company, revenue, industry, SMS consent) | Quote vs estimate, why template, how to estimate, commercial factors, mistakes | No numbers, no tax, no FAQ. Gated. Commercial only; a sentence on estimates vs invoices is unclear |
| 3 | https://www.method.me/pricing-guides/house-cleaning-estimate-form/ | Pricing guide, ~3k words, 3-Q FAQ, template gated | Hourly / sq ft / per-room / hybrid pricing, price drivers, 6 steps, formula, quote vs estimate vs proposal | Small examples add up ($50x4=$200; 2,000 sq ft x $0.15=$300; $120+$25+$35+$70=$250) but standard-clean range is inconsistent ($110-$320 vs $150-$300 vs its own $0.10-0.20/sq ft = $200-$400 for the same 2,000 sq ft). "all four rooms (2 bathrooms & 1 living area)" lists three. "Sample quote breakdown" heading has no breakdown. No tax, deposit, cancellation, validity. Rates cite HomeGuide/Angi, undated |
| 4 | https://tofu.com/free-templates/cleaning-estimate-templates | Landing page, 3 PDF templates ungated, ~1.2k words, 4-Q FAQ | 8 core fields + 5 cleaning fields, 8 steps, 7 mistakes | Only sample: $280 + 8% tax, $45 per bathroom. No build-up. Tax "if required in your area". Validity 14-30 days and deposit 25-50% given as advice, unsourced. No date or author. Testimonials vendor-run (do not copy) |
| 5 | freshbooks.com/estimate-templates/cleaning and /commercial-cleaning, freshbooks.com/hub/pages/estimate-house-cleaning-jobs, template.net, jotform, skynova, bookipi, housecallpro (commercial pricing), airtasker, simplybusiness, toplinepro, hubstaff, entrepreneur | Mixed | Snippets only | NOT READ. TODO next run |

SERP pattern: vendor pages; nobody builds a price from labor hours, supplies and overhead to a final figure; nobody shows the same job under different state tax treatments; Aspire gates its template; the few numbers that exist are unsourced rates.

## Real questions (exact wording)
Reddit and PAA unreachable (`site:reddit.com` returned only vendor guides; a forum-style query returned a Texas publication, Care.com, a podcast title and a carpet-cleaning forum thread). Items below are from competitor FAQs and headings plus two titles. NOT verified user quotes; writer: use as FAQ prompts, do not present as user quotes.

| Question | Where | URL |
|---|---|---|
| How do I estimate the cost of a cleaning job? | Jobber FAQ | https://getjobber.com/free-tools/estimate-template/cleaning/ |
| What's the difference between quotes and estimates? | Jobber FAQ | same |
| What's the difference between an estimate and an invoice? | Jobber FAQ | same |
| How long does an estimate take to make? | Jobber FAQ | same |
| How much more should I charge for deep cleaning? | Method FAQ | https://www.method.me/pricing-guides/house-cleaning-estimate-form/ |
| How do I price a first-time clean? | Method FAQ | same |
| How should I charge for biweekly cleaning? | Method FAQ | same |
| Can I use the same template for residential and commercial cleaning jobs? | Tofu FAQ | https://tofu.com/free-templates/cleaning-estimate-templates |
| How long should a free cleaning estimate stay valid? | Tofu FAQ | same |
| Should I charge a deposit before starting a cleaning job? | Tofu FAQ | same |
| Do House Cleaners Charge Sales Tax for Service? Should They? | Podcast episode title (Ask a House Cleaner) | https://askahousecleaner.libsyn.com/do-house-cleaners-charge-sales-tax-for-service-should-they |
| Do You Charge Sales Tax if You Are an Independent Contractor for Residential Cleaning? | Article title (Chron) | https://smallbusiness.chron.com/charge-sales-tax-independent-contractor-residential-cleaning-77028.html |

## Pain points from reviews/threads
None collected. No Play Store review mining attempted: no cleaning-specific app in `data/competitors.md`. Nothing fabricated. SERP themes only (not quotes): no real numbers, gated downloads, product pitches, tax glossed over.

## Verified facts (primary sources only)
Accessed 2026-12-22 via `scripts/fetch-doc`.

| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| Nebraska: building cleaning services, including "home and office cleaning" and "janitorial or maid services", are subject to sales tax; local tax at the rate where the service is performed | https://revenue.nebraska.gov/sites/default/files/doc/info/6-401.pdf | "...the gross receipts (charges) from providing building cleaning and maintenance services are subject to sales tax." and "Local sales tax must be collected at the rate in effect at the location where the building cleaning and maintenance service is provided." (guidance rev. Jan 9, 2013; advisory but binding on the Department until amended) | 2026-12-22 (exact text) | VERIFIED. Guidance is dated 2013: say "Nebraska Department of Revenue guidance (revised 2013)" and tell readers to check for updates |
| Texas: no tax on a self-employed person's traditional household services such as housekeeping, only if they are an employee of the household and not a subcontractor for a third party such as a maid service | https://comptroller.texas.gov/taxes/publications/94-111.php | "There is no tax on the charges of a self-employed person who provides traditional household services such as housekeeping, babysitting, or cooking. For the charges to be exempt from tax, the person must be an employee of the household and not act as a subcontractor for a third party, such as a maid service." | 2026-12-22 (exact text) | VERIFIED for that sentence. Publication title/number not captured; do not say "Texas taxes maid services" unless the page is re-read |
| Texas: pressure washing buildings, sidewalks and parking lots is taxable as building or grounds cleaning | same | "Pressure washing buildings, sidewalks, and parking lots is taxable as building or grounds cleaning (see Rule 3.356, Real Property Services )." | 2026-12-22 | VERIFIED |
| Washington: routine janitorial work is under service and other activities B&O tax, not retail sales tax; anything else ("specialized or non-repetitive cleaning") is subject to retailing B&O and retail sales tax | https://dor.wa.gov/education/industry-guides/janitorial-and-other-cleaning-services/common-janitorial-services | "When you perform 'janitorial services' that are regularly and normally performed by a commercial janitorial business, the income is subject to service and other activities business and occupation (B&O) tax. Retailing B&O and retail sales tax does not apply." and "Anything outside of these services are considered specialized or non-repetitive cleaning services and subject to retailing B&O and retail sales tax." | 2026-12-22 (exact text; example list truncated by fetch) | VERIFIED for those sentences. Do not list which tasks count as janitorial without re-reading the page |
| Other states: FL (nonresidential cleaning), OH (building maintenance and janitorial), DC (janitorial), KS, MO (commercial exempt per matrix), MN | floridarevenue.com (fetch-doc refused: not allowlisted), tax.ohio.gov, otr.cfo.dc.gov, ksrevenue.gov (timed out), dor.mo.gov, revenue.state.mn.us (refused) | search snippets only | 2026-12-22 | NOT READ / UNVERIFIED. Use only NE, TX, WA. Writer: "rules differ by state; check your state department of revenue" |
| Licensing, insurance or bonding for cleaners | - | - | - | UNVERIFIED: say "check your state and city" |
| Rates per hour, room or sq ft; deep-clean uplift; deposit %; validity days | vendor blogs (Method, Tofu, Hubstaff, Aspire, Nextdoor) | - | - | UNVERIFIED as fact. Vendor data, contradictory. Use only as labelled assumptions |
| Margin vs markup: price = cost / (1 - margin) | arithmetic | - | - | Arithmetic |

## Our angle (why ours will be the best answer)
- Worked example (fictional, labelled illustrative; writer recomputes twice). First-time deep clean, 3-bed 2-bath house, two cleaners, 3.5 hr each:
  - Labor: 2 x 3.5 = 7.0 hr x $23/hr loaded crew cost (assumption: wage plus payroll costs) = $161.00.
  - Supplies $12.00, vehicle/travel $10.00 (assumptions). Direct cost = $183.00.
  - Overhead 10% (insurance, software, phone; assumption) = $18.30 -> cost $201.30.
  - Price at 30% margin: 201.30 / 0.70 = $287.57, round to $288. Same job at "30% markup" = 201.30 x 1.30 = $261.69, whose real margin is 23.1% (60.39 / 261.69): the margin vs markup trap.
  - Add-ons priced separately: inside oven $35, inside fridge $25 = $60 -> subtotal $348.
  - Tax with a hypothetical 6% (labelled): not taxed = $348.00; taxed = $348 x 0.06 = $20.88 -> $368.88. Cite NE (taxable, local rate where performed), WA (routine janitorial vs specialized), TX (household employee vs maid-service subcontractor) as examples of why it differs.
  - Recurring: biweekly maintenance visit, 2 cleaners x 2.5 hr = 5.0 hr x $23 = $115; supplies $8, vehicle $10 -> direct $133; overhead 10% = $13.30 -> cost $146.30; at 30% margin = $209.00 per visit. Shows why the first visit costs more than recurring ones.
  - Second small example: commercial office, 3 nights/week, monthly price, labelled assumptions only.
- Asset: no-gate CSV with working formulas under `site/public/templates/us/` (labor/supplies/overhead build-up, margin input, add-on lines, tax toggle) so `template_download` fires. "Before you send" checklist: address and access (keys, alarm, pets, parking), rooms and bathrooms, square footage or hours, first visit vs recurring and frequency, task list per room (included / not included), add-ons (oven, fridge, windows, inside cabinets, laundry), who supplies products and equipment, exclusions (mold, biohazard, heavy debris, high reach), cancellation and lockout policy, deposit, validity, payment method, estimate-vs-final-price note, insurance line, signature. Small "Made with Quotation Maker Pro" footer. Link `/tools/quote-maker/` once.
- Differentiators: a price built up to a figure that adds up (Method's ranges contradict, Tofu gives a total only, Jobber and Aspire give none), margin vs markup on one job, first-visit vs recurring pricing, tax shown as "depends on state" with three cited .gov examples, ungated download (Aspire gated).
- First-hand detail from Sankar: cleaning is outside his field and `data/experience-notes.md` has no entries. No marker; do not invent.

## Outline
- H1 Cleaning estimate template (free download); writer's wording, no banned words
  - Short answer + download buttons
- H2 What goes on a cleaning estimate (checklist table)
  - answers: essential elements; same template for residential and commercial?; estimate vs quote vs invoice (short, link to generic page)
- H2 Build the price: labor hours, supplies, overhead, margin
  - answers: How do I estimate the cost of a cleaning job?; margin vs markup (arithmetic)
- H2 Filled-in example with real numbers
  - H3 First-time deep clean, 3-bed 2-bath
  - H3 Biweekly recurring visit (why the first clean costs more)
  - H3 Small commercial office, monthly
  - answers: How do I price a first-time clean? biweekly? how much more for deep cleaning?
- H2 Scope and exclusions to write down (room task list, add-ons, what you will not clean)
- H2 Sales tax on cleaning: same job, different states (NE, TX, WA; hypothetical 6%)
  - answers: Do cleaners charge sales tax?; independent contractor vs employee; facts NE, TX, WA
- H2 Deposits, validity, cancellation (practice, labelled; no sourced numbers)
  - answers: deposit? how long valid?
- H2 Using the file in Excel, Sheets or Word
- H2 FAQ (from the questions table)
- One CTA block after value (waitlist variant until package ID is set)
- Closing: "This is general information, not tax advice. Check with a tax professional for your situation."
- "Last reviewed: 2026-12-22"; `review_by` no later than 2027-06-22 (tax-rule page).

## Internal links
- Out: `/us/free-estimate-template/`, `/us/painting-estimate-template/`, `/us/landscaping-estimate-template/`, `/us/construction-estimate-template/`, `/us/roofing-estimate-template/`, `/us/hvac-estimate-template/`, `/tools/quote-maker/` (once), `/templates/`, `/us/`.
- In: `/us/free-estimate-template/`, `/us/painting-estimate-template/`, `/us/landscaping-estimate-template/`, `/templates/`, `/us/`. Add `us/cleaning-estimate-template` to `data/link-map.json` at write time.

## Product fit
Retyping business and client details per estimate; hand-added totals and tax; logo + signature on a PDF; sharing by WhatsApp/email; works offline at the walk-through; saved clients and items (room tasks, add-ons); discounts and other charges; tax-inclusive/exclusive; free plan 5 documents/month (all in `data/product-facts.md`). Waitlist CTA until package ID is set. Do not claim: recurring-booking scheduling, reminders, e-signature acceptance, per-state tax automation, cleaning-specific templates.

## Run notes / tool failures
- Reddit and PAA unreachable; no real user quotes; no review mining.
- 4 SERP pages read in full; others snippet-only.
- fetch-doc refused floridarevenue.com and revenue.state.mn.us (not allowlisted); ksrevenue.gov timed out; two guessed Texas URLs 404. Suggest Sankar decide whether to allowlist those state hosts; otherwise NE/TX/WA only.
- WA fetch truncated the list of routine janitorial examples.
- Volume from keywords.csv.
