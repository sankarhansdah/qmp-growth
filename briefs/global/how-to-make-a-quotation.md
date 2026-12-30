# Brief (REFRESH): how to make a quotation (global)

- Keyword row id: 50
- Mode: refresh of `site/src/content/articles/global/how-to-make-a-quotation.md` (published 2026-12-01)
- Market / language / currency: global / en / "$" as a plain symbol, generic "Tax" line, no country tax rules. Neutral spelling.
- Why refreshing: GSC 2026-12-28 shows "Crawled - currently not indexed" since 2026-12-01 (27 days), zero impressions. Google saw the page and chose not to index it.
- Search intent: someone who has to send a quotation soon and wants to know what goes in it, how to price it, and to see one finished.
- Winning format on the SERP: step-by-step guide (3 to 9 steps) with a "what to include" list. Few have a complete worked example or a real downloadable file.
- Target URL: /how-to-make-a-quotation/
- hreflangGroup: none.
- Cannibalisation: /quotation-template/ is the template-first page. This page stays the process page (steps, pricing, example). Do not duplicate its per-field guide.

## Diagnosis of the current page (read in full)
Strengths: 10-part checklist, 7 steps, filled example with arithmetic, markup vs margin formula, CSV template, Excel formulas.
Likely reasons for non-indexing (inference, not confirmed by Google):
1. Same intent and structure as 10+ SERP pages, new site, and almost no internal links in (link-map: only `/` and `/tools/quote-maker/`).
2. Pricing is thin: cost build-up (labour, materials, overhead, contingency) is one bullet with no numbers.
3. The example shows sell prices only. The page never shows how $65/hr or $28/unit came from cost.
4. Nothing on "scope unknown" quotes, a common freelancer problem.
5. Validity, acceptance, changes after sending: one line each. FAQ is 5 short answers.
6. No CTA block at all (CLAUDE.md wants exactly one, after the value).
7. Dates are 2026-12-01; the refresh sets updated/lastReviewed to the run date.

## Current top results
Fetched fully: Zoom/Bonsai, KVK. Jotform and ClearTax returned HTTP 410 (not read). The rest are search titles/snippets only.
| # | URL | Format | Covers | Misses / wrong / outdated |
|---|---|---|---|---|
| 1 | https://www.jotform.com/blog/how-to-make-a-quotation | 5-step guide (not read, 410) | customer and own contact info, quote number, terms (snippet) | not read |
| 2 | https://docusign.com/blog/how-to-write-quote | Guide (snippet only) | not read | not read |
| 3 | https://business.gov.nl/finance-and-taxes/cashflow/step-by-step-plan-for-making-a-quotation/ | Government step plan (snippet) | customer details, date, number, activity summary, price, validity, prepayment | Dutch framing; not read |
| 4 | https://www.kvk.nl/en/marketing/making-a-winning-quotation-9-tips/ | 9 tips, ~850-900 words, edited 2026-10-06 | scope questions, discount caution, T&Cs, split into activities, contact after sending; 3 FAQs | No example, no template, no pricing method, no discount numbers, no follow-up timing, Netherlands framing |
| 5 | https://www.zoom.com/en/blog/how-to-make-a-quote-for-a-job/ | 8 steps, ~2,300 words, updated 2026-09-22 | scope, labour, materials, overhead, markup, itemise, terms, validity, follow-up; 5 FAQs | Partial example (3 lines, no total, no markup %); figures inconsistent between sections ($910 labour vs $2,400 rewiring); no file (behind trial); no tax; vendor pitch in 3 of 5 FAQs |
| 6 | https://www.fool.com/the-blueprint/prepare-quotation/ | 5-step guide (snippet) | not read | not read |
| 7 | https://cleartax.in/s/how-to-make-quotation | India guide (410) | not read | India-framed |
| 8 | https://www.odoo.com/blog/business-hacks-1/whats-a-quotation-how-to-create-one-in-a-few-clicks-1734 | Software walkthrough (snippet) | not read | product-led |
| 9 | https://productive.io/blog/how-to-make-a-quote/ | 3 steps (snippet) | not read | product-led |
| 10 | https://www.ionos.com/digitalguide/startup/grow-your-business/writing-a-quote-tips-for-creating-a-quote/ | Guide (snippet) | tips | not read |

