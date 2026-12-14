# Semrush refresh and India quotation maker, 2026-12-09

Run by Claude at Sankar's request ("do some SEO on Quotation Maker Pro, find the competitors, make changes, rank as soon as possible"). Data from Semrush via SEO Tool Adda, pulled 2026-12-09.

## Where the site stands
Semrush shows quotationmaker.pro ranking for almost nothing yet (new domain, 18 pages). So the fastest wins are keywords whose top 10 is weak, not head terms.

## Findings
**India, "online quotation maker" cluster** (Semrush India): online quotation maker 1,600 (KD 25), quotation maker online 1,000 (KD 26), quotation maker app 2,900 (KD 30), free online quotation maker 260 (KD 13), online quotation maker with gst 170 (KD 14). India is 1.6K of the 3.4K global volume for "online quotation maker". The top 10 is almost all India-preset free tool pages with few referring domains: refrens.com (28), tallysolutions.com (11), onlineinvoices.com (83), quotationmaker.app (297), razorpay.com (1), stockregister.in (2), vyaparapp.in (11), billingsoftwareindia.in (3), gimbooks.com (1). We had no India-specific tool page.

**US trade estimate templates** (Semrush US): construction estimate template 1,000 (KD 12, CPC $8.22), hvac estimate template 390 (KD 6), hvac quote template 320 (KD 6), auto repair estimate template 260 (KD 10), painting estimate template 320 (KD 12), cleaning estimate template 320 (KD 16), landscaping estimate template 590 (KD 18), roofing estimate template 720 (KD 23).
The "construction estimate template" top 10 is Scribd, template.net, Pinterest (twice), Jotform, SimplyWise, Mastt, Sinnaps and Proposable, all with 0-4 referring domains. Weakest SERP checked.

**"quote maker" (US)** is mostly quote-image intent (quozio, makeitaquote, Canva). Not a target.

## Changes
- New page `/in/quotation-maker/`: the free quote maker opening on India (INR, GSTIN, CGST + SGST / IGST), a CGST+SGST vs IGST worked example (arithmetic checked: 52,000 − 2,000 = 50,000; 9% = 4,500; 18% = 9,000; total 59,000), an India checklist and FAQ. Facts cite CBIC (about-gst) and the GST Council IGST flyer; the 18% is labelled a placeholder. WebApplication + BreadcrumbList JSON-LD, lang en-IN.
- Refactor: the tool's markup and script moved to `components/QuoteTool.astro` with a `country` prop (a visitor's saved details still win). `/tools/quote-maker/` renders the same as before; checked it still defaults to US for a New York timezone and India page defaults to India.
- Internal links to the new page from `/tools/quote-maker/` and the `/in/` hub.
- `data/keywords.csv`: rows 14, 38, 39 updated with Semrush volume/KD; new rows 57 (construction estimate template, score 81, next to write), 58-60 (roofing, cleaning, auto repair), 61 (India tool, published).

## Fact-check
The new page's two sourced statements (IGST on inter-state supply; nature of supply decides IGST vs CGST+SGST) should go through 04-fact-check as a refresh on the next pipeline run.

## Open items for Sankar
1. The India "GST rates on CBIC" link inside the tool (cbic-gst.gov.in/gst-goods-services-rates.html) now lands on an ACES archive notice. Needs a working primary rate page; services.india.gov.in/service/detail/gst-rates works but isn't on the allowlist.
2. Cloudflare still serves the managed robots.txt that blocks ChatGPT-User, Perplexity-User, Claude-User and Google-Agent (first flagged 2026-12-01). It blocks AI answers from citing the site.
3. Backlinks: competitors win with 1-30 referring domains. A handful of directory listings at Play launch would put us level.

## Agent updates (second commit)
- `agents/01-keyword-research.md`: winnability now has a written rubric (3 = document/user-content hosts in the top 5, under 30 referring domains, or KD under 15; 1 = established software brands own the top 5 or KD 50+), and the evidence must be in `notes`. New step 3b: a trade sweep every run ("<trade> estimate/quote template", "<trade> quotation format" across 17 trades), adding every KD-under-20 one, one trade per page with its own worked example. Volume weight uses the row's own market data (India volumes for `in`). Market-specific tool pages are valid rows.
- `agents/06-search-console-monitor.md`: URL inspection now covers new non-article pages (sitemap diff), and `/in/quotation-maker/` is tracked against its four India queries.
- `data/semrush/keyword-snapshot-2026-12-09.csv` + README: today's India and US trade data with the SERP notes, so agents score from it.
- unslop-ui pass on `/in/quotation-maker/` and `QuoteTool.astro`: nothing to cut (no em dashes, eyebrows, arrows, generic links or banned words).
