# Fact-check 2026-12-19: auto-repair-estimate-template (us)

Sources re-read today with scripts/fetch-doc (WebFetch not used). Result: 1 FAIL fixed, 1 wording issue fixed, 0 unresolved factual FAILs. One allowlist question for Sankar (below).

| Claim | Source | Verdict | Note |
|---|---|---|---|
| WA: written estimate before parts/labor unless the alternatives are offered | RCW 46.71.025(1) | PASS | Matches text |
| WA: no charge above 110% excl. sales tax without oral/written authorization; shop notes date, time, parts/labor, cost, employee, authorizer name and phone | RCW 46.71.025(2) | PASS | |
| WA: no written estimate for drop-off without face-to-face contact; authorization still needed; date, time, total noted | RCW 46.71.025(3) | PASS | |
| WA: aftermarket/non-OEM body parts identified on collision estimate | RCW 46.71.025(1) | PASS | |
| CA: estimate has job description, price for all parts and labor; parts new unless identified | bar.ca.gov/wir | PASS | |
| CA: authorization obtained and recorded on the estimate before repairs | bar.ca.gov/wir | PASS | |
| CA: invoice states part condition, OEM/non-OEM crash parts, subtotals for labor, parts, tax, total | bar.ca.gov/wir | PASS | Subtotal lines confirmed; OEM wording confirmed for estimates and invoices |
| FL: written estimate required above **$100** | 2023 statute | **FIXED** | 2025 statute says **$150** (in both (1) and (2)). Changed text, FAQ, URLs and source titles to the 2025 statute |
| FL: contents list (name/address/phone, date and time), storage statement, no storage charge for 3 working days | 2025 559.905(1)(n) | PASS | Wording now "may not accrue", meaning unchanged |
| FL: boxed notice, 12-point capitals, check one and sign, one option declines the estimate | 2025 559.905(2) | PASS | |
| TX: itemized invoice taxes parts only, labor not taxable; $20 labor / $49.95 parts example | Comptroller 94-113 | PASS | |
| TX: lump sum, no tax collected from customer, shop pays tax on parts it buys | Comptroller 94-113 | PASS | |
| Lump-sum paragraph said "$15.96 of tax on the parts is now your cost" | Comptroller 94-113 | FIXED | The shop pays tax on its purchase cost, not the retail price, so $15.96 was wrong. Replaced with a general statement. Also removed the "where it belongs" opinion |
| NY: most repair/body shop charges taxable, tax on total of parts and labor | tax.ny.gov bulletin | PASS | |
| CA: service labor non-taxable; fabrication taxable; B&P 9884.8 lists parts and labor separately | BAR Spring 2022 newsletter | PASS | Article already says to confirm with CDTFA |
| Arithmetic: parts 228.00, labor 275.00, subtotal 518.00, tax 15.96, total 533.96 | recomputed | PASS | |
| Arithmetic: cap 569.80; extra 206.00; revised 724.00; tax 22.68; total 746.68; 212.72 added with tax | recomputed | PASS | |
| Arithmetic: NY comparison 503.00 x 0.07 = 35.21 | recomputed | PASS | |
| Product claims (quote maker, free plan, CTA) | data/product-facts.md | PASS | No product features claimed beyond the facts file; CTA is a component, variant not inspected |
| Invented stats, quotes, testimonials | n/a | PASS | None. Prices, rates, 14 days are labelled illustrative |

## Frontmatter
- `reviewBy` set to 2027-05-31 (was 2027-06-19): Florida and Washington statutes can change in the spring sessions.

## Open items for Sankar
1. **Allowlist gap.** The WA (app.leg.wa.gov) and FL (flsenate.gov) statute sites, and bar.ca.gov, are state government primary sources but are not named in `data/sources-allowlist.md` for the us market (it lists revenue departments and licensing boards). I kept them because they are the statutes themselves. Please add "state legislature statute sites (*.gov)" to the allowlist, or tell me to cut the WA and FL sections.
2. The PNG `site/public/images/examples/us/auto-repair-estimate-template.png` does not exist yet (run `scripts/make-images`). The article references it.
3. CSV limitation: the extra-work log adds tax on extra parts only (rate x parts typed in D44). If the toggle is set to "parts and labor" the revised total with tax will be low. The article only uses the parts-only case. Not changed this run.
4. FL 2026 statute page did not return text; the 2025 text is the latest read.
