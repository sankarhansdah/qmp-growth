# Editor/linker 2026-12-30: how-to-make-a-quotation (global, refresh)

- Description shortened from 162 to 152 characters (limit 155). Title is 59 characters.
- Voice and banned-phrase check: clean. No numbers or cited facts changed.
- `node scripts/check-links.mjs`: all internal links OK. `npm run build` in `site/`: passes, 35 pages.
- link-map.json already lists the inbound links added by the writer (hubs, templates page, quote maker, US/AU pages).
- No hreflang equivalent for this global page.

## Open for Sankar
- Example image `site/public/images/examples/global/how-to-make-a-quotation.png` is not in the repo. `scripts/make-images` needs the live quote maker, so it could not run here. Run it after deploy, or the image on the page will be broken.
- SANKAR marker on exclusions and contingency is still open.
- unslop-ui was not run separately; this refresh changed only prose and one-line link edits in Astro templates.
