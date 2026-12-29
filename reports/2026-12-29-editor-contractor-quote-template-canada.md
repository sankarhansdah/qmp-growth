# Editor/linker 2026-12-29: contractor-quote-template-canada (ca)

Branch: agent/article/20261229-1000-next. Keyword row 30 set to `published` (fact-check had no unresolved FAILs).

## Done
- Edit pass: title 54 chars, description under 155. No banned phrases, en-CA spelling, no cross-market wording. Numbers and cited facts untouched.
- Removed a duplicate download link in the template section (the link at the top stays).
- Outbound links: Canada hub, how-to-make-a-quotation, templates page, quote maker (once, via the example link).
- `data/link-map.json` updated.
- `npm run build`: passes (35 pages). `node scripts/check-links.mjs`: all internal links OK.
- unslop-ui: not run; prose only, no component or layout changes.

## Not done
- No inbound links: this is the only Canada article, and other-market articles must not link in. The `/ca/` hub lists it.
- hreflangGroup `contractor-quote` is set, but no equivalent page exists in another market yet.
- `/images/examples/ca/contractor-quote-template-canada.png` does not exist (`scripts/make-images` needs approval unattended). Render it before merge or the image is broken.

## For Sankar
- One `<!-- SANKAR -->` marker: what contractors forget to exclude from a quote.
- Open from the brief: Semrush CA volume, and whether the app has a Canada GST/HST profile.
