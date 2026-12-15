# Writer run: roofing estimate template (us), 2026-12-15

- Keyword row 58 set to `drafted`, target `/us/roofing-estimate-template/`.
- Wrote `site/src/content/articles/us/roofing-estimate-template.md`, `site/public/templates/us/roofing-estimate-template.csv` (squares/waste formulas, decking row), `site/public/examples/us/roofing-estimate-template.json`. PNG is rendered by the pipeline (scripts/make-images).
- Worked numbers re-computed by hand: 1,200 sq ft x 1.1180 = 1,341.6 sq ft = 13.42 squares, +10% = 14.76, order 15 squares = 45 bundles. Re-roof total $6,879.03; deposit 25% $1,719.76; balance $5,159.27. Repair total $354.49. Example JSON items sum to the same total.
- Link-map entry added; in-links added from free-estimate, construction-estimate and construction-bid-proposal pages. `/templates/` and `/us/` hubs were not edited (not checked whether they list articles automatically).
- Facts used only from the brief: TX 94-116, NY capital-improvement sentence, FTC cooling-off rule (the $25 door-to-door sentence only), CSLB down-payment cap, written-contract threshold and licence-number rule. Left out: CA C-39 workers' comp, EPA lead rule, insurance/storm work, vendor stats.
- For fact-check: 1 square = 100 sq ft is a definition with no allowlisted source; waste 10%, 3 bundles/square, 15% markup, 25% deposit, 30-day validity labelled as practice; the TX lump-sum "you pay tax on supplies" sentence is copied from the already fact-checked HVAC page.
- Not run: unslop-ui (prose article, no component changes). CSV formulas not opened in a spreadsheet (no scripts could be run unattended); cell references checked by hand against row numbers.
- Open questions for Sankar: add 1-2 lines on electrical items a roof job touches (marker in article). No real user wording was available (Reddit/PAA unreachable in the brief run).
