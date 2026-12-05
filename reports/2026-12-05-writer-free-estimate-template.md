# Writer report 2026-12-05: free estimate template (us)

- Keyword id 54 set to `drafted`; target `/us/free-estimate-template/`.
- Files: article, `site/public/templates/us/free-estimate-template.csv`, `site/public/examples/us/free-estimate-template.json`, link-map entry, one link added in the electrical article.
- Example: bathroom vanity and faucet job. Materials $370.00 + 10% markup $37.00 = $407.00; labor 6 x $60 = $360.00; subtotal $767.00; 7% tax (illustrative) $53.69; total $820.69; 30% deposit $246.21; balance $574.48. Materials-only tax case: $28.49, total $795.49. Numbers chosen to avoid half-cent rounding.
- Sources re-opened with scripts/fetch-doc: NY repair/maintenance bulletin (markups sentence), TX Pub 94-116 (residential labor not taxable, lump-sum vs separated). TX page still dated 03/2007; flagged in the article.
- Template tax row accepts a "taxable amount" override so the materials-only case works.

## Notes for fact-check and Sankar
- The PNG is not created; scripts/make-images renders it.
- Left out as UNVERIFIED per brief: legal status of estimates, whether tax must show on an estimate, state home-improvement contract figures, claims about Word/Docs built-in templates. The article says these were not verified.
- The article does not link `/how-to-make-a-quotation/` (not checked for non-US terms).
- Real user questions (Reddit/PAA) were not collected in the brief; FAQ uses competitor-FAQ question wording only.
- CTA is the waitlist variant via `<AppCta>`; Play package ID still unset.
- Quote-maker link appears twice (example link plus the "fill in a form" line), the first being the required example link.
- unslop-ui not run: only Markdown prose was changed, no components.
- Formulas in the CSV were not run in a spreadsheet; the arithmetic was checked by hand.
