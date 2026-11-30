# Editor + linker: in/quotation-format-for-electrical-work (2026-11-30, keyword 6)

- Fixed broken frontmatter: `description` and `market: in` were on one line, so the field would not parse. Split them. Title is 52 characters, description about 149.
- Edit pass: no cited fact or number changed. No banned phrases found; en-IN spelling.
- Links out: India hub (/in/). It is the only India article, so there are no related articles to link to or from. `data/link-map.json` already lists it; links_in stays empty.
- hreflang: no equivalent page in another market (group left empty).
- `npm run build` (10 pages) and `npm run check-links` pass.
- keywords.csv: status left as `drafted`, not `published`. Four SANKAR markers are open and the current GST rate for works contracts is unverified (the article says so). Sankar can flip it after review.
- Open for Sankar: the page is a CSV download, not Word/PDF as the brief outlined. The fact-checker reported the writer's commits on local `main`; check that `main` was not pushed.
