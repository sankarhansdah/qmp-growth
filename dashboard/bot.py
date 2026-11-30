"""Telegram command center for the QMP growth agents.

Started by dashboard/server.py when TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID are set
(~/.config/qmp/telegram.env, written by scripts/telegram-setup). Uses long polling, so it needs
no webhook or open port. Only the one configured chat can use it; every action is audited.
"""
import json
import os
import re
import subprocess
import threading
import tempfile
import time
import uuid
import urllib.parse
import urllib.request

API = "https://api.telegram.org/bot{token}/{method}"

ALIASES = {
    "article": "pipeline-next", "articles": "pipeline-next", "pipeline": "pipeline-next", "next": "pipeline-next",
    "refresh": "pipeline-refresh",
    "gsc": "06-search-console-monitor", "searchconsole": "06-search-console-monitor", "monitor": "06-search-console-monitor",
    "keywords": "01-keyword-research", "keyword": "01-keyword-research",
    "aso": "07-aso", "playstore": "07-aso", "listing": "07-aso",
    "design": "08-site-design",
}

HELP = """<b>QMP command center</b>

<b>See</b>
/status: what's running, what's next
/articles: published articles + Google status
/prs: open pull requests
/runs: last runs and results
/last: full summary of the latest run
/google: index + sitemap status (add <code>check</code> to re-check now)

<b>Do</b>
/run article [keyword id]: write an article
/run refresh | gsc | keywords | aso | design
/run gsc focus on UK: extra instructions after the name
/stop: stop the current run
/pause article · /resume article (also gsc, keywords, aso, refresh)
/merge 12 · /close 12: a pull request
/shots 12: before/after screenshots of what a PR changes on the site

Or just write normally ("how did last week go?", "why did the run fail?", "write about plumbing quotes next"). I'll answer from the repo, reports and run logs, and suggest the command to send for anything that changes things.

You also get messages when a run starts, finishes or fails, a PR needs you, an article goes live, or Google indexes a page."""


