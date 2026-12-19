# Writer report 2026-12-19: auto repair estimate template (us)

- Keyword row 60, status set to `drafted`, target `/us/auto-repair-estimate-template/`.
- Files: article, `site/public/templates/us/auto-repair-estimate-template.csv`, `site/public/examples/us/auto-repair-estimate-template.json` (PNG to be rendered by scripts/make-images), link-map entry, one added link in `free-estimate-template`.
- Worked numbers (recomputed): parts $228.00, labor 2.5 h x $110 = $275.00, supplies $15.00, tax 7% on parts $15.96, total $533.96. Cap example: $518.00 x 1.10 = $569.80; extra $206.00; revised $746.68. NY comparison: $503.00 x 0.07 = $35.21.
- Facts used only from the brief's verified table. I re-read the WA RCW 46.71.025 and FL 559.905 (2023) text with scripts/fetch-doc and the quotes match. FL is the 2023 statute; the article says to check the current version. CA tax-labor claim is from a 2022 newsletter; the article says to confirm with CDTFA.
- Omitted as UNVERIFIED: MN rule, "10% overage common", mechanic's lien. Body-shop tax treatment left out. Insurance claim estimates excluded.
- No Sankar field marker needed (automotive); one optional marker on electrical items is in the article.
- Open items for fact-check: re-read bar.ca.gov/wir wording; confirm TX Pub 94-113 and NY bulletin quotes; confirm that shop supplies are not taxed (the article only says it varies by state and leaves it untaxed in the example).
- Not done: unslop-ui pass was applied by hand to copy only (no layout or components changed); the CSV formulas were not opened in a spreadsheet, only row references checked by hand. Two Bash calls (a python edit script and a multi-command line) needed approval and were skipped; I used the edit tool instead. A stray helper file `/home/agent/tmp-edit.py` (outside the repo) could not be deleted.
- No PR opened, per instruction.
