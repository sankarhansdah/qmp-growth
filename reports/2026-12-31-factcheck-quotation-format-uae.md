# Fact-check 2026-12-31: /ae/quotation-format-uae/

Result: **NOT cleared. Frontmatter set to `published: false` (draft for Sankar).** The Executive Regulation PDF could not be re-opened in this run, so the primary-source claims from it are not independently re-verified.

Tool failures: `scripts/fetch-doc` fails with SSL CERTIFICATE_VERIFY_FAILED. WebFetch returned the Regulation PDF as unreadable compressed bytes. No PDF text tools (pdftoppm) are installed, and a shell step to extract text needed approval, which is not available unattended.

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Standard VAT rate 5% | mof.gov.ae VAT page | PASS | Re-fetched today: "standard rate of 5%". |
| Mandatory registration threshold AED 375,000 (Art. 7) | MoF Executive Regulation | UNVERIFIED | Matches the brief's quote, but PDF unreadable today. |
| Art. 27: published prices inclusive of tax; exceptions for export and registrant customer; must be labelled exclusive; reverse-charge cases | same | UNVERIFIED | Matches the brief's quotes only. |
| Art. 59: "Tax Invoice" wording, supplier name/address/TRN, recipient details, sequential number | same | UNVERIFIED | Matches brief. Rest of cl. 1 never read; article correctly does not list it. |
| "Not an official translation" label | same | UNVERIFIED | From brief. |
| No official source sets quotation format; validity, deposit, acceptance are practice | n/a | PASS | Correctly hedged as practice, not law. |
| Arithmetic: 12x150=1,800; subtotal 4,400; VAT 220; total 4,620; deposit 1,386; balance 3,234; 4,620x5/105=220 | recomputed | PASS | All correct. |
| Template CSV formulas | checked | PASS | Subtotal E15, VAT E17, total E18, deposit E20, balance E21 consistent. |
| Product claims | product-facts.md | PASS | No feature claims. Waitlist CTA variant must be used until PACKAGE_ID is set. |
| Invented stats/testimonials | n/a | PASS | None. |

Other issues for Sankar:
1. `/images/examples/ae/quotation-format-uae.png` does not exist yet (scripts/make-images not run). Image link is broken until it is.
2. Inbound links (/ae/ hub, /templates/, global quotation-template and how-to-make-a-quotation articles) not added.
3. SANKAR field-experience marker still open.
4. `reviewBy` left at 2027-06-30 (within 6 months). Cabinet Decision No. 100 of 2024 amended the Regulation, so check for newer amendments.
5. To clear: re-read Arts. 7, 27, 59 from the PDF (or paste them), then restore `published: 2026-12-31`.
