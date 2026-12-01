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
   (= opportunity) or strong pages (= skip for now).
4. **Cluster** keywords that one page should answer together. One row per cluster.
5. **Score** each cluster:
   `score = volume_weight * intent_weight * winnability * product_fit`
   - volume_weight (from US Semrush or Keyword Planner volume of the primary keyword):
     <100 = 1, 100–999 = 2, ≥1,000 = 3. With KD ≥ 50, lower winnability by 1 (minimum 1).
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
