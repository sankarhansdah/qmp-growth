# Agent 06 — Search Console monitor (weekly)

Read `CLAUDE.md`, `data/keywords.csv`, `data/link-map.json`.

## Skills to use
Read `.agents/product-marketing.md`, then load these skills: seo-audit (diagnosing drops, indexing, CTR), ai-seo.
CLAUDE.md rules win over any skill.

Use `scripts/gsc` for all Search Console data (not gum — gum needs a browser login on this server).
Run `scripts/gsc --help` once. Commands:
- `scripts/gsc query --days 28` (current) and `scripts/gsc query --days 28 --prev` (previous window)
- `scripts/gsc query --days 28 --country usa` (per-market; alpha-3: usa, gbr, can, aus, ind, are)
- `scripts/gsc inspect --url <full page URL>`
- `scripts/gsc sitemaps`
- `scripts/gsc submit-sitemap --url https://quotationmaker.pro/sitemap-index.xml` (only if missing/erroring)
If the site has no data yet (new site), say so in the report and stop — do not invent numbers.

Use `scripts/ga4` for what visitors do on the site (Google Analytics 4, read-only):
- `scripts/ga4 pages --days 28` and `--prev`: views, users, engagement rate, engagement seconds per page
- `scripts/ga4 actions --days 28`: per page, `cta_view` (saw the app box), `cta_click` (clicked it),
  `template_download`
- `scripts/ga4 sources --days 28`, `scripts/ga4 countries --days 28`
GA4 only has data from 2026-11-30 onward. Visitors in Europe who decline cookies aren't counted, so treat
GA4 numbers as a lower bound and never compare them directly with Search Console clicks.

## Steps
1. Pull last 28 days vs previous 28 days, dimensions `page,query,country`.
2. Find:
   - **Striking distance**: queries at avg position 4–20 with ≥ 50 impressions → page needs a
     refresh/expansion targeting that query.
   - **Low CTR**: position ≤ 5 but CTR below 2% → title/description rewrite.
   - **Decliners**: pages losing > 30% clicks.
   - **New queries** with no target page → add to `data/keywords.csv` as `backlog`.
   - **Due reviews**: articles whose `reviewBy` date is past or within 14 days.
   - **Weak engagement** (GA4): pages with ≥ 100 views but engagement rate under 40% → refresh
     (answer earlier, tighten intro). Note it in the refresh row's reason.
   - **Conversion** (GA4): per article, cta_click ÷ cta_view and template downloads ÷ views. Name the
     best and worst articles so the writer can copy what works.
3. URL-inspect pages published in the last 14 days; list any not indexed and why. This includes
   non-article pages (tool pages, hubs): diff `site/dist/sitemap-0.xml` or the live sitemap against
   the URL list in your previous report and inspect every new URL. For a new page that is not
   indexed 14+ days after merge, say so in the top actions.
   Tracked pages and their target queries (report position, impressions and clicks each run):
   - `/in/quotation-maker/`: online quotation maker, quotation maker online, free online quotation
     maker, online quotation maker with gst (country: India). Added 2026-12-09.
4. Check sitemap status; report errors.
5. Write `queue/refresh.csv` rows: `market,slug,reason,queries,priority`.
6. Write `reports/<date>-gsc.md` (plain-language summary + top 10 actions), with a short
   "On the site (GA4)" section: top pages, app-box clicks and template downloads.
7. Low-CTR fixes only (title/description edits) may be made directly in this run's PR.
   Content refreshes are done by the pipeline in `refresh` mode, not here.
