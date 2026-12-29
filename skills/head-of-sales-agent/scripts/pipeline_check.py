#!/usr/bin/env python3
"""Pipeline hygiene check on a CRM CSV export. Standard library only.

  pipeline_check.py export.csv [--stuck-days 7] [--stage-days "Draft written=7,Approved=7"]
                               [--meeting-days 2] [--today 2026-01-15]

Required columns (case does not matter): id, stage, stage_entered (YYYY-MM-DD).
Optional columns: next_action, next_action_date, meeting_date.
Closed stages (Disqualified, Opted out, Decision) are skipped.
Prints one line per problem and exits 1 when any row fails, 0 when the pipeline is clean.
"""
import argparse
import csv
import datetime as dt
import sys

CLOSED = {"disqualified", "opted out", "decision", "closed", "won", "lost"}


def parse_date(s):
    s = (s or "").strip()
    if not s:
        return None
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def business_days(start, end):
    days, d = 0, start
    while d < end:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            days += 1
    return days


def parse_stage_days(s):
    out = {}
    for part in filter(None, (p.strip() for p in (s or "").split(","))):
        k, _, v = part.partition("=")
        out[k.strip().lower()] = int(v)
    return out


def check(rows, today, stuck_days=7, stage_days=None, meeting_days=2):
    stage_days = stage_days or {}
    problems = []
    for r in rows:
        r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
        rid, stage = r.get("id", "?"), r.get("stage", "")
        st = stage.lower()
        if st in CLOSED:
            continue
        entered = parse_date(r.get("stage_entered"))
        if not parse_date(r.get("next_action_date")) or not r.get("next_action", "x"):
            problems.append(f"{rid}: {stage}: no dated next action")
        if entered is None:
            problems.append(f"{rid}: {stage}: stage_entered missing or not YYYY-MM-DD")
            continue
        limit = stage_days.get(st, stuck_days)
        age = (today - entered).days
        if age > limit:
            problems.append(f"{rid}: {stage}: stuck {age} days (limit {limit})")
        if st == "engaged" and not parse_date(r.get("meeting_date")):
            bd = business_days(entered, today)
            if bd > meeting_days:
                problems.append(f"{rid}: Engaged: no meeting booked {bd} business days after reply (limit {meeting_days})")
    return problems


# Self-setup: project facts from .crew/ (a flag you type wins, then the saved key, then the built-in default).
CREW_SLUG = "head-of-sales-agent"
CREW_KEYS = {'stuck_days': ('--stuck-days', None), 'meeting_days': ('--meeting-days', None), 'stage_days': ('--stage-days', None)}


def _read_crew_keys(path):
    """Read `key: value` lines above the first `## ` heading of a .crew/ file. Missing file: no keys."""
    import re as _re
    keys = {}
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return keys
    for line in text.splitlines():
        if line.startswith("## "):
            break
        m = _re.match(r"^\s*(?:[-*]\s+)?([A-Za-z0-9_]+):\s*(.+?)\s*$", line)
        if m:
            keys[m.group(1).lower()] = m.group(2)
    return keys


def _with_crew_profile(argv):
    """Take out --profile PATH (default .crew/profile.md) and fill flags the user did not type from the saved keys."""
    import os as _os
    path, rest, i = _os.path.join(".crew", "profile.md"), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--profile" and i + 1 < len(argv):
            path, i = argv[i + 1], i + 2
            continue
        if a.startswith("--profile="):
            path, i = a.split("=", 1)[1], i + 1
            continue
        rest.append(a)
        i += 1
    keys = _read_crew_keys(path)
    keys.update(_read_crew_keys(_os.path.join(_os.path.dirname(path) or ".", CREW_SLUG + ".md")))
    for key, (flag, sub) in CREW_KEYS.items():
        subs = (sub,) if isinstance(sub, str) else tuple(sub or ())
        if key not in keys or (subs and not any(x in rest for x in subs)) or "-h" in rest or "--help" in rest:
            continue
        if any(x == flag or x.startswith(flag + "=") for x in rest):
            continue
        rest += [flag, keys[key]]
    return rest


def main(argv=None):
    argv = _with_crew_profile(sys.argv[1:] if argv is None else list(argv))
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv")
    p.add_argument("--stuck-days", type=int, default=7)
    p.add_argument("--stage-days", default="")
    p.add_argument("--meeting-days", type=int, default=2)
    p.add_argument("--today", default="")
    a = p.parse_args(argv)
    today = parse_date(a.today) or dt.date.today()
    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    cols = {c.strip().lower() for c in (rows[0].keys() if rows else [])}
    missing = {"id", "stage", "stage_entered"} - cols
    if rows and missing:
        print(f"error: missing columns: {', '.join(sorted(missing))}", file=sys.stderr)
        return 2
    probs = check(rows, today, a.stuck_days, parse_stage_days(a.stage_days), a.meeting_days)
    for line in probs:
        print(line)
    print(f"{len(rows)} rows, {len(probs)} problems")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
