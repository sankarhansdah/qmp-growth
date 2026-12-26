# Writer report 2026-12-26: tax invoice requirements australia (au)

- Wrote the article, the template CSV and the example JSON. The example image is rendered by the pipeline.
- Keyword row 25 set to drafted. link-map updated. links_in is empty: reciprocal links from the other AU pages and the /au/ hub are not added yet.
- Sources: business.gov.au how-to-invoice, re-read with fetch-doc. The page's list of required tax invoice details was truncated in the output, so the six-item list relies on the brief's VERIFIED row. The fact-checker must re-read it. The GST registration page comes from the brief (accessed 2026-12-01); recheck it.
- Added from the re-read: a non-registered business must give a receipt if the sale is over $75 or on request; an invalid invoice must be replaced; the buyer needs a valid tax invoice to claim GST credits.
- Excluded as UNVERIFIED: the ATO seven-detail list, mixed taxable/GST-free rules, the idea that an "Invoice" heading may qualify, and GST Act s29-70.
- The ATO page still returns 403 to fetch-doc.
- Open questions for Sankar: the ATO text and whether the buyer rule is "$1,000 or more" or "over $1000"; verbatim user questions; whether the app labels documents "Tax invoice" and has an ABN field (the CTA claims neither); field-experience marker left in the article.
- unslop-ui not run: only content changed, no site components.
