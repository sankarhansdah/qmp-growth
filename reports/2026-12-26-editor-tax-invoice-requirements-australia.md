# Editor/linker report 2026-12-26: tax-invoice-requirements-australia (au)

Target "next": the highest-scoring open row was already drafted and fact-checked on this branch (keyword 25), so I finished it instead of starting another.

## Edit
- Article text left as is. Voice, banned phrases, en-AU spelling, title (57 chars) and description checked. Every cited number is unchanged.
- Frontmatter fix: `intent: how-to` is not in the content schema, and the build failed on it. Changed to `informational`.

## Links
- Out: /au/, quote template, construction quote template, quote maker (once), /templates/.
- In: added a contextual link in `quote-template-australia` and in `construction-quote-template`.
- link-map.json updated. `hreflangGroup` stays empty: no equivalent page exists in another market.
- `npm run build` passes (32 pages). `npm run check-links` reports all internal links OK.

## Ship
- Keyword row 25 set to `published`.
- unslop-ui not run: no components or layouts changed.

## Open for Sankar
- Example image `/images/examples/au/tax-invoice-requirements-australia.png` is not in the repo. `scripts/make-images` needs the live site and Playwright, so it was not run here. Confirm it renders before merge.
- The ATO page was unreadable (403), so no ATO-only rules are included. The article says so.
- Fill the field-experience marker about progress claims and chasing payment.
- Confirm the app labels documents "Tax invoice" and has an ABN field. The CTA claims neither.
