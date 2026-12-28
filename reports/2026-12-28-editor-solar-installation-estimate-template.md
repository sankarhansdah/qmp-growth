# Editor/linker 2026-12-28: solar-installation-estimate-template (us)

Branch: agent/article/20261228-1000-next. Keyword row 40 set to `published` (fact-check had no unresolved FAILs).

## Done
- Edit pass: title is 52 chars. Description is under 155. No banned phrases found, US spelling, numbers and quoted sources untouched.
- Removed the second quote-maker link (CLAUDE.md allows one per article; the example link stays).
- Inbound links added from: electrical, roofing and construction estimate templates.
- Outbound links: free-estimate, electrical, construction estimate, bid proposal, US hub, templates hub, quote maker.
- `data/link-map.json`: new entry, plus the solar link added to electrical, roofing and construction entries.
- `npm run build` in `site/`: passes (34 pages).
- unslop-ui: no component or layout changes, prose only; not run.

## Not done (needs approval in an unattended run)
- `scripts/make-images` was blocked. `/images/examples/us/solar-installation-estimate-template.png` does not exist, so the article shows a broken image until it is rendered. Render it before merge.
- `node scripts/check-links.mjs` was blocked (the path under `site/` does not exist; the script is in the repo root `scripts/`). Links were checked by hand against existing article files; all targets exist.
- hreflang: no equivalent page in another market.

## For Sankar
Three `<!-- SANKAR -->` markers remain: wire/conduit/disconnects labor, panel/service capacity checks, inspection and utility sign-off delays.
