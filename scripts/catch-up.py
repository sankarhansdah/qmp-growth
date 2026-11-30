#!/usr/bin/env python3
"""Run scheduled agent jobs that were missed while the server was off.

Cron starts this a few minutes after boot (@reboot in scripts/install-schedule.sh).
For each active (not paused) job in the QMP crontab block it finds the most recent time the job
should have fired. If that was within the catch-up window and state/history.jsonl has no run of
that kind since then, the job runs now. Jobs run one after another (they share the agents lock).
"""
import datetime as dt
import json
import os
import re
import subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WINDOW_DAYS = {"weekly": 4, "monthly": 10}


def field_ok(spec, value):
    for part in spec.split(","):
        if part == "*":
            return True
        m = re.fullmatch(r"\*/(\d+)", part)
        if m and value % int(m.group(1)) == 0:
            return True
        m = re.fullmatch(r"(\d+)-(\d+)", part)
        if m and int(m.group(1)) <= value <= int(m.group(2)):
            return True
        if part.isdigit() and int(part) == value:
            return True
    return False


def last_fire(minute, hour, dom, mon, dow, now, days):
    t = now.replace(second=0, microsecond=0)
    end = now - dt.timedelta(days=days)
    while t >= end:
        if (field_ok(hour, t.hour) and field_ok(dom, t.day) and field_ok(mon, t.month)
                and field_ok(dow, t.isoweekday() % 7) and field_ok(minute, t.minute)):
            return t
        t -= dt.timedelta(minutes=1)
    return None


def jobs():
    out = subprocess.run(["crontab", "-l"], capture_output=True, text=True).stdout
    inblock = False
    for line in out.splitlines():
        if "QMP growth agents >>>" in line:
            inblock = True
            continue
        if "QMP growth agents <<<" in line:
            break
        if not inblock or line.lstrip().startswith("#"):
            continue
        m = re.match(r"\s*(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+.*?(scripts/(?:run-agent|pipeline)\.sh)\s+(\S+)", line)
        if not m:
            continue
        minute, hour, dom, mon, dow, script, arg = m.groups()
        if minute.startswith("*") or hour.startswith("*"):
            continue  # frequent jobs need no catch-up
        if "pipeline" in script:
            kind = "pipeline-refresh" if arg == "refresh" else "pipeline-next"
        else:
            kind = arg
        yield kind, (minute, hour, dom, mon, dow), script, arg


def last_started():
    seen = {}
    try:
        with open(os.path.join(REPO, "state", "history.jsonl")) as f:
            for line in f:
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                k, s = r.get("kind"), r.get("started")
                if k and s:
                    seen[k] = max(seen.get(k, 0), int(s))
    except FileNotFoundError:
        pass
    return seen


def main():
    now = dt.datetime.now()
    seen = last_started()
    todo = []
    for kind, cron, script, arg in jobs():
        days = WINDOW_DAYS["monthly"] if cron[2] != "*" else WINDOW_DAYS["weekly"]
        fire = last_fire(*cron, now, days)
        if fire and seen.get(kind, 0) < fire.timestamp() and (kind, arg) not in [(k, a) for k, _, a in todo]:
            todo.append((kind, script, arg))
            print(f"{now:%Y-%m-%d %H:%M} catch-up: {kind} missed its {fire:%a %d %b %H:%M} run")
    if not todo:
        print(f"{now:%Y-%m-%d %H:%M} catch-up: nothing missed")
    for kind, script, arg in todo:
        subprocess.run(["bash", script, arg], cwd=REPO)


if __name__ == "__main__":
    main()
