# Report: editor-linker, painting estimate template (us), 2026-12-21

- Description shortened (title 49 chars, description under 155). Removed a duplicate pre-1978 lead paragraph; the "Older homes" section now carries it. No numbers or cited facts changed.
- Added a contextual link to the article from free-estimate, construction-estimate, roofing and landscaping (the four `links_in` in link-map.json).
- Keyword row 38 set to `published`.
- `node scripts/check-links.mjs`: all internal links OK. `npm run build` in `site/`: passes (29 pages).
- Not run: unslop-ui (prose only). hreflang: no equivalent in another market.
- For Sankar: fill the `<!-- SANKAR -->` marker (electrical items a repaint touches); consider adding epa.gov to the allowlist for lead-safe details; the example PNG is rendered by `scripts/make-images` in the pipeline.
