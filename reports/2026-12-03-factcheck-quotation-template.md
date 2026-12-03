# Fact-check 2026-12-03: quotation-template (global)

Source fetched today: https://business.gov.au/news/preparing-quotes-for-your-business (allowlisted, au).

| Claim | Source | Verdict | Note |
|---|---|---|---|
| Quote lists business and customer details, description, itemised/total costs, payment terms, expiry date, space to sign and date acceptance | business.gov.au | PASS | Page lists all of these (plus ABN, variations, start/finish dates, which the article omits). |
| In Australia an accepted quote becomes a legally binding contract | business.gov.au | PASS | Exact text: "If a customer accepts your quote, it becomes a legally binding contract." Article attributes it to Australia. |
| Worked example: 10x60=600; subtotal 895.00; discount 89.50; after 805.50; tax 8% 64.44; total 869.94; deposit 434.97 | n/a (arithmetic) | PASS | Recomputed. Matches example JSON. Marked illustrative. |
| Formula table E7..E19 | shipped CSV | PASS | Cell references match the CSV rows. |
| HTML file is click-to-edit, print/save as PDF | shipped HTML | PASS | contenteditable present. |
| Quote maker builds PDF in browser | CLAUDE.md tool description | PASS | |
| No tax rate stated for any country | n/a | PASS | |
| Quote maker linked at most once | CLAUDE.md rule | FIXED | Had two links; removed the second (save-as-template section). The example link remains. |
| No invented stats, quotes, testimonials | n/a | PASS | |
| Product claims | product-facts.md | PASS | Only the free tool and footer line; one AppCta. |

## Notes
- Only one source, Australian, used for a global page. Claims are attributed to Australia, so acceptable.
- reviewBy 2027-06-03 is within 6 months. Left unchanged.
- Unresolved FAILs: 0. Article stays published.
- Still open from the writer report: no real .xlsx/.docx files, SANKAR marker, inbound links.
