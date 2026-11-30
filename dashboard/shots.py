#!/usr/bin/env python3
"""Before/after screenshots of one page, with the changes highlighted.

  python shots.py BEFORE_URL AFTER_URL OUT_DIR

Prints JSON: {"status": "changed|new|same|style|error", "changes": [...], "pairs": [{"before": png, "after": png}],
             "after_only": [png], "error": "..."}

How changes are found: both pages are loaded on a phone-sized screen and their text blocks (headings,
paragraphs, list items, table cells, buttons, images) are compared. Blocks only in the new page get a green
outline, blocks only in the old page a red one. Up to 3 regions around the changes are cropped from each page,
lined up using the nearest unchanged block above the change. Google Analytics is blocked so screenshots
don't count as visits.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

VIEW = {"width": 390, "height": 844}
REGION_H = 900
MAX_REGIONS = 3

MARK_JS = r"""
([otherKeys, color]) => {
  const sel = 'main h1,main h2,main h3,main h4,main p,main li,main td,main th,main pre,main blockquote,main figcaption,main a.btn,main img,main summary,header a,footer a';
  const norm = s => (s || '').replace(/\s+/g, ' ').trim().toLowerCase();
  const els = [...document.querySelectorAll(sel)].filter(e => {
    const r = e.getBoundingClientRect();
    if (r.width === 0 || r.height === 0 || getComputedStyle(e).visibility === 'hidden') return false;
    if (e.tagName === 'IMG') return true;
    // skip containers whose text is fully made of child blocks (e.g. li with nested p)
    return !e.querySelector('p,li,td,h1,h2,h3,h4,pre,blockquote');
  });
  const key = e => e.tagName === 'IMG' ? 'img:' + (e.getAttribute('src') || '') : e.tagName + ':' + norm(e.innerText);
  const keys = els.map(key);
  if (otherKeys === null) return { keys };
  const other = new Set(otherKeys);
  const changed = [], anchors = [];
  els.forEach((e, i) => {
    const k = keys[i];
    if (!k || k.endsWith(':')) return;
    const r = e.getBoundingClientRect();
    const box = { y: r.top + scrollY, h: r.height, key: k, text: e.tagName === 'IMG' ? '[image] ' + (e.alt || '') : (e.innerText || '').trim().slice(0, 160) };
    if (other.has(k)) { anchors.push(box); return; }
    e.style.outline = `3px solid ${color}`;
    e.style.outlineOffset = '3px';
    e.style.background = color === '#16a34a' ? 'rgba(22,163,74,.10)' : 'rgba(220,38,38,.10)';
    e.style.borderRadius = '4px';
    changed.push(box);
  });
  return { keys, changed, anchors, height: document.documentElement.scrollHeight };
}
"""


def load(page, url):
    resp = page.goto(url, wait_until="networkidle", timeout=60000)
    page.wait_for_timeout(400)
    return resp.status if resp else 0


def regions(changed):
    out = []
    for b in sorted(changed, key=lambda b: b["y"]):
        if out and b["y"] < out[-1]["top"] + REGION_H - 120:
            continue
        out.append({"top": max(0, b["y"] - 140), "first": b})
        if len(out) >= MAX_REGIONS:
            break
    return out


def shot(page, top, height, path):
    page.screenshot(path=path, full_page=True,
                    clip={"x": 0, "y": top, "width": VIEW["width"], "height": max(200, min(REGION_H, height - top))})
    return path


def main():
    before_url, after_url, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    res = {"status": "error", "changes": [], "pairs": [], "after_only": []}
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport=VIEW, device_scale_factor=2, timezone_id="Asia/Kolkata",
                            user_agent="Mozilla/5.0 (Linux; Android 14) QMP-preview-bot")
        ctx.route("**/*", lambda r: r.abort() if any(h in r.request.url for h in
                  ("googletagmanager.com", "google-analytics.com", "analytics.google.com")) else r.continue_())
        pb, pa = ctx.new_page(), ctx.new_page()
        st_b = load(pb, before_url)
        st_a = load(pa, after_url)
        if st_a >= 400 or st_a == 0:
            res["error"] = f"new version returned HTTP {st_a}"
            print(json.dumps(res)); return
        if st_b >= 400 or st_b == 0:
            res["status"] = "new"
            h = pa.evaluate("document.documentElement.scrollHeight")
            res["after_only"] = [shot(pa, 0, h, f"{out}/after-top.png")]
            if h > 2 * REGION_H:
                res["after_only"].append(shot(pa, int(h * 0.45), h, f"{out}/after-mid.png"))
            print(json.dumps(res)); return
        kb = pb.evaluate(MARK_JS, [None, ""])["keys"]
        ka = pa.evaluate(MARK_JS, [None, ""])["keys"]
        after = pa.evaluate(MARK_JS, [kb, "#16a34a"])
        before = pb.evaluate(MARK_JS, [ka, "#dc2626"])
        seen, changes = set(), []
        for kind, src in (("added", after["changed"]), ("removed", before["changed"])):
            for c in src:
                if (kind, c["text"]) not in seen:
                    seen.add((kind, c["text"]))
                    changes.append({"kind": kind, "text": c["text"]})
        res["changes"] = changes[:16]
        if not after["changed"] and not before["changed"]:
            res["status"] = "style"   # same text: layout or styling change
            pair = {"before": shot(pb, 0, before["height"], f"{out}/before-1.png"),
                    "after": shot(pa, 0, after["height"], f"{out}/after-1.png")}
            if open(pair["before"], "rb").read() == open(pair["after"], "rb").read() and before["height"] == after["height"]:
                res["status"] = "same"
            else:
                res["pairs"].append(pair)
            print(json.dumps(res)); return
        res["status"] = "changed"
        anchors_b = {a["key"]: a["y"] for a in before["anchors"]}
        regs = regions(after["changed"]) or [{"top": max(0, before["changed"][0]["y"] - 140), "first": None}]
        for i, r in enumerate(regs, 1):
            top_a = r["top"]
            # line the old page up on the nearest unchanged block above this region
            anc = [a for a in after["anchors"] if a["y"] <= top_a + 140 and a["key"] in anchors_b]
            top_b = top_a + (anchors_b[anc[-1]["key"]] - anc[-1]["y"]) if anc else top_a
            res["pairs"].append({"before": shot(pb, max(0, top_b), before["height"], f"{out}/before-{i}.png"),
                                 "after": shot(pa, top_a, after["height"], f"{out}/after-{i}.png")})
        b.close()
    print(json.dumps(res))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(json.dumps({"status": "error", "error": f"{type(e).__name__}: {e}", "changes": [], "pairs": [], "after_only": []}))