Pattern: the SERP is mostly software-vendor blogs with thin or inconsistent examples. A complete example that runs from cost through margin, discount, tax, total and deposit, with consistent numbers and a free file, is still a gap. Our page has half of it.

## Real questions (exact wording)
Reddit and PAA were unreachable (`site:reddit.com` returned no Reddit results). These are FAQ headings and thread titles, NOT verbatim user posts. The writer must not present them as user quotes.

| Question | Where | URL |
|---|---|---|
| What should a price quotation include? | KVK FAQ heading | https://www.kvk.nl/en/marketing/making-a-winning-quotation-9-tips/ |
| From when is a price quotation binding? | KVK FAQ heading | same |
| How long is a price quotation valid for? | KVK FAQ heading | same |
| What should a job quote include? | Bonsai FAQ heading | https://www.zoom.com/en/blog/how-to-make-a-quote-for-a-job/ |
| How do you calculate a fair price for a job quote? | Bonsai FAQ heading | same |
| What's the difference between a quote and an estimate? | Bonsai FAQ heading | same |
| How long should a job quote stay valid? | Bonsai FAQ heading | same |
| How to send quotation or RFQ to customer | PandaDoc Ask thread title | https://www.pandadoc.com/ask/how-to-send-quotation-or-rfq-to-customer/ |
| How do I provide a fixed price quote for a job? | Upwork community thread title | https://community.upwork.com/t5/Freelancers/How-do-I-provide-a-fixed-price-quote-for-a-job/m-p/900076 |
| How do you handle vague fixed-price job requests? | Upwork community thread title | https://community.upwork.com/t5/Freelancers/How-Do-You-Handle-Vague-Fixed-Price-Job-Requests/m-p/781042 |
| Is a quote a contract? | Result title (Jobber) | https://getjobber.com/academy/is-a-quote-a-contract/ |

11 question forms, 0 verbatim user posts. Sankar could paste r/smallbusiness or r/freelance threads to improve this.

## Pain points from reviews/threads
Play Store review mining was not possible with the tools; nothing fabricated. Seen in thread snippets (paraphrase, gap analysis only): freelancers quoting hourly on a fixed-price job and overrunning; clients posting a "placeholder" budget and asking for a price. No quotes retrieved.

## Verified facts (primary sources only)
The page should make no tax, law or threshold claims. The allowlist has no source for global quote-validity or "binding" rules.
| Claim | Source URL | Proof sentence | Accessed | Status |
|---|---|---|---|---|
| A quote is / becomes legally binding | none on allowlist (only law-firm and vendor blogs found) | n/a | 2026-12-30 | UNVERIFIED: exclude. Say only that rules differ by country and to check local law |
| 30 days is a normal validity period | none primary (vendor blogs) | n/a | 2026-12-30 | UNVERIFIED as fact. Keep the existing hedged "many businesses use" as practical advice only, or drop; do not cite blogs |
| Price = Cost / (1 - Margin); 25% markup on $1,000 gives $1,250 and a 20% margin | arithmetic | n/a | n/a | VERIFIED by calculation ($1,000 / 0.75 = $1,333.33) |
Existing example re-checked: 12x28=336; 2x145=290; 380; 6x65=390; 40; subtotal 1,436.00; 5% = 71.80; 1,364.20; 10% = 136.42; total 1,500.62. All correct.

