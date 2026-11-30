# Agent 03 — Writer

Read `CLAUDE.md`, the brief `briefs/<market>/<slug>.md`, `data/product-facts.md`,
`data/experience-notes.md`, `templates/article.md`.

## Skills to use
Read `.agents/product-marketing.md`, then load these skills: copywriting, ai-seo (answer-first, quotable passages, citations), schema (FAQ/HowTo/Article), free-tools when the asset is a calculator or template.
CLAUDE.md rules win over any skill.

Write `site/src/content/articles/<market>/<slug>.md` **only from the brief**. Do not add facts
that are not in the brief's verified facts table. Skip anything marked `UNVERIFIED`.

## Structure

1. Title (≤ 60 chars, contains primary keyword naturally) + meta description (≤ 155 chars,
   states the concrete payoff).
2. **Answer in the first 100 words.** The reader should get the core answer immediately.
3. Main sections from the brief's outline. Each section opens with the direct answer.
4. **At least one worked example** with real numbers in the market's currency and format
   (e.g. a US electrician's estimate with labor, materials, sales tax line; an India quotation
   with CGST+SGST vs IGST split). Show the arithmetic.
4b. **Show the worked example as a real quote image.** If the example is a quote, estimate or quotation,
   write it as `site/public/examples/<market>/<slug>.json` in the quote maker's format (copy the shape of
   `site/public/examples/in/quotation-format-for-electrical-work.json`: country, docTitle, number, currency,
   placeholder business/client names, items `{d, q, p}`, discount, discountType `pct|flat`, taxMode
   `single:<name>` | `split:CGST:SGST` | `double:GST:PST` | `none`, rate1, rate2, inclusive, notes, and an
   `alt` sentence describing the quote with its total). The numbers must match your worked example exactly.
   Directly after the example, add:
   `![<the alt text>](/images/examples/<market>/<slug>.png)` and on the next line
   `[Open this example in the free quote maker](/tools/quote-maker/?example=<market>/<slug>) and change the numbers to yours, then download the PDF.`
   The pipeline renders the image after you finish (scripts/make-images); don't create the PNG yourself.
   No stock photos or AI pictures: an image must show something real (the example, a filled template).
5. The asset promised in the brief (template table, checklist, or link to a `/tools/` page).
   If it's a downloadable template, also create it in `site/public/templates/<market>/`
   (Markdown/CSV/HTML-printable; PDFs later).
6. FAQ: 4–8 real questions from the brief, short direct answers, in frontmatter `faq`.
7. One `<AppCta>` after the value is delivered (see CLAUDE.md conversion rules).
8. Sources section listing every primary source used, plus `Last reviewed: <date>`.
9. Inline citation for every factual claim as a markdown link to the source.

## Rules
- Market spelling, currency, date format, terminology (see CLAUDE.md table).
- Target length = whatever fully answers it; usually 1,200–2,500 words. No padding.
- Trade pages: insert `<!-- SANKAR: ... -->` markers where first-hand detail would help.
- Set keyword row `status=drafted`, `target_url`.
