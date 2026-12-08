# Fact-check: us/construction-bid-proposal-template (2026-12-08)

Method: cited pages re-read today with `scripts/fetch-doc`; every worked-example figure recomputed; CSV formulas traced by row; product claims compared with `data/product-facts.md`.

**Result: 0 FAIL on facts, 0 unresolved text issues. One asset issue (missing image) for the runner/Sankar. `published` not changed.**

| Claim | Source | Verdict | Note |
|---|---|---|---|
| CA licensed contractors must include license number in contracts, subcontracts, calls for bid | CSLB Advertising Guidelines PDF | PASS | Text matches ("...all construction contracts, subcontracts, and calls for bid, and all forms of advertising"). Penalty figure correctly omitted. |
| CSLB counts "a contract proposal" as advertising | same | PASS | Phrase present in the list of advertising methods. |
| Other states' license rules unverified; check state board | n/a | PASS | Stated as unverified, no claim made. |
| NY: all charges for materials and labor on repair/maintenance/installation, incl. markups, are taxable | tax.ny.gov repair_maintenance bulletin | PASS | Exact sentence found. "Other project types treated differently" also supported (capital improvement work is not taxable; see Pub. 862). |
| TX lump-sum: contractor pays tax on purchases, does not charge customer | comptroller.texas.gov Pub. 94-116 | PASS | Exact. |
| TX separated: tax collected on materials; construction labor charge not taxable (residential repair/remodel) | same | PASS | Exact. Page is dated 03/2007, and the article says so. The article also notes the pub extends the taxable base to some separately identified services (surveying, landscaping, final cleanup, security systems). The example does not rely on those. |
| SBA does not charge a fee for bid bond guarantees | sba.gov surety-bonds | PASS | Exact sentence on page today. Performance/payment fee percentages are not used. |
| Deposit caps, binding-ness, e-signature validity: state dependent, not verified | n/a | PASS | Stated as unverified, no figures. |
| Example arithmetic: materials | calc | PASS | 120 x 4.50 = 540; 540+310+450+220+260+300 = 2,080.00 |
| Markup 15% | calc | PASS | 312.00; with markup 2,392.00 |
| Labor 60 x 55 | calc | PASS | 3,300.00 |
| Subtotal | calc | PASS | 2,392+3,300+1,150+350 = 7,192.00 |
| 7% tax on all | calc | PASS | 503.44; contract 7,695.44 |
| Payment schedule | calc | PASS | 25% = 1,923.86; 40% = 3,078.176 -> 3,078.18; final 2,693.40; total 7,695.44 |
| Texas-style case | calc | PASS | 2,392 x 0.07 = 167.44; price 7,359.44; difference 336.00 = 503.44 - 167.44 |
| CSV formulas | file | PASS | Row references traced (D19..D43); tax, deposit, progress, final and payments-total formulas correct; blank markup/discount/taxable cells behave as the article says. |
| `data/construction-bid...json` example matches article | file | PASS | Same items, notes match payment figures. |
| Product claims | product-facts.md | PASS | Only a PDF/quote-maker and CTA link; no unsupported feature claims. CTA is the waitlist component; one CTA block; quote maker linked in the body. |
| Invented stats, quotes, testimonials | n/a | PASS | None. Practice items (15%, 7%, 30 days, 25/40 split) are labelled illustrative. |
| Banned words, market mixing | n/a | PASS | No GST/VAT; US spelling. |
| Frontmatter | file | PASS | `lastReviewed` 2026-12-08; `reviewBy` 2027-06-08 (6 months, limit). Kept: state rules and the 2007 TX publication can change. |

## Open items
1. **Missing image (not a fact issue):** the article references `/images/examples/us/construction-bid-proposal-template.png`. It is not in `site/public/images/examples/us/` (only the JSON in `site/public/examples/us/` exists). I could not run `scripts/make-images` unattended because the command needed approval. Generate it before merge (`scripts/make-images`), or the page ships with a broken image.
2. `data/link-map.json`: `links_in` for this page is empty, and neither `us/free-estimate-template` nor `us/electrical-estimate-template` links to it. The linker agent should add those.
3. Unverified legal questions (binding effect of a bid, deposit caps, other states' license rules) are deliberately left out. Sankar's field-experience marker is still in place.
