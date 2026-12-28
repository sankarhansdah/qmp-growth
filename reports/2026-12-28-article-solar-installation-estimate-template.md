# Writer report 2026-12-28: solar installation estimate template (us)

Branch: agent/article/20261228-1000-next. Keyword row 40 set to `drafted`.

## Files
- `site/src/content/articles/us/solar-installation-estimate-template.md`
- `site/public/templates/us/solar-installation-estimate-template.csv` (formulas: kW, line totals, tax, total, $/W, payments)
- `site/public/examples/us/solar-installation-estimate-template.json` (total $17,130.00; PNG to be rendered by scripts/make-images)

## Facts used (from brief, re-read this run)
- IRS 25D: no credit for expenditures after 12/31/2025; counted at completion of installation (brief, fetched 2026-12-28).
- NY Tax Dept solar bulletin: exemption wording re-confirmed with scripts/fetch-doc.
- FTC Cooling-Off Rule: summary sentence re-confirmed; exceptions not elaborated.
- Dropped: WA (partial), panel upgrade costs, $/W benchmarks, warranties, interconnection, NEC, validity/deposit norms (labelled illustrative or omitted).

## Arithmetic checked
Equipment 10,200; labor 5,680; +650 +600 = 17,130. $/W 2.14. Hypothetical 6% tax: 612 → 17,742 → $2.22/W. Payments 3,426 + 8,565 + 5,139 = 17,130.

## Open for Sankar / next agent
- Three `<!-- SANKAR -->` markers (wire/conduit/disconnects, panel/service capacity, inspection delays). `experience-notes.md` is empty.
- Fact-check agent has not run yet; page is `drafted`, not `published`.
- unslop-ui not run (prose-only change, no component edits).
- CTA uses the AppCta component; waitlist variant until PACKAGE_ID is set.
- link-map.json not updated; inbound links from electrical/free/construction templates and /templates/ still to add.
- Six unread SERP pages from the brief were not read; volume unconfirmed; no Reddit wording.
- Unrelated: the commit should not open a PR (per instructions).
