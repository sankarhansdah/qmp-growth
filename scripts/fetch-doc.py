#!/usr/bin/env python3
"""Fetch an official document (PDF or HTML) from a source on data/sources-allowlist.md and print its text.

  scripts/fetch-doc https://cbic-gst.gov.in/pdf/some-notification.pdf [--pages 1-5] [--grep "18%"]

Only GET requests to allowlisted official domains. Nothing is uploaded and nothing is saved in the repo.
"""
import argparse
import html
import io
import re
import sys
import urllib.parse
import urllib.request

ALLOWED_SUFFIXES = (
    # us
    ".gov", "irs.gov", "sba.gov", "ftc.gov", "streamlinedsalestax.org",
    # gb
    "gov.uk", "legislation.gov.uk",
    # ca
    "canada.ca", ".gc.ca", "gov.on.ca", "gov.bc.ca", "alberta.ca", "gov.mb.ca", "gov.sk.ca", "gouv.qc.ca",
    "gov.ns.ca", "gnb.ca", "gov.nl.ca", "princeedwardisland.ca",
    # au
    "ato.gov.au", "business.gov.au", "legislation.gov.au", "abr.gov.au", ".gov.au",
    # in
    "cbic-gst.gov.in", "cbic.gov.in", "gst.gov.in", "gstcouncil.gov.in", "incometax.gov.in", "egazette.gov.in",
    "indiacode.nic.in", ".gov.in", ".nic.in",
    # ae
    "tax.gov.ae", "u.ae", "mof.gov.ae",
    # eu / standards
    "europa.eu", "iso.org", "developer.android.com", "support.google.com",
)


def allowed(host):
    host = host.lower().rstrip(".")
    for s in ALLOWED_SUFFIXES:
        if s.startswith("."):
            if host.endswith(s):
                return True
        elif host == s or host.endswith("." + s):
            return True
    return False


def pdf_text(data, pages):
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("pypdf is not installed: ~/.venvs/qmp/bin/pip install pypdf")
    r = PdfReader(io.BytesIO(data))
    n = len(r.pages)
    lo, hi = 1, n
    if pages:
        a, _, b = pages.partition("-")
        lo, hi = int(a), int(b or a)
    out = [f"[PDF, {n} pages; showing {lo}-{min(hi, n)}]"]
    for i in range(lo - 1, min(hi, n)):
        out.append(f"\n--- page {i + 1} ---\n" + (r.pages[i].extract_text() or ""))
    return "\n".join(out)


def html_text(data):
    t = data.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?i)<br\s*/?>|</(p|div|li|tr|h\d)>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n\n", t)).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--pages", help="PDF page range, e.g. 1-5")
    ap.add_argument("--grep", help="only print lines containing this text (case-insensitive), with context")
    a = ap.parse_args()
    u = urllib.parse.urlparse(a.url)
    if u.scheme not in ("http", "https") or not u.hostname or not allowed(u.hostname):
        sys.exit(f"refused: {u.hostname} is not an allowlisted official source (data/sources-allowlist.md)")
    req = urllib.request.Request(a.url, headers={"User-Agent": "Mozilla/5.0 (QMP fact-check; +https://quotationmaker.pro)"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        final = urllib.parse.urlparse(resp.geturl())
        if not final.hostname or not allowed(final.hostname):
            sys.exit(f"refused: redirected to {final.hostname}")
        data = resp.read(40_000_000)
        ctype = resp.headers.get("Content-Type", "")
    text = pdf_text(data, a.pages) if ("pdf" in ctype.lower() or data[:5] == b"%PDF-") else html_text(data)
    if a.grep:
        lines = text.splitlines()
        hits = [i for i, l in enumerate(lines) if a.grep.lower() in l.lower()]
        keep = sorted({j for i in hits for j in range(max(0, i - 2), min(len(lines), i + 3))})
        text = "\n".join(lines[j] for j in keep) or f"(no lines contain {a.grep!r})"
    print(f"SOURCE: {resp.geturl()}\n")
    print(text[:150_000])


if __name__ == "__main__":
    main()
