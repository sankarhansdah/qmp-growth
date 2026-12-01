# Writer report 2026-12-01: quote template australia (au, id 9)

- Drafted `site/src/content/articles/au/quote-template-australia.md` (published date set 2026-12-01; reviewBy 2027-05-31).
- Created `site/public/templates/au/quote-template-australia.csv` and `site/public/examples/au/quote-template-australia.json` (numbers match the article: $1,062.00 / $106.20 / $1,168.20; deposit $350.46; balance $817.74). PNG is rendered by scripts/make-images.
- keywords.csv row 9 set to `drafted`; link-map updated.

## Facts used
Only VERIFIED rows from the brief: business.gov.au display-prices (total price incl. GST; part price vs total prominence) and GST registration page ($75,000, 21 days, include GST once registered).

## Left out (UNVERIFIED in brief)
- business.qld.gov.au claims (ABN, expiry, show GST component, quote vs estimate): not on AU allowlist. Checklist items are framed as practical advice, not legal requirements; the quote-vs-estimate section was dropped with a one-line note.
- ATO tax invoice figures ($82.50, $1,000, 28 days): ATO page returned 403.
- "Only registered businesses charge GST": no primary sentence found; the page only says to set the GST rate to 0 and ask the ATO or a tax professional.

## Notes
- AppCta used with market/slug as in the India article; app unpublished, so the waitlist variant must apply (component behaviour not re-checked).
- unslop-ui not run: it applies to UI pages/components, and no site component changed.
- No fact-check agent run in this step; needs one before publish.
- Frontmatter has `published: 2026-12-01`, matching the other articles, but the PR gate is Sankar's.

## Open questions for Sankar
1. Add business.qld.gov.au to the AU allowlist? It would let us cover expiry, ABN and quote vs estimate.
2. Paste the ATO tax invoice page text (403 for our tools).
3. Add field experience at the SANKAR marker on variations.
