# Editor + linker 2026-12-19: auto-repair-estimate-template (us)

- Target: keyword id 60, "auto repair estimate template" (320 volume, Semrush US 2026-12-09). Already drafted and fact-checked on this branch.
- Edit: no wording changes. Fact-checked numbers left intact. Title is 53 characters. Description is about 150 characters (not machine-counted; the check needed approval).
- Links out: US hub, free estimate template, electrical, HVAC, construction estimate, quote maker, /templates/.
- Links in added: construction-estimate-template and hvac-estimate-template (free-estimate-template already linked). `data/link-map.json` updated.
- Keyword row 60 set to `published`.
- `npm run build` passes (28 pages).

## Not done / for Sankar
- `scripts/check-links.mjs` and `scripts/make-images` needed approval, so were not run. The example PNG `site/public/images/examples/us/auto-repair-estimate-template.png` does not exist yet and the article references it. Run `scripts/make-images` and `node scripts/check-links.mjs` before merging.
- Not run: unslop-ui (no UI changes, only article content and the AppCta component use).
- Open items from the fact-check report remain: allowlist for state statute sites, and the CSV extra-work tax limitation.
- The `<!-- SANKAR -->` marker: optional electrical detail for auto jobs (charging-system checks, wiring repairs).
