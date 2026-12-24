# Writer report 2026-12-24: gb/electrician-quote-template

- Keyword id 19, status briefed -> drafted, target /uk/electrician-quote-template/
- Files: article, `site/public/templates/gb/electrician-quote-template.csv`, `site/public/examples/gb/electrician-quote-template.json` (image rendered by pipeline), link-map entry.
- Written only from the brief's VERIFIED rows. Left out as UNVERIFIED: regulation 12(6A) full list (consumer unit change, new circuits outside special locations), reverse charge for electrical work specifically, whether a quote must show a VAT number, quote legal effect, consumer cancellation/deposit rules, BS 7671 edition, scheme names, typical prices.
- Shower circuit relies on AD P 2.6 (new circuits in rooms with a bath or shower are notifiable). Socket job relies on 2.7.
- Example numbers recomputed: 6 x 55 = 330; 145 x 1.1 = 159.50; subtotal 489.50; VAT 97.90; total 587.40. Job 2: 165 + 41.80 = 206.80; VAT 41.36; total 248.16.
- Three SANKAR markers left in place; no first-hand claims made.
- unslop-ui: no UI components changed, so not run. Article prose checked for banned phrases and emojis.
- Fact-check to do: re-check for a newer AD P edition, the VAT threshold (review_by 2027-03-24), and the "England only" wording.
- Open for Sankar: Semrush UK volumes; CSV only or also xlsx/docx; Scotland/Wales/NI sources need allowlisting; AppCta waitlist variant until PACKAGE_ID is set.
- Not done: PR (per instruction). Gap: reg 12(6A) not fetched this run.