def esc(s):
    return str(s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ago(ts):
    if not ts:
        return "never"
    s = max(0, int(time.time() - ts))
    if s < 3600:
        return f"{s // 60}m ago"
    if s < 86400:
        return f"{s // 3600}h ago"
    return f"{s // 86400}d ago"


def until(ts):
    if not ts:
        return "-"
    s = int(ts - time.time())
    if s <= 0:
        return "now"
    d, h, m = s // 86400, s % 86400 // 3600, s % 3600 // 60
    return f"in {d}d {h}h" if d else f"in {h}h {m}m" if h else f"in {m}m"


class Bot:
    def __init__(self, srv, token, chat_id):
        self.s = srv
        self.token = token
        self.chat = str(chat_id)
        self.offset = 0
        self.convo = []
        self.ai_busy = threading.Event()
        self.pending = {}  # chat confirmation: action -> (fn, expires)
        self.state_path = srv.rp("state", "bot.json")

    # ---------- telegram ----------
    def call(self, method, timeout=40, **params):
        data = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None}).encode()
        req = urllib.request.Request(API.format(token=self.token, method=method), data=data)
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.loads(r.read())

    def say(self, text):
        for i in range(0, len(text), 3900):
            try:
                self.call("sendMessage", chat_id=self.chat, text=text[i:i + 3900], parse_mode="HTML",
                          disable_web_page_preview="true", timeout=20)
            except Exception as e:
                print("telegram send failed:", e)

    # ---------- commands ----------
    def name(self, key):
        return self.s.AGENTS.get(key, (key,))[0]

    def cmd_status(self, args):
        c = self.s.current()
        lines = []
        if c:
            stage = dict(self.s.STAGES).get(c.get("stage"), c.get("stage"))
            lines.append(f"<b>Running:</b> {esc(self.name(c.get('kind')))}, stage {esc(stage)}, started {ago(c.get('started'))}")
        else:
            lines.append("<b>Idle.</b> No agent is running.")
        ag = [a for a in self.s.agents_view() if a.get("next")]
        ag.sort(key=lambda a: a["next"])
        if ag:
            lines.append("\n<b>Next up</b>")
            for a in ag[:4]:
                lines.append(f"• {esc(a['name'])} {until(a['next'])}")
        paused = [a["name"] for a in self.s.agents_view() if a.get("paused")]
        if paused:
            lines.append("\n<b>Paused:</b> " + esc(", ".join(paused)))
        p = self.s.prs()
        if p.get("open"):
            lines.append(f"\n<b>Open PRs:</b> {len(p['open'])} (/prs)")
        arts = [a for a in self.s.articles() if a.get("url")]
        lines.append(f"<b>Articles live:</b> {len(arts)} (/articles)")
        return "\n".join(lines)

    def cmd_articles(self, args):
        arts = self.s.articles()
        urls = self.s.gsc_state().get("urls", {})
        if not arts:
            return "No articles on the site yet."
        out = [f"<b>Articles ({len(arts)})</b>"]
        for a in arts[:25]:
            if not a.get("url"):
                out.append(f"• {esc(a['title'])} ({a['market'].upper()}), not live: draft")
                continue
            r = urls.get(a["url"]) or {}
            g = "indexed" if r.get("verdict") == "PASS" else (r.get("coverage") or "not checked")
            out.append(f"• <a href=\"{esc(a['url'])}\">{esc(a['title'])}</a> ({a['market'].upper()})\n  Google: {esc(g)}")
        return "\n".join(out)

    def cmd_prs(self, args):
        p = self.s.prs()
        if not p.get("ok"):
            return "Couldn't reach GitHub."
        if not p["open"]:
            return "No open pull requests."
        out = ["<b>Open pull requests</b>"]
        for x in p["open"]:
            tag = " (draft, needs you)" if x.get("isDraft") else ""
            ck = {"pass": "checks ✓", "fail": "checks ✗", "pending": "checks running"}.get(x.get("checks"), "")
            out.append(f"• <a href=\"{esc(x['url'])}\">#{x['number']} {esc(x['title'])}</a>{tag} {ck}")
        out.append("\n/merge N or /close N")
        return "\n".join(out)

    def cmd_runs(self, args):
        h = self.s.history(6)
        if not h:
            return "No runs yet."
        out = ["<b>Last runs</b>"]
        for r in h:
            res = "OK" if r["ok"] else "FAILED"
            pr = f" · <a href=\"{esc(r['pr'])}\">PR</a>" if r.get("pr") else ""
            out.append(f"• {esc(self.name(r['kind']))}: <b>{res}</b>, {ago(r['started'])}{pr}")
            if not r["ok"]:
                bad = next((s for s in r["stages"] if not s.get("ok")), None)
                if bad and bad.get("summary"):
                    out.append(f"  <i>{esc(bad['summary'][:300])}</i>")
        return "\n".join(out)

    def cmd_google(self, args):
        if args and args[0].lower() in ("check", "recheck", "now"):
            started = self.s.gsc_refresh(force=True)
            return "Checking Google now. I'll message you when it changes." if started else "A check is already running."
        g = self.s.gsc_state()
        urls = g.get("urls", {})
        home = urls.get(self.s.SITE_URL + "/") or {}
        sm = (g.get("sitemaps") or [{}])[0]
        idx = sum(1 for r in urls.values() if r.get("verdict") == "PASS")
        lines = [f"<b>Google</b> (checked {ago(g.get('checked'))})",
                 f"Indexed pages checked: {idx} of {len(urls)}",
                 f"Home page: {esc(home.get('coverage') or 'not checked')}"]
        if sm:
            lines.append(f"Sitemap: {sm.get('errors', '0')} errors, last read {esc((sm.get('lastDownloaded') or '-')[:10])}")
        lines.append("\n/google check to re-check now")
        return "\n".join(lines)

    def resolve(self, word):
        w = (word or "").lower().strip("/")
        if w in self.s.RUNNABLE or w in self.s.AGENTS:
            return w
        return ALIASES.get(w)

    def cmd_run(self, args):
        if not args:
            return "Which one? /run article, /run gsc, /run keywords, /run aso, /run design, /run refresh"
        key = self.resolve(args[0])
        if not key or key not in self.s.RUNNABLE:
            return f"I don't know the agent '{esc(args[0])}'. Try /help."
        arg = extra = None
        rest = args[1:]
        if key == "pipeline-next" and rest and rest[0].isdigit():
            arg = rest.pop(0)
        if rest and key not in ("pipeline-next", "pipeline-refresh"):
            extra = " ".join(rest)
        try:
            self.s.run_agent(key, arg, extra)
        except Exception as e:
            return f"Couldn't start: {esc(e)}"
        self.s.audit("telegram", "run", f"{key} {arg or ''} {extra or ''}".strip())
        return f"Started <b>{esc(self.name(key))}</b>{' for keyword ' + arg if arg else ''}. I'll message you when it finishes."

    def confirm(self, action, text, fn):
        self.pending = {action: (fn, time.time() + 120)}
        return f"{text}\nReply <b>/yes</b> within 2 minutes to confirm."

    def cmd_yes(self, args):
        now = time.time()
        for action, (fn, exp) in list(self.pending.items()):
            self.pending = {}
            if exp < now:
                return "That confirmation expired. Send the command again."
            try:
                return fn()
            except Exception as e:
                return f"Failed: {esc(e)}"
        return "Nothing to confirm."

    def cmd_stop(self, args):
        c = self.s.current()
        if not c and not self.s.busy():
            return "Nothing is running."
        def go():
            self.s.stop_run()
            self.s.audit("telegram", "stop", c.get("kind") if c else "")
            return "Stopped."
        return self.confirm("stop", f"Stop <b>{esc(self.name(c.get('kind')) if c else 'the current run')}</b>? Unpushed work is lost.", go)

    def _sched(self, args, enabled):
        if not args:
            return "Which one? e.g. /pause article"
        key = self.resolve(args[0])
        if not key:
            return f"I don't know '{esc(args[0])}'."
        try:
            self.s.set_schedule(key, enabled)
        except Exception as e:
            return f"Couldn't change the schedule: {esc(e)}"
        self.s.audit("telegram", "resume" if enabled else "pause", key)
        return f"{esc(self.name(key))} schedule {'resumed' if enabled else 'paused'}."

    def cmd_pause(self, args):
        return self._sched(args, False)

    def cmd_resume(self, args):
        return self._sched(args, True)

    def _pr(self, args, action):
        if not args or not args[0].lstrip("#").isdigit():
            return f"Which PR? e.g. /{action} 12"
        n = int(args[0].lstrip("#"))
        pr = next((p for p in self.s.prs().get("open", []) if p["number"] == n), None)
        if not pr:
            return f"PR #{n} isn't open."
        def go():
            msg = self.s.pr_action(n, action)
            self.s.audit("telegram", "pr", msg)
            return f"PR {esc(msg)}." + (" It goes live in a minute or two." if action == "merge" else "")
        verb = "Merge (publishes it)" if action == "merge" else "Close without merging"
        warn = "\nChecks are failing on this PR." if pr.get("checks") == "fail" else ""
        return self.confirm(action, f"{verb}: <b>#{n} {esc(pr['title'])}</b>?{warn}", go)

    def cmd_merge(self, args):
        return self._pr(args, "merge")

    def cmd_close(self, args):
        return self._pr(args, "close")

    def cmd_help(self, args):
        return HELP


    # ---------- plain-language chat (read-only Claude) ----------
    def claude_env(self):
        env = os.environ.copy()
        for f in ("~/.config/qmp/env",):
            try:
                for line in open(os.path.expanduser(f)):
                    m = re.match(r"\s*(?:export\s+)?([A-Z_][A-Z0-9_]*)=(.*)", line)
                    if m:
                        env[m.group(1)] = m.group(2).strip().strip('"\'')
            except OSError:
                pass
        home = os.path.expanduser("~")
        env["PATH"] = f"{home}/.local/bin:{home}/.npm-global/bin:/usr/local/bin:/usr/bin:/bin:" + env.get("PATH", "")
        return env

    def chat_ai(self, text):
        try:
            self.call("sendChatAction", chat_id=self.chat, action="typing", timeout=10)
        except Exception:
            pass
        try:
            snap = {
                "now": time.strftime("%Y-%m-%d %H:%M %Z"),
                "current_run": {k: v for k, v in (self.s.current() or {}).items() if k in ("kind", "stage", "started", "stages_done")} or None,
                "recent_runs": [{"kind": r["kind"], "ok": r["ok"], "started": r["started"], "pr": r.get("pr"),
                                 "failed_stage_summary": next((x.get("summary", "")[:400] for x in r["stages"] if not x.get("ok")), None)}
                                for r in self.s.history(8)],
                "schedule": [{"agent": a["name"], "key": a["key"], "next": a.get("next"), "paused": a.get("paused")} for a in self.s.agents_view()],
                "open_prs": [{"n": x["number"], "title": x["title"], "draft": x.get("isDraft"), "checks": x.get("checks")} for x in self.s.prs().get("open", [])],
                "articles": [{"title": a["title"], "url": a["url"], "market": a["market"],
                              "google": (self.s.gsc_state().get("urls", {}).get(a["url"] or "", {}) or {}).get("coverage")} for a in self.s.articles()],
            }
        except Exception as e:
            snap = {"error": f"status unavailable: {e}"}
        history = "\n".join(f"{who}: {msg}" for who, msg in self.convo[-8:])
        prompt = f"""You are the Telegram assistant for Sankar's QMP growth agents (this repo). Answer his message.

Live status (JSON, timestamps are unix seconds):
{json.dumps(snap, default=str)[:12000]}

Recent conversation:
{history or "(none)"}

Sankar: {text}

Rules:
- Live data: `scripts/ga4 pages|actions|sources|countries [--days N] [--prev]` (Google Analytics: views,
  engagement, app-box views/clicks, template downloads; data starts 2026-11-30) and
  `scripts/gsc query --days N [--dims page,query]` / `scripts/gsc inspect --url URL` (Google Search).
  Run these when he asks about traffic, rankings or what converts; those are the only commands you can run.
- Read-only. You can read files here (reports/, data/keywords.csv, briefs/, site/src/content/articles/,
  logs/runs/<run_id>/<stage>.jsonl, state/history.jsonl, CLAUDE.md, agents/). You cannot change anything.
- If he wants something done, give the exact command for him to send, on its own line. Commands:
  /run article [keyword_id] · /run refresh|gsc|keywords|aso|design [extra instructions] · /stop ·
  /pause <article|refresh|gsc|keywords|aso> · /resume <...> · /merge N · /close N · /google check.
  To change what gets written next, point him to the keyword id in data/keywords.csv for /run article <id>.
- Reply for a phone screen: short, plain text, no markdown tables or headers, max ~12 lines.
  Use real numbers from files. If you don't know, say so; never invent data.
"""
        try:
            r = subprocess.run(
                ["claude", "-p", prompt, "--model", "sonnet", "--output-format", "text",
                 "--setting-sources", "user", "--strict-mcp-config",
                 "--allowedTools", "Read", "Grep", "Glob", "Bash(scripts/ga4:*)", "Bash(scripts/gsc query:*)",
                 "Bash(scripts/gsc inspect:*)", "Bash(scripts/gsc sitemaps:*)",
                 "--disallowedTools", "Edit", "Write", "WebFetch", "WebSearch", "NotebookEdit"],
                cwd=self.s.REPO, env=self.claude_env(), capture_output=True, text=True, timeout=300)
            reply = (r.stdout or "").strip() or ("Claude didn't answer: " + (r.stderr or "").strip()[-300:])
        except subprocess.TimeoutExpired:
            reply = "That took too long. Try a narrower question, or use /status, /runs, /articles."
        except Exception as e:
            reply = f"Couldn't reach Claude: {e}"
        self.convo.append(("Sankar", text[:800]))
        self.convo.append(("You", reply[:800]))
        self.convo = self.convo[-12:]
        self.s.audit("telegram", "chat", text[:120])
        self.say(esc(reply))

    def handle(self, text):
        parts = text.strip().split()
        if not parts:
            return HELP
        if not parts[0].startswith("/") and parts[0].lower() not in ("yes", "y"):
            if self.ai_busy.is_set():
                return "Still working on your last message, one moment."
            def run():
                self.ai_busy.set()
                try:
                    self.chat_ai(text)
                finally:
                    self.ai_busy.clear()
            threading.Thread(target=run, daemon=True).start()
            return None
        cmd = parts[0].split("@")[0].lstrip("/").lower()
        fn = getattr(self, "cmd_" + {"start": "help", "y": "yes", "confirm": "yes", "index": "google",
                                     "gsc": "google", "pr": "prs", "history": "runs"}.get(cmd, cmd), None)
        if not fn:
            return "I didn't get that. /help lists what I can do."
        return fn(parts[1:])

    def poll(self):
        while True:
            try:
                res = self.call("getUpdates", offset=self.offset, timeout=50, allowed_updates='["message"]')
                for u in res.get("result", []):
                    self.offset = u["update_id"] + 1
                    m = u.get("message") or {}
                    if str((m.get("chat") or {}).get("id")) != self.chat:
                        continue  # ignore everyone else
                    text = m.get("text") or ""
                    try:
                        reply = self.handle(text)
                    except Exception as e:
                        reply = f"Something went wrong: {esc(type(e).__name__)}: {esc(e)}"
                    if reply:
                        self.say(reply)
            except Exception as e:
                print("telegram poll:", e)
                time.sleep(10)

    # ---------- alerts ----------
    def load_state(self):
        try:
            with open(self.state_path) as f:
                return json.load(f)
        except Exception:
            return None

    def save_state(self, st):
        tmp = self.state_path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(st, f)
        os.replace(tmp, self.state_path)

    def snapshot(self):
        cur = self.s.current()
        runs = self.s.history(15)
        p = self.s.prs()
        urls = self.s.gsc_state().get("urls", {})
        return {
            "current": cur.get("run_id") if cur else None,
            "current_kind": cur.get("kind") if cur else None,
            "current_stage": cur.get("stage") if cur else None,
            "runs": {r["run_id"]: r["ok"] for r in runs if r.get("ended")},
            "open": {str(x["number"]): {"title": x["title"], "url": x["url"], "draft": x.get("isDraft")} for x in p.get("open", [])} if p.get("ok") else None,
            "merged": [x["number"] for x in p.get("merged", [])] if p.get("ok") else None,
            "indexed": sorted(u for u, r in urls.items() if r.get("verdict") == "PASS"),
        }

    def watch(self):
        prev = self.load_state()
        while True:
            try:
                now = self.snapshot()
                if prev:
                    self.diff(prev, now)
                if now.get("open") is None and prev:
                    now["open"], now["merged"] = prev.get("open"), prev.get("merged")
                self.save_state(now)
                prev = now
            except Exception as e:
                print("telegram watch:", e)
            time.sleep(60)


    # ---------- before/after screenshots for website PRs ----------
    def send_photos(self, items):
        """items: list of (png_path, caption). Sent as one album (max 10)."""
        items = [(p, c) for p, c in items if p and os.path.exists(p)][:10]
        if not items:
            return
        if len(items) == 1:
            method, media = "sendPhoto", None
        else:
            method = "sendMediaGroup"
            media = [{"type": "photo", "media": f"attach://f{i}", "caption": c[:1000], "parse_mode": "HTML"}
                     for i, (_, c) in enumerate(items)]
        bound = uuid.uuid4().hex
        parts = []

        def field(name, value):
            parts.append(f"--{bound}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n{value}\r\n".encode())

        field("chat_id", self.chat)
        if media:
            field("media", json.dumps(media))
        else:
            field("caption", items[0][1][:1000])
            field("parse_mode", "HTML")
        for i, (path, _) in enumerate(items):
            name = "photo" if not media else f"f{i}"
            with open(path, "rb") as f:
                data = f.read()
            parts.append(f"--{bound}\r\nContent-Disposition: form-data; name=\"{name}\"; filename=\"{i}.png\"\r\n"
                         f"Content-Type: image/png\r\n\r\n".encode() + data + b"\r\n")
        parts.append(f"--{bound}--\r\n".encode())
        req = urllib.request.Request(API.format(token=self.token, method=method), data=b"".join(parts),
                                     headers={"Content-Type": f"multipart/form-data; boundary={bound}"})
        try:
            urllib.request.urlopen(req, timeout=120).read()
        except Exception as e:
            print("telegram photos failed:", e)

    def pages_for(self, files):
        mp = self.s.MARKET_PATH
        pages, layout = [], False
        for f in files:
            m = re.match(r"site/src/content/articles/(\w+)/([\w-]+)\.mdx?$", f)
            if m and m.group(1) in mp:
                pages.append(f"/{mp[m.group(1)]}/{m.group(2)}/")
            elif f == "site/src/pages/index.astro":
                pages.append("/")
            elif re.match(r"site/src/pages/\[market\]/index\.astro$", f):
                pages.append("/us/")
            elif m2 := re.match(r"site/src/pages/([\w-]+)/index\.astro$", f):
                pages.append(f"/{m2.group(1)}/")
            elif re.match(r"site/src/(components|layouts|styles|lib)/", f) or f.startswith("site/astro.config"):
                layout = True
        if layout:
            arts = [a["url"].replace(self.s.SITE_URL, "") for a in self.s.articles() if a.get("url")]
            pages += ["/"] + arts[:1]
        out = []
        for p in pages:
            if p not in out:
                out.append(p)
        return out[:3]

    def preview_url(self, slug, sha):
        runs = self.s.gh_api([f"repos/{slug}/commits/{sha}/check-runs?per_page=50"]).get("check_runs", [])
        cf = next((r for r in runs if "cloudflare" in r.get("name", "").lower()), None)
        if not cf or cf.get("status") != "completed":
            return None, "pending"
        if cf.get("conclusion") != "success":
            return None, "failed"
        out = cf.get("output") or {}
        urls = re.findall(r"https://[a-z0-9.-]+\.pages\.dev", (out.get("summary") or "") + (out.get("text") or ""))
        return (urls[0] if urls else None), ("ok" if urls else "nourl")

    def shoot_pr(self, n):
        slug = self.s.repo_slug()
        pr = self.s.gh_api([f"repos/{slug}/pulls/{n}"])
        if pr.get("state") != "open":
            return "done"
        files = [f["filename"] for f in self.s.gh_api([f"repos/{slug}/pulls/{n}/files?per_page=100"])]
        pages = self.pages_for(files)
        if not pages:
            return "done"  # no visible website change
        base, why = self.preview_url(slug, pr["head"]["sha"])
        if why == "pending":
            return "wait"
        if not base:
            self.say(f"📸 #{n}: couldn't get a preview of this PR (Cloudflare build {why}), so no screenshots.")
            return "done"
        py = os.path.expanduser("~/.venvs/qmp/bin/python")
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots.py")
        tmp = tempfile.mkdtemp(prefix="qmp-shots-")
        intro = [f"📸 <b>#{n} {esc(pr['title'])}</b>: what changes on the site", ""]
        albums = []
        for i, page in enumerate(pages):
            try:
                r = subprocess.run([py, script, self.s.SITE_URL + page, base + page, f"{tmp}/{i}"],
                                   capture_output=True, text=True, timeout=180)
                res = json.loads(r.stdout.strip().splitlines()[-1])
            except Exception as e:
                res = {"status": "error", "error": str(e)}
            label = esc(page)
            if res["status"] == "new":
                intro.append(f"🆕 <b>{label}</b>: new page")
                albums.append([(p, f"🆕 New page {label}" if j == 0 else "") for j, p in enumerate(res["after_only"])])
            elif res["status"] == "changed":
                intro.append(f"✏️ <b>{label}</b>")
                for c in res["changes"][:8]:
                    intro.append(f"  {'➕' if c['kind'] == 'added' else '➖'} {esc(c['text'][:120])}")
                items = []
                for j, pair in enumerate(res["pairs"]):
                    items.append((pair["before"], f"Before {label} ({j + 1}/{len(res['pairs'])}, red = removed)"))
                    items.append((pair["after"], f"After {label} ({j + 1}/{len(res['pairs'])}, green = new)"))
                albums.append(items)
            elif res["status"] == "same":
                continue
            elif res["status"] == "style":
                intro.append(f"🎨 <b>{label}</b>: same text, layout or styling changed")
                albums.append([(res["pairs"][0]["before"], f"Before {label}"), (res["pairs"][0]["after"], f"After {label}")])
            else:
                intro.append(f"⚠️ <b>{label}</b>: couldn't screenshot ({esc(res.get('error', 'unknown'))})")
        if len(intro) == 2:
            return "done"  # nothing visible changed
        intro.append(f"\nPreview: {esc(base)}")
        self.say("\n".join(intro))
        for items in albums:
            self.send_photos(items)
        subprocess.run(["rm", "-rf", tmp])
        return "done"

    def shots_loop(self):
        st_path = self.s.rp("state", "bot-shots.json")
        try:
            st = json.load(open(st_path))
        except Exception:
            st = {"done": [], "first_seen": {}}
        if not st.get("init"):
            # don't screenshot PRs that were already open when this feature was installed
            st["done"] = [x["number"] for x in self.s.prs().get("open", [])]
            st["init"] = True
        while True:
            try:
                for x in self.s.prs().get("open", []):
                    n = x["number"]
                    if n in st["done"]:
                        continue
                    first = st["first_seen"].setdefault(str(n), time.time())
                    status = self.shoot_pr(n)
                    if status == "done" or time.time() - first > 3600:
                        st["done"].append(n)
                st["done"] = st["done"][-200:]
                with open(st_path, "w") as f:
                    json.dump(st, f)
            except Exception as e:
                print("telegram shots:", e)
            time.sleep(90)

    def cmd_shots(self, args):
        if not args or not args[0].lstrip("#").isdigit():
            return "Which PR? e.g. /shots 12"
        n = int(args[0].lstrip("#"))
        threading.Thread(target=lambda: self.shoot_pr(n) == "wait" and self.say(f"#{n} is still building its preview. Try again in a minute."),
                         daemon=True).start()
        return f"Taking before/after screenshots for #{n}…"

    def stage_name(self, st):
        if st in self.s.AGENTS:
            return "What it did"
        return dict(self.s.STAGES).get(st, {"check": "Check", "finalize": "Publish"}.get(st, st))

    @staticmethod
    def gist(text, n=220):
        t = " ".join((text or "").split())
        for stop in (". ", "! ", "? "):
            i = t.find(stop)
            if 40 < i < n:
                return t[:i + 1]
        return t[:n] + ("…" if len(t) > n else "")

    def run_report(self, r, full=False):
        mins = int(((r.get("ended") or 0) - (r.get("started") or 0)) / 60)
        cost = f" · ≈${r['cost']:.2f} of usage" if r.get("cost") else ""
        head = "✅ Finished" if r["ok"] else "❌ Failed"
        lines = [f"{head}: <b>{esc(self.name(r['kind']))}</b> ({mins} min{cost})"]
        for st in r["stages"]:
            if st.get("stage") in ("finalize",) and not full:
                continue
            mark = "✓" if st.get("ok") else "✗"
            body = (st.get("summary") or "").strip()
            if full:
                lines.append(f"\n<b>{mark} {esc(self.stage_name(st.get('stage')))}</b>\n{esc(body[:1500])}")
            else:
                lines.append(f"{mark} <b>{esc(self.stage_name(st.get('stage')))}</b>: {esc(self.gist(body))}")
        if r.get("pr"):
            lines.append(f"\n<a href=\"{esc(r['pr'])}\">Pull request</a>")
        if not full:
            lines.append("Full details: /last")
        return "\n".join(lines)

    def cmd_last(self, args):
        h = self.s.history(1)
        if not h:
            return "No runs yet."
        return self.run_report(h[0], full=True)

    def diff(self, a, b):
        if b["current"] and b["current"] != a.get("current"):
            first = self.stage_name(b.get("current_stage")) if (b.get("current_kind") or "").startswith("pipeline") else ""
            self.say(f"▶️ Started: <b>{esc(self.name(b['current_kind']))}</b>" + (f"\n↳ {esc(first)}…" if first else ""))
        elif (b["current"] and b["current"] == a.get("current") and b.get("current_stage") != a.get("current_stage")
              and (b.get("current_kind") or "").startswith("pipeline")):
            done = next((x for x in reversed(self.s.history_raw()) if x.get("run_id") == b["current"]
                         and x.get("stage") == a.get("current_stage")), None)
            prev = f"✓ {esc(self.stage_name(a.get('current_stage')))}: {esc(self.gist(done.get('summary')))}\n" if done else ""
            self.say(f"{prev}↳ {esc(self.stage_name(b.get('current_stage')))}…")
        finished = set()
        if a.get("current") and a["current"] != b["current"]:
            finished.add(a["current"])
        for rid in (b.get("runs") or {}):
            if rid not in (a.get("runs") or {}) and rid not in (a.get("current"), b.get("current")):
                finished.add(rid)  # short run that started and ended between checks
        if finished:
            for r in self.s.history(15):
                if r["run_id"] in finished:
                    self.say(self.run_report(r))
        if a.get("open") is not None and b.get("open") is not None:
            for n, pr in b["open"].items():
                if n not in a["open"]:
                    need = " It's a draft and needs you." if pr.get("draft") else " Auto-merge will publish it if checks pass."
                    self.say(f"📝 New PR <a href=\"{esc(pr['url'])}\">#{n} {esc(pr['title'])}</a>.{need}")
            merged_new = set(b.get("merged") or []) - set(a.get("merged") or [])
            for n in merged_new:
                pr = (a["open"] or {}).get(str(n))
                if pr:
                    self.say(f"🚀 Merged and going live: <b>#{n} {esc(pr['title'])}</b>")
        for u in set(b["indexed"]) - set(a.get("indexed") or []):
            self.say(f"🔎 Google indexed <a href=\"{esc(u)}\">{esc(u.replace('https://', ''))}</a>")


def start(srv):
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat:
        print("telegram: not configured (run scripts/telegram-setup)")
        return None
    b = Bot(srv, token, chat)
    threading.Thread(target=b.poll, daemon=True).start()
    threading.Thread(target=b.watch, daemon=True).start()
    threading.Thread(target=b.shots_loop, daemon=True).start()
    print("telegram: command center on")
    return b
