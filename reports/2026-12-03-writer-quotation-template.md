# Writer report 2026-12-03: quotation template (global, keyword 51)

## Done
- Article: `site/src/content/articles/global/quotation-template.md` (written from the brief only).
- Example: `site/public/examples/global/quotation-template.json`. Totals match the article: subtotal 895.00, discount 89.50, tax 64.44, total 869.94. The image is rendered by the pipeline.
- Template: new printable `site/public/templates/global/quotation-template.html`. The existing CSV is linked as is; its cell references were checked against the formulas table in the article.
- `data/keywords.csv` row 51 set to `drafted`. `data/link-map.json` updated.

## Sources used
- business.gov.au, Preparing quotes for your business (checklist, and the Australia-only binding-contract sentence, attributed to Australia).

## Not done / open questions for Sankar
1. No real `.xlsx` or `.docx` files. Python needed approval in this unattended run, so only CSV and HTML ship. The page does not claim Word or Excel files exist; it says the CSV opens in Excel and Sheets. Please supply binaries or allow a generator script.
2. Reddit and PAA were not reachable at briefing time. The FAQ is paraphrased and is not presented as user quotes.
3. Other pages (how-to, templates hub, three country articles) should link back here. Inbound links are listed in link-map but not yet added to those pages.
4. `<!-- SANKAR -->` marker left in the line items section. The page has no `<AppCta>` live Play link; the component handles the waitlist variant.
5. unslop-ui not run: no site components or layouts were changed, only content.
6. Fact-check agent not yet run on this article.
