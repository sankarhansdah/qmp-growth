#!/usr/bin/env python3
"""Generate site images: a social preview card for every page, and an image of each article's worked example.

  scripts/make-images [--site URL] [--force] [--only market/slug]

- Social cards (1200x630): site/public/og/<market>/<slug>.png for articles, plus og/default.png.
  Made from an HTML template, so they always match the article title.
- Example images: for every site/public/examples/<market>/<slug>.json, the quote maker on --site
  (default https://quotationmaker.pro) is opened with that example filled in and the quote is captured to
  site/public/images/examples/<market>/<slug>.png. The same JSON gives the "open this example" link:
  /tools/quote-maker/#q=<base64url of the JSON>.
Existing files are kept unless --force. Prints what it made. Needs Playwright (installed with the dashboard).
"""
import argparse
import base64
import glob
import html
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_DIR = os.path.join(ROOT, "site")
MARKETS = {"us": "United States", "gb": "United Kingdom", "ca": "Canada", "au": "Australia", "in": "India", "ae": "UAE", "global": ""}

CARD = """<!doctype html><html><head><meta charset="utf-8"><style>
body{margin:0;width:1200px;height:630px;font-family:Inter,'Segoe UI',Roboto,Arial,sans-serif;background:#0b7a5c;color:#fff;display:flex}
.w{margin:56px;padding:56px;background:#fff;color:#14201c;border-radius:28px;flex:1;display:flex;flex-direction:column;position:relative;overflow:hidden}
.k{color:#0b7a5c;font-weight:700;font-size:28px;letter-spacing:.02em}
h1{font-size:{size}px;line-height:1.12;margin:22px 0 0;letter-spacing:-.02em;max-width:880px}
.b{margin-top:auto;display:flex;align-items:center;gap:16px;font-size:28px;font-weight:700}
.q{width:52px;height:52px;border-radius:12px;background:#0b7a5c;color:#fff;display:grid;place-items:center;font-size:28px}
.u{margin-left:auto;color:#4b5a55;font-weight:500}
.doc{position:absolute;right:-40px;top:70px;width:230px;height:300px;border:2px solid #dde4e1;border-radius:12px;background:#f6f8f7;transform:rotate(6deg)}
.doc i{display:block;height:12px;margin:22px 22px 0;background:#dde4e1;border-radius:6px}.doc i:first-child{width:60%;background:#0b7a5c}
</style></head><body><div class="w"><div class="doc"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<div class="k">{kicker}</div><h1>{title}</h1>
<div class="b"><span class="q">Q</span>Quotation Maker Pro<span class="u">quotationmaker.pro</span></div></div></body></html>"""


def front(path):
    txt = open(path, encoding="utf-8").read(6000)
    m = re.match(r"^---\n(.*?)\n---", txt, re.S)
    fm = {}
    for line in (m.group(1).splitlines() if m else []):
        mm = re.match(r"^(\w+):\s*(.*)$", line)
        if mm:
            fm[mm.group(1)] = mm.group(2).strip().strip('"\'')
    return fm


SITE_FOR_CARDS = None


def card(page, out, kicker, title):
    if SITE_FOR_CARDS:
        from urllib.parse import urlencode
        page.set_viewport_size({"width": 1200, "height": 630})
        page.goto(f"{SITE_FOR_CARDS.rstrip('/')}/og-card/?" + urlencode({"k": kicker, "t": title}), wait_until="networkidle")
        page.wait_for_function("document.documentElement.dataset.ready === '1'", timeout=15000)
        page.evaluate("document.fonts.ready")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        page.screenshot(path=out, type="png")
        return
    return card_inline(page, out, kicker, title)


def card_inline(page, out, kicker, title):
    size = 64 if len(title) < 50 else 54 if len(title) < 75 else 46
    doc = CARD.replace("{size}", str(size)).replace("{kicker}", html.escape(kicker)).replace("{title}", html.escape(title))
    page.set_viewport_size({"width": 1200, "height": 630})
    page.set_content(doc)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    page.screenshot(path=out, type="png")


def example_hash(data):
    state = {k: v for k, v in data.items() if k != "alt"}
    raw = json.dumps(state, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default=os.environ.get("QMP_SITE", "https://quotationmaker.pro"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--only", help="market/slug")
    a = ap.parse_args()
    global SITE_FOR_CARDS
    SITE_FOR_CARDS = a.site
    made = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(device_scale_factor=1, timezone_id="Asia/Kolkata")
        ctx.route("**/*", lambda r: r.abort() if any(h in r.request.url for h in
                  ("googletagmanager.com", "google-analytics.com", "challenges.cloudflare.com")) else r.continue_())
        page = ctx.new_page()
        default = os.path.join(SITE_DIR, "public", "og", "default.png")
        if a.force or not os.path.exists(default):
            card(page, default, "Free quote maker", "Make a professional quote in two minutes")
            made.append(default)
        for md in sorted(glob.glob(os.path.join(SITE_DIR, "src", "content", "articles", "*", "*.md"))):
            market = os.path.basename(os.path.dirname(md))
            fm = front(md)
            slug = fm.get("slug") or os.path.splitext(os.path.basename(md))[0]
            if a.only and a.only != f"{market}/{slug}":
                continue
            out = os.path.join(SITE_DIR, "public", "og", market, f"{slug}.png")
            if a.force or not os.path.exists(out):
                card(page, out, (MARKETS.get(market) or "Guide"), fm.get("title", slug))
                made.append(out)
        for ex in sorted(glob.glob(os.path.join(SITE_DIR, "public", "examples", "*", "*.json"))):
            market = os.path.basename(os.path.dirname(ex))
            slug = os.path.splitext(os.path.basename(ex))[0]
            if a.only and a.only != f"{market}/{slug}":
                continue
            out = os.path.join(SITE_DIR, "public", "images", "examples", market, f"{slug}.png")
            if not a.force and os.path.exists(out):
                continue
            data = json.load(open(ex, encoding="utf-8"))
            shot = ctx.new_page()  # fresh page: a hash-only change would not reload the tool
            shot.set_viewport_size({"width": 1280, "height": 900})
            shot.goto(f"{a.site.rstrip('/')}/tools/quote-maker/#q={example_hash(data)}", wait_until="networkidle")
            shot.wait_for_selector("#qm-doc .qm-total", timeout=20000)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            el = shot.locator("#qm-doc")
            el.evaluate("e => { e.style.boxShadow = 'none'; }")
            el.screenshot(path=out)
            shot.close()
            made.append(out)
        b.close()
    for m in made:
        print("made", os.path.relpath(m, ROOT))
    if not made:
        print("nothing to make (use --force to redo)")


if __name__ == "__main__":
    sys.exit(main())