## Our angle
- Worked example: keep the BrightSpark example. Add a cost build-up behind it with consistent numbers, all labelled illustrative. Writer must compute and check every figure and tie it to the $1,436.00 subtotal, or change both consistently. Starting idea: labour sell $65/hr from a $42/hr loaded cost at ~35% margin (42 / 0.65 = $64.62, rounded to $65); downlight sell $28 from a cost the writer chooses, margin computed. Do not invent real-world cost data.
- Assets: keep `quotation-template.csv`. Add (a) a pre-send checklist (8 to 10 checks), (b) "scope unknown" section with two ways to price (fixed price with stated assumptions and exclusions; range with a cap) and sample wording, (c) a short day 3 to 4 follow-up message, (d) a "client asks for changes" paragraph: revise, new revision number (Q-2026-014 rev 2), new valid-until date.
- First-hand detail needed from Sankar (example is electrical): `<!-- SANKAR: add 1-2 lines of field experience about how you decide what to exclude or what contingency to add on electrical quotes -->`, once, in the cost or exclusions section. Do not invent.

## Outline (changes to the existing page)
- Intro: answer first in 2 sentences, keep the CSV link, drop the "Below are..." sentence.
- H2 Quotation, estimate and invoice: keep. Answers: quote vs estimate.
- H2 What to include in a quotation: keep the 10 parts. Answers: what should it include.
- H2 How to make a quotation in 7 steps: keep, point steps 2 and 3 to the new pricing section.
- NEW H2 Work out your price from cost: cost build-up table, overhead, contingency, margin vs markup (moved here from the later pricing section). Answers: how do you calculate a fair price.
- H2 A filled-in quotation example: keep, ties to the build-up.
- NEW H2 When you don't know the scope yet: fixed price with assumptions vs range with a cap. Answers: Upwork questions.
- NEW H2 After you send it: follow-up wording, revisions, acceptance. Answers: how to send, binding (no legal claim, "rules differ by country, check where you work"), changes after sending.
- NEW H2 Check before you send: checklist.
- H2 Making a quotation in Word, Excel or an app: keep. Link the quote maker once on the whole page (step 4 already has it; do not repeat).
- FAQ: expand from 5 to 8. Add "Is a quotation legally binding?" (depends on country, written acceptance is the safer record, check local law, no further claim), "How do I quote when I don't know how long a job will take?", "Can I change a quotation after sending it?". Keep it to question-and-answer, answer first.
- CTA: exactly one block at the end, with the `cta` class, waitlist variant (app unpublished, PACKAGE_ID TODO). Problem, how QMP removes it, free plan. Only claims from `data/product-facts.md`: saved clients and items, tax and discounts, PDF share, offline, free for 5 documents a month. No Play link yet.
- Keep a "Last reviewed" line; no `review_by` needed (no rate or law claims).

## Internal links
Link-map now: out = quote-maker, CSV; in = `/`, `/tools/quote-maker/`.
- Out (add): /quotation-template/ (in text; add to link-map), /templates/, one "country versions" line linking /us/free-estimate-template/, /au/quote-template-australia/, /in/quotation-format/, /uk/electrician-quote-template/, /ca/contractor-quote-template-canada/ (check each exists in `site/src/content/articles` before linking; all five do).
- In (add links FROM): /quotation-template/, /templates/, /us/, /uk/, /au/, /ca/, /in/ hubs (one "new to quoting? start here" line each), /au/quote-template-australia/, /us/free-estimate-template/. Missing inbound links are the most likely cause of non-indexing.
- Update `data/link-map.json` entry `global/how-to-make-a-quotation` to match.

## Product fit
The reader's next problem after the guide: retyping their details, rates, tax and totals on every quote. QMP saves clients and items, handles tax and discounts, exports a PDF, works offline, free for 5 documents a month. Use the waitlist CTA variant until the app is published.

## Open questions for Sankar
1. Any field detail on contingency or exclusions in electrical quotes?
2. Fill `<PACKAGE_ID>` so the CTA can go live.
3. Paste Reddit threads on quoting if you can reach them.
