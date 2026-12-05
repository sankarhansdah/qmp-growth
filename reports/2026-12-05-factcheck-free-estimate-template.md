# Fact-check 2026-12-05: free-estimate-template (us)

Sources fetched today with scripts/fetch-doc (both allowlisted, us):
- https://www.tax.ny.gov/pubs_and_bulls/tg_bulletins/st/repair_maintenance.htm
- https://comptroller.texas.gov/taxes/publications/94-116.php

| Claim | Source | Verdict | Note |
|---|---|---|---|
| NY: all charges for materials and labor billed for repair, maintenance or installation, including expenses or other markups, are taxable | tax.ny.gov | PASS | Exact text found. |
| NY bulletin treats some project types differently | tax.ny.gov | PASS | Capital improvement work is not taxable; case-by-case (Pub. 862). |
| TX: labor to repair, remodel or restore residential real property is not taxable | comptroller.texas.gov | PASS | Exact text. |
| TX lump-sum: pay tax on supplies when buying, do not charge customer tax | comptroller.texas.gov | PASS | |
| TX separated: collect tax on materials charge; construction labor not taxable | comptroller.texas.gov | PASS | |
| TX publication dated March 2007 | comptroller.texas.gov | PASS | Page shows (03/2007). Article flags it. |
| "Many states add city or county rates on top" | none | FIXED | Uncited generalisation. Reworded to what the Texas page says (local tax can apply). |
| "Many states also have home-improvement contract rules" | none | FIXED | Uncited. Reworded to "Your state may also have..."; no figures claimed. |
| Example: 240+85+24+21=370; markup 37; 407; labor 360; subtotal 767 | arithmetic | PASS | Recomputed. |
| Tax 7%: 53.69; total 820.69; deposit 246.21; balance 574.48 | arithmetic | PASS | 246.207 rounds to 246.21. |
| Materials-only case: 28.49; total 795.49; difference 25.20 | arithmetic | PASS | |
| Example JSON matches article numbers | shipped JSON | PASS | Items sum to 767; 7% rate. Markup entered as a $37 line. |
| CSV formula row references (D10..D30) | shipped CSV | PASS | Checked by row count against labels. Not run in a spreadsheet. |
| Quote maker linked at most once | CLAUDE.md | FIXED | Had two links; removed the "Prefer a form" link, kept the example link. |
| Product claims: free plan 5 docs/month, Android app | product-facts.md | PASS | Single `<AppCta>`. App unpublished; waitlist variant is handled by the component. |
| Unverified items (legal status of estimates, tax shown on estimate, Excel/Word templates) | n/a | PASS | Article says they were not verified; no claim made. |
| No invented stats, quotes, testimonials | n/a | PASS | Illustrative figures labeled. |

## Notes
- 0 unresolved FAILs. `published` stays as is.
- reviewBy 2027-06-05 is exactly 6 months out. Left unchanged.
- The PNG `/images/examples/us/free-estimate-template.png` does not exist yet; scripts/make-images renders it. I could not run it unattended (needed approval), so the image must be generated before merge or the page has a broken image.
- unslop-ui not run: Markdown prose only.
