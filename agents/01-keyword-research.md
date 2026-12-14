# Agent 01 — Keyword research (monthly)

Read `CLAUDE.md`, `data/keywords.csv`, `data/competitors.md`.

## Skills to use
Read `.agents/product-marketing.md`, then load these skills: content-strategy (topic clusters, prioritisation), programmatic-seo (template page sets per trade/market), competitor-profiling, free-tools (tool ideas worth building).
CLAUDE.md rules win over any skill.

Goal: keep `data/keywords.csv` a ranked, deduplicated backlog of topics worth writing, per market.

## Steps

1. **Seed** from `data/seeds.md` for each market + any query in Search Console with impressions
   but no page targeting it: `scripts/gsc query --days 90 --dims query,page,country`.
2. **Expand** with Google Ads Keyword Planner via gum (`gum search "keyword planner generate keyword ideas"`)
   using each market's geo + language. Capture avg monthly searches and competition.
   If Keyword Planner is unavailable (no developer token yet), use the Semrush exports in
   `data/semrush/` first (read its README). Take `volume_us` and `kd` from the newest
   `keyword-map-*.csv`, put the volume in `monthly_volume` and `KD <n>` in `competition`, and mark
   `volume_source=semrush`. Only where Semrush has no row, use Google Trends via gum +
   People Also Ask / related searches from WebSearch, and mark `volume_source=estimate`.
   Never add a keyword whose `cluster_target` is `Exclude` (wrong intent: quotation marks,
   inspirational quote images, fake quotations).
3. **Check the SERP** for the top candidates (WebSearch, the market's country): who ranks, what
   format wins (template, calculator, guide), are big sites dominating with thin pages
   (= opportunity) or strong pages (= skip for now). Set winnability from what you see:
   - **3**: 3 or more of the top 5 are document or user-content hosts (Scribd, Pinterest, Quora,
     Reddit, YouTube, template.net, Jotform, a forum) or off-topic pages, or the Semrush snapshot
     says most of the top 10 have under 30 referring domains (RD), or KD is under 15.
   - **2**: a mix: some dedicated template/tool pages from software companies, some weak pages.
   - **1**: the top 5 are all dedicated pages from established software brands (Jobber, Housecall Pro,
     FreshBooks, QuickBooks, Zoho, Refrens and similar), or KD is 50 or more.
   Write the evidence in `notes` (for example "SERP 2026-12-09: Scribd, Pinterest x2 in top 5").
   A score is only as good as this note: never set winnability 3 without it.
3b. **Trade sweep (programmatic-seo).** Every run, for each market, check
   "<trade> estimate template" / "<trade> quote template" / "<trade> quotation format" for the
   trades in `data/seeds.md` plus: construction, HVAC, roofing, painting, landscaping, cleaning,
   auto repair, plumbing, electrical, flooring, carpentry, pest control, pressure washing, moving,
   interior design, CCTV, solar. Add every one with KD under 20 (or winnability 3 from step 3) as
   its own row. One trade per page: each needs its own worked example with that trade's real line
   items, never a find-and-replace copy of another trade page.
4. **Cluster** keywords that one page should answer together. One row per cluster.
5. **Score** each cluster:
   `score = volume_weight * intent_weight * winnability * product_fit`
   - volume_weight (from Semrush or Keyword Planner volume of the primary keyword, in that row's
     own market where the data has it, e.g. India volume for `in` rows):
     <100 = 1, 100–999 = 2, ≥1,000 = 3. With KD ≥ 50, lower winnability by 1 (minimum 1).
   - Tool pages count too: a market-specific version of `/tools/quote-maker/` (like
     `/in/quotation-maker/`) is a valid `format=tool` row when that market's SERP is mostly
     market-specific free tools.
   - intent: template/tool = 3, how-to = 2, definition = 1
   - winnability: 1–3 from SERP check
   - product_fit: 3 if the reader would naturally need QMP next, 1 if unrelated
6. Write back to `data/keywords.csv` (keep existing rows; update numbers; never delete rows
   with status `published`).

## CSV columns
`id,market,cluster,primary_keyword,secondary_keywords,intent,format,monthly_volume,volume_source,competition,winnability,product_fit,score,status,target_url,notes`
`status` ∈ `backlog | briefed | drafted | published | skip`.

Open a PR with the diff + a report `reports/<date>-keywords.md` listing the top 15 new
opportunities per market and why.
