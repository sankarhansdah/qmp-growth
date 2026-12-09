# Semrush data

Volume and keyword difficulty (KD) data exported from Semrush by Sankar. Use it to fill
`monthly_volume` in `data/keywords.csv` while Keyword Planner is unavailable. Set
`volume_source=semrush` when you do.

| File | What it is |
|---|---|
| `keyword-map-2026-12-01.csv` | 321 keywords merged from three exports: Semrush keyword research, the Semrush keyword strategy for quotationmaker.app, and quotationmaker.app's US organic positions. Deduplicated, clustered to a target page on our site, with phase (1 = first) and the competitor's position. |
| `quotationmaker-app-positions-us-2026-11-29.csv` | Raw US organic positions for quotationmaker.app (97 keywords). |
| `keyword-snapshot-2026-12-09.csv` | Fresh pull (Semrush via SEO Tool Adda): India "quotation maker" cluster (database `in`, Indian volumes) and US trade estimate/quote templates, with KD, CPC and, where checked, who ranks in the top 10 and how many referring domains (RD) they have. Newer than the 2026-12-01 map: where both have a keyword, use this file. |

Notes:

- Volumes are **US** monthly searches unless the `database` column says otherwise (`in` = India). Use a market's own database volume for that market's rows; otherwise treat US volume as relative demand only.
- `cluster_target = Exclude` marks keywords with the wrong intent. Never write for them:
  quotation *marks*, block or direct quotations in essays, inspirational "quote image" makers,
  "free quotes app" (people looking for motivational quotes), "fake quotation".
- Head terms by volume: quote template 3,600 · quotation template 1,600 · quotation maker 1,600 ·
  free estimate template 1,600 · free quotation 1,000 · estimate maker 1,000 ·
  free quote generator 720 · quotation generator 720. Average KD for the target clusters is 21-27.
- `invoice generator` (450,000, KD 62) and the other generic invoice terms are phase 4. Don't target them
  until the site has links.
- Competitor snapshot (Semrush, 2026-12-01): quotationmaker.app has 582 US / ~5,100 worldwide organic
  visits a month, 97 US / ~460 worldwide keywords, and 331 referring domains, most of them link farms.
  68% of its US traffic comes from "quotation maker" (position 1).

Refresh: Sankar re-exports roughly every quarter. Keep the date in the file name.
