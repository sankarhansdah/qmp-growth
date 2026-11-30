#!/usr/bin/env python3
"""Read-only Google Analytics 4 reports for quotationmaker.pro (service account, Viewer role).

  scripts/ga4 pages   [--days 28] [--prev]    page views, users, engagement per page
  scripts/ga4 actions [--days 28] [--prev]    cta_view / cta_click / template_download per page
  scripts/ga4 sources [--days 28]             where visits come from (channel, source)
  scripts/ga4 countries [--days 28]           users by country
  scripts/ga4 raw --dims pagePath --metrics screenPageViews [--days 28]

Env: GSC_KEY (same service-account key as scripts/gsc), GA4_PROPERTY (default 566293824).
Output: JSON on stdout. Windows end yesterday; --prev gives the window before it, for comparison.
"""
import argparse
import datetime as dt
import json
import os
import sys

from google.oauth2 import service_account
from google.auth.transport.requests import AuthorizedSession

KEY = os.path.expanduser(os.environ.get("GSC_KEY", "~/.config/qmp/sa-searchconsole.json"))
PROPERTY = os.environ.get("GA4_PROPERTY", "566293824")
API = "https://analyticsdata.googleapis.com/v1beta"
SCOPE = "https://www.googleapis.com/auth/analytics.readonly"
ACTIONS = ["cta_view", "cta_click", "template_download", "quote_tool_start", "quote_tool_pdf"]


def window(days, prev):
    end = dt.date.today() - dt.timedelta(days=1)
    if prev:
        end -= dt.timedelta(days=days)
    return (end - dt.timedelta(days=days - 1)).isoformat(), end.isoformat()


def run(dims, metrics, days, prev=False, filt=None, limit=500, order=None):
    s = AuthorizedSession(service_account.Credentials.from_service_account_file(KEY, scopes=[SCOPE]))
    start, end = window(days, prev)
    body = {"dateRanges": [{"startDate": start, "endDate": end}],
            "dimensions": [{"name": d} for d in dims], "metrics": [{"name": m} for m in metrics], "limit": limit}
    if filt:
        body["dimensionFilter"] = filt
    if order:
        body["orderBys"] = [{"metric": {"metricName": order}, "desc": True}]
    r = s.post(f"{API}/properties/{PROPERTY}:runReport", json=body, timeout=60)
    if r.status_code >= 400:
        sys.stderr.write(f"HTTP {r.status_code}: {r.text}\n")
        sys.exit(1)
    res = r.json()
    rows = []
    for row in res.get("rows", []):
        d = {k: v["value"] for k, v in zip(dims, row.get("dimensionValues", []))}
        for k, v in zip(metrics, row.get("metricValues", [])):
            x = v["value"]
            d[k] = round(float(x), 4) if "." in x else int(x)
        rows.append(d)
    return {"property": PROPERTY, "start": start, "end": end, "rows": rows}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["pages", "actions", "sources", "countries", "raw"])
    p.add_argument("--days", type=int, default=28)
    p.add_argument("--prev", action="store_true")
    p.add_argument("--dims", default="pagePath")
    p.add_argument("--metrics", default="screenPageViews")
    a = p.parse_args()
    if a.cmd == "pages":
        out = run(["pagePath"], ["screenPageViews", "activeUsers", "engagementRate", "userEngagementDuration"],
                  a.days, a.prev, order="screenPageViews")
    elif a.cmd == "actions":
        out = run(["pagePath", "eventName"], ["eventCount"], a.days, a.prev,
                  filt={"filter": {"fieldName": "eventName", "inListFilter": {"values": ACTIONS}}}, order="eventCount")
    elif a.cmd == "sources":
        out = run(["sessionDefaultChannelGroup", "sessionSource"], ["sessions", "engagedSessions"], a.days, a.prev,
                  order="sessions")
    elif a.cmd == "countries":
        out = run(["country"], ["activeUsers", "sessions"], a.days, a.prev, order="activeUsers")
    else:
        out = run(a.dims.split(","), a.metrics.split(","), a.days, a.prev)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
