# Fact-check: quotation-format-for-electrical-work (in, keyword 6)

Date: 2026-11-30. Sources read with `scripts/fetch-doc` (WebFetch not used). Source: GST Council works-contract flyer (gstcouncil.gov.in, allowlisted).

## Process note
The writer's commits (03624a2, 7745d61) were on local `main`, not on `agent/article/20261130-2212-6`. I did not touch `main`. I copied the files onto this branch with `git checkout main -- <paths>` (cherry-pick needed approval). The runner or Sankar should check that local `main` is not pushed with these commits.

## Claims
| Claim | Source | Verdict | Note |
|---|---|---|---|
| Section 2(119) CGST Act definition (building ... renovation; transfer of property in goods) | GST Council flyer | PASS | Quote matches flyer text (ellipsis omits "alteration or commissioning"). Flyer is old; Act text not re-checked on indiacode.nic.in |
| Works contracts are a supply of services | flyer (Sch. II para 6(a)) | PASS | Matches |
| Rate is in serial 3 of Notification 11/2017-CT(Rate) | flyer | PASS | Pointer only; no rate stated in article |
| 18% GST | none | PASS (as labelled placeholder) | Not stated as fact. Current rate NOT verified (no primary notification text reachable) |
| CGST/SGST vs IGST depends on "where you and the client are" | flyer: place of supply for works contract is the location of the immovable property (s.12(3) IGST Act) | FIXED | Rewrote to say site location governs place of supply; example bullets and CSV labels no longer say "same state / other state" |
| CGST and SGST are each half the rate | not cited | PASS (layout/arithmetic) | Matches the 9% + 9% layout; not presented as a legal claim beyond the example |
| Worked example arithmetic | recomputed | PASS | 11,900 + 4,500 + 12,800 + 4,800 = 34,000; + 12,500 = 46,500; 2% = 930; taxable 45,570; 18% = 8,202.60; 4,101.30 each; total 53,772.60; 40% = 21,509.04; balance 32,263.56 |
| CSV formulas | read | PASS | Subtotal, discount, CGST/SGST, balance formulas are correct. IGST row is manual (labelled) |
| "Material prices move" and validity guidance (FAQ) | none | PASS | Trade advice, no statistics. Labelled as no fixed rule |
| Product claims (formulas, PDF, free) | product-facts.md | PASS | CTA is the waitlist variant. No unsupported QMP features named |
| Invented stats, quotes, testimonials | n/a | PASS | None found. Example numbers labelled illustrative |

## Remaining items
- Unresolved FAILs: 0. `published` is left as is.
- Current GST rate for electrical works contracts is unverified, and the article says so. A later run could confirm it from the consolidated Notification 11/2017-CT(Rate).
- Whether a quotation must show GST was not researched, and the article makes no claim about it.
- Four SANKAR placeholders are still open.
- `reviewBy` stays 2027-05-30 (within 6 months). Earlier re-check is advisable if the GST rate is confirmed.
- Open question for Sankar: this page is a CSV download, not Word or PDF as the brief's outline suggested.
