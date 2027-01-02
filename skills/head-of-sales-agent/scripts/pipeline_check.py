#!/usr/bin/env python3
"""Pipeline hygiene check on a CRM CSV export. Standard library only.

  pipeline_check.py export.csv [--stuck-days 7] [--stage-days "Draft written=7,Approved=7"]
                               [--meeting-days 2] [--today 2026-01-15]

Required columns (case does not matter): id, stage, stage_entered (YYYY-MM-DD).
Optional columns: next_action, next_action_date, meeting_date.
Closed stages (Disqualified, Opted out, Decision, Won, Lost and any stage that starts with "closed") are skipped.
Prints one line per problem and exits 1 when any row fails, 0 when the pipeline is clean, 2 when no row was read.

It does NOT see: whether the next action happened, or a deal that is not in the export.
It reads dates as YYYY-MM-DD only. Any other form is reported as missing.
"""
import argparse
import csv
import datetime as dt
import io
import re
import sys

CLOSED = {"disqualified", "opted out", "decision", "closed", "won", "lost"}


def read_text(path):
    """The text of a file saved as UTF-8 (with or without a mark, as Excel does) or as UTF-16 with a mark."""
    with open(path, "rb") as fh:
        raw = fh.read()
    return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")


def is_closed(stage):
    st = re.sub(r"[\s_-]+", " ", stage).strip().lower()
    return st in CLOSED or st.startswith("closed")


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
        if not re.fullmatch(r"\s*\d+\s*", v):
            raise ValueError(f"--stage-days: {part!r} is not STAGE=DAYS")
        out[k.strip().lower()] = int(v)
    return out


def check(rows, today, stuck_days=7, stage_days=None, meeting_days=2):
    stage_days = stage_days or {}
    problems = []
    for n, r in enumerate(rows, 1):
        r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k and not isinstance(v, list)}
        rid, stage = r.get("id") or f"row {n}", r.get("stage", "")
        st = stage.lower()
        if is_closed(stage):
            continue
        entered = parse_date(r.get("stage_entered"))
        due = parse_date(r.get("next_action_date"))
        if not due or not r.get("next_action", "x"):
            problems.append(f"{rid}: {stage}: no dated next action")
        elif due < today:
            problems.append(f"{rid}: {stage}: next action overdue {(today - due).days} days")
        if entered is None:
            problems.append(f"{rid}: {stage}: stage_entered missing or not YYYY-MM-DD")
            continue
        limit = stage_days.get(st, stuck_days)
        age = (today - entered).days
        if age < 0:
            problems.append(f"{rid}: {stage}: stage_entered {entered} is in the future")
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
        text = read_text(path)
    except FileNotFoundError:
        return keys
    except (OSError, UnicodeDecodeError) as e:
        print(f"note: {path} could not be read, so its answers are not used ({e})", file=sys.stderr)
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
        if any(len(x) > 2 and flag.startswith(x.split("=")[0]) for x in rest):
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
    try:
        today = parse_date(a.today) if a.today else dt.date.today()
        if today is None:
            raise ValueError(f"--today {a.today!r} is not YYYY-MM-DD")
        stage_days = parse_stage_days(a.stage_days)
        reader = csv.DictReader(io.StringIO(read_text(a.csv), newline=""))
        missing = {"id", "stage", "stage_entered"} - {c.strip().lower() for c in reader.fieldnames or []}
        if missing:
            raise ValueError(f"missing columns: {', '.join(sorted(missing))}")
        rows = [r for r in reader if any(isinstance(v, str) and v.strip() for v in r.values())]
        if not rows:
            raise ValueError(f"{a.csv} has a header but no rows, so nothing was checked")
    except (OSError, ValueError, csv.Error) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    probs = check(rows, today, a.stuck_days, stage_days, a.meeting_days)
    for line in probs:
        print(line)
    print(f"{len(rows)} rows, {len(probs)} problems")
    stages = {(v or "").strip().lower() for r in rows for k, v in r.items() if k and k.strip().lower() == "stage"}
    unused = sorted(set(stage_days) - stages)
    if unused:
        print(f"no open deal in the stage {', '.join(unused)}, so that limit was not used. Is the name right?")
    if all(is_closed(next((v or "" for k, v in r.items() if k and k.strip().lower() == "stage"), "")) for r in rows):
        print("no open deal in the file: every row is closed, so no rule was checked")
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(main())
