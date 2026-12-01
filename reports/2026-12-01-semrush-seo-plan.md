# Semrush import and head-term SEO, 2026-12-01

Run by Claude at Sankar's request ("train our agents accordingly, fix what has to be fixed and make it live").

## What changed
- **Agent training data:** added `data/semrush/` (321 keywords with US volume, KD and the competitor's position, each clustered to a target URL, plus the raw quotationmaker.app positions). Agent 01 now fills `monthly_volume` from Semrush when Keyword Planner is unavailable (`volume_source=semrush`), skips wrong-intent keywords, and uses a defined volume_weight scale.
- **Backlog:** added rows 50–56 to `data/keywords.csv` for the head terms the backlog lacked: how to make a quotation, quotation template (score 54, next to write), free quote generator, quotation maker, US free estimate template (54), a quotation-software buyer checklist (no ranking, per CLAUDE.md), and quote vs invoice.
- **Competitor profile:** added the Semrush snapshot to `data/competitors.md`.
- **On-page:** homepage title and H1 now lead with "quotation maker". The quote maker page targets "free quote generator" and "quotation generator". The templates hub targets "quotation template" and "quote template". The homepage and quote maker link to the new guide.
- **New global guide:** `/how-to-make-a-quotation/` with a worked example (arithmetic checked), the markup-vs-margin formula, and a new global template, `/templates/global/quotation-template.csv`. No product claims beyond `data/product-facts.md`. No tax rates or legal claims, so there are no sources to cite. The example's 10% tax is labelled illustrative.
- **Routing:** global articles had no route, so `market: global` pages were never built. I extracted `components/ArticlePage.astro` and added `src/pages/[slug].astro`. Market article output is unchanged; global guides now build at the root.
- **Bug fix:** in all three template CSVs, formulas like `=ROUND(x,2)` and labels with commas were unquoted, which split them across two columns when opened. They are now quoted, and every file parses to a constant column count.

## Not fixable from this repo
- Cloudflare is serving a robots.txt that blocks AI crawlers. The repo's `site/public/robots.txt` allows everything, but WebFetch got `robots_disallowed`, which points to Cloudflare's managed robots.txt / "Block AI bots" setting. Sankar: Cloudflare dashboard → quotationmaker.pro → Security → Bots → turn off "Block AI bots" and the managed robots.txt, if you want ChatGPT, Perplexity and Claude to read and cite the site. Googlebot isn't affected (GSC shows the site indexed).
- The fact-check agent didn't run on the new guide. Next pipeline run: put it through 04-fact-check as a refresh.

## Open questions for Sankar
1. Fill in `PACKAGE_ID` in `data/product-facts.md` and `site/src/lib/product.ts` when the app is live. CTAs stay in waitlist mode until then.
2. Directory listings (Product Hunt, AlternativeTo, G2, Capterra, SaaSworthy, SoftwareSuggest) need you to submit them. They're worth doing at Play launch.
