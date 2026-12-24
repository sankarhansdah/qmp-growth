# Fact-check 2026-12-24: gb/electrician-quote-template

All sources fetched on 2026-12-24. Allowlist: gov.uk (gb) for every cited URL.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Invoice must include unique number, name and any business name (sole traders), customer name and address, description, supply date, amounts | gov.uk invoices-what-they-must-include | PASS | Page also lists invoice date and total; article's list is a subset. |
| Register for VAT if 12-month taxable turnover over £90,000; voluntary below | gov.uk/register-for-vat | PASS | |
| Standard VAT rate 20% | gov.uk/vat-rates | PASS | |
| VAT invoices must include VAT number and show VAT separately | gov.uk/charge-reclaim-record-vat | PASS | |
| Reverse charge does not apply to private domestic customers (not VAT registered) | gov.uk VAT reverse charge technical guide | PASS | |
| Reverse charge may apply to VAT-registered customers in CIS | gov.uk domestic reverse charge guidance | PASS | Page does not use the word "electrical"; article already says this is unconfirmed. |
| Part P / AD P applies in England; 2013 edition is current | gov.uk AD P page and PDF | PASS | PDF also says it applies to excepted energy buildings in Wales; article does not claim Wales is excluded beyond "we have not covered". |
| AD P 1.6, 1.7: only new work must meet current standards; checks of existing installation | AD P PDF | PASS | |
| Not notifiable: additions/alterations outside special locations, replacements, repairs, maintenance (2.7) | AD P PDF | PASS | |
| "In a room with a bath or shower, new circuits are notifiable" (as the only new-circuit rule) | AD P 2.5 (reg 12(6A)) | FIXED | Misleading. Reg 12(6A)(a) makes any new circuit notifiable, (b) consumer unit replacement, (c) additions/alterations to existing circuits in a special location. Rewrote the section and FAQ from AD P 2.5 and 2.6. Removed the "not reproduced" gap. |
| Special location dimensions and swimming pool/sauna rooms | AD P 2.5 (reg 12(9)) | FIXED (added) | Added from the printed regulation text. |
| Examples: built-in cooker, electric gate isolator (2.8) | AD P | PASS | |
| Part P scope: outside lighting, outbuildings, common parts, business premises on same meter; not business premises with separate metering (2.2, 2.3) | AD P | PASS | |
| Three certification routes (3.1); 30 days (3.4); third party before work (3.5); building control before work (3.8); fee set by local authority (3.11) | AD P | PASS | |
| BS 7671 installation certificate to person ordering work (3.3); inspection and test forms (3.2); non-notifiable work still certificated, enforcement (3.13, 3.14) | AD P | PASS | |
| Job 1: 6 x 55 = 330.00; 145 x 1.10 = 159.50; subtotal 489.50; VAT 97.90; total 587.40 | arithmetic | PASS | Matches example JSON and alt text. |
| Job 2: 3 x 55 = 165.00; 38 x 1.10 = 41.80; subtotal 206.80; VAT 41.36; total 248.16 | arithmetic | PASS | |
| Job 1 is notifiable; Job 2 is not | AD P 2.5 to 2.7 | PASS | Job 1 reference updated to reg 12(6A)(a). |
| Product claims (free quote maker link, CTA) | data/product-facts.md | PASS | No feature claims in the body. Template CSV formulas checked: rows 11 to 21 line up. |
| Invented stats, quotes, testimonials | whole article | PASS | None. Prices marked illustrative. |

Result: 0 unresolved FAILs. `reviewBy` stays 2027-03-24 (VAT threshold and AD P are the likeliest to change). `published` not changed.

Notes for Sankar
- Three SANKAR markers remain in the article for your field detail.
- AD P is the 2013 edition. I did not check whether regulation 12(6A) has been amended since; the GOV.UK page still lists 2013 as current. Worth a glance from you as a working electrician.
- The CTA still needs the waitlist variant until `<PACKAGE_ID>` is set in `data/product-facts.md`.
- No PR opened, per instruction.
