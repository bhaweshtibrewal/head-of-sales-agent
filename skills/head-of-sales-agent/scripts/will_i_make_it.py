#!/usr/bin/env python3
"""Will the open deals reach the target by the date? Answered from your own closed deals, not from somebody's stage percentages.
Standard library only, reads only, no network.

usage: will_i_make_it.py deals.csv --target 6000 --by 2027-03-31 [--today 2026-12-31] [--dates dmy|mdy]

deals.csv  name or id, created, stage (or status) and value. For closed deals also the day they closed.
           A stage with "won" or "paid" is won. "lost", "no", "disqualified" or "opted out" is lost. All others are open.
           Optional: source (where the deal came from).
How it counts: an open deal that is 30 days old gets the share of your own deals that were still open after 30 days and were
won in the time that is left. Open deals that have been open longer than that count as not won, so forgetting to mark a
deal as lost does not make the forecast better.
It does NOT see: what the buyer said yesterday, a discount, a new competitor or a season. Deals with no date are named.
Exit code: 0 the sums were done, 1 done but rows were left out or there are too few closed deals to give a chance, 2 not done.
"""
import argparse
import csv
import datetime as dt
import io
import math
import random
import re
import statistics
import sys

COLS = {"name": ("name", "deal", "deal name", "id", "deal id", "record id", "title", "company", "account"),
        "created": ("created", "create date", "created date", "created on", "start", "started", "deal created", "first contact"),
        "closed": ("closed", "close date", "closed date", "closed on", "won date", "won time", "decided"),
        "stage": ("stage", "deal stage", "status", "result", "stage name"),
        "value": ("value", "amount", "deal value", "price", "total"),
        "source": ("source", "lead source", "original source", "came from", "channel")}
ENOUGH = 10  # closed deals before a chance is worth printing. A rule of thumb
WON, LOST = re.compile(r"\b(won|paid|customer)\b"), re.compile(r"\b(lost|no|disqualified|opted out|dead|rejected|cancelled|canceled)\b")


def fail(message):
    print(f"will_i_make_it: {message}", file=sys.stderr)
    raise SystemExit(2)


def money(value):
    text = re.sub(r"(?i)\b(?:usd|eur|gbp|inr|aud|cad|rs)\b\.?|[\s$€£₹']", "", value or "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+,\d{1,2}|\d+,\d{1,2}", text):
        text = text.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"[1-9]\d{0,2}\.\d{3}", text):
        return None  # 1.500 is fifteen hundred in half of Europe and one and a half elsewhere
    elif re.fullmatch(r"\d{1,3}(,\d{2,3})*(\.\d+)?|\d+(\.\d+)?", text):
        text = text.replace(",", "")
    else:
        return None
    return float(text)


def read(path):
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError as err:
        fail(f"cannot open {path}: {err.strerror}")
    text = None
    for enc in ["utf-16"] if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ["utf-8-sig", "cp1252"]:
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    if text is None:
        fail(f"{path} is not a text file. Save it as CSV first")
    lines = [x for x in text.splitlines() if x.strip()]
    if not lines:
        fail(f"{path} is empty")
    rows = [r for r in csv.reader(io.StringIO(text, newline=""), delimiter=max(",;\t", key=lines[0].count)) if any(c.strip() for c in r)]
    head = [" ".join(c.strip().lower().replace("_", " ").split()) for c in rows[0]]
    at = {f: next(head.index(o) for o in opts if o in head) for f, opts in COLS.items() if any(o in head for o in opts)}
    missing = [f for f in ("name", "created", "stage", "value") if f not in at]
    if missing:
        fail(f"{path} has no column for: {', '.join(missing)}. The header read was: {', '.join(head)[:160]}")
    if len(rows) < 2:
        fail(f"{path} has a header but no rows")
    return [{f: (r[i].strip() if i < len(r) else "") for f, i in at.items()} for r in rows[1:]], "closed" in at


def order_of(values):
    pairs = [(int(m[1]), int(m[2])) for v in values if (m := re.match(r"(\d{1,2})[/.\-](\d{1,2})[/.\-]\d{4}", v))]
    if not pairs:
        return "dmy"
    one, two = max(p[0] for p in pairs), max(p[1] for p in pairs)
    if one > 12 >= two:
        return "dmy"
    if two > 12 >= one:
        return "mdy"
    fail("dates like 03/04/2026 can be read two ways here. Run again with --dates dmy (3 April) or --dates mdy (March 4)")


def day(v, order):
    m = re.match(r"(\d{4})[-/](\d{1,2})[-/](\d{1,2})(?=$|[ T])", v)
    if m:
        p = int(m[1]), int(m[2]), int(m[3])
    else:
        m = re.match(r"(\d{1,2})[/.\-](\d{1,2})[/.\-](\d{4})(?=$|[ T,])", v)
        if not m:
            return None
        p = (int(m[3]), int(m[2]), int(m[1])) if order == "dmy" else (int(m[3]), int(m[1]), int(m[2]))
    try:
        return dt.date(*p)
    except ValueError:
        return None


def chance(age, left, won, lost, open_ages):
    """(wins, deals like it): of the deals still open after `age` days, those won within `left` more days."""
    wins = sum(age < d <= age + left for d in won)
    like = sum(d > age for d in won) + sum(d > age for d in lost) + sum(d > age + left for d in open_ages)
    return wins, like


def share(k, n):
    return (k + 0.5) / (n + 1)  # half a deal on each side, so that 1 of 1 is not read as certain


def c(x):
    return f"{x:,.0f}" if x >= 100 or x == int(x) else f"{x:,.2f}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("deals")
    ap.add_argument("--target", required=True)
    ap.add_argument("--by", required=True)
    ap.add_argument("--today", default="")
    ap.add_argument("--dates", choices=("dmy", "mdy"))
    a = ap.parse_args(argv)
    target = money(a.target)
    if not target:
        fail(f"--target {a.target!r} is not a number above 0, written like 6000 or 6,000.00")
    try:
        today, by = dt.date.fromisoformat(a.today) if a.today else dt.date.today(), dt.date.fromisoformat(a.by)
    except ValueError:
        fail("--by and --today are written like 2027-03-31")
    left = (by - today).days
    if left < 1:
        fail(f"--by {by} is not after today ({today})")
    rows, has_closed = read(a.deals)
    order = a.dates or order_of([r[f] for r in rows for f in ("created", "closed") if r.get(f)])
    won, lost, live, out, seen = [], [], [], [], set()
    for r in rows:
        r["v"], r["from"], r["to"] = money(r["value"]), day(r["created"], order), day(r.get("closed", ""), order)
        stage = r["stage"].lower()
        kind = "lost" if LOST.search(stage) else "won" if WON.search(stage) else "open"
        name = r["name"] or "a row with no name"
        if name.lower() in seen and r["name"]:
            out.append(f"{name}: this name is there twice, both are counted")
        seen.add(name.lower())
        if r["from"] is None or r["from"] > today:
            out.append(f"{name}: no readable day it was created" if r["from"] is None else f"{name}: created in the future")
        elif kind != "open" and (r["to"] is None or r["to"] < r["from"] or r["to"] > today):
            out.append(f"{name}: {kind}, but the day it closed is missing or cannot be right")
        elif kind != "lost" and not r["v"]:
            out.append(f"{name}: " + (f"the value {r['value']} cannot be read for sure. Write it like 1500 or 1,500.00" if r["value"] and r["v"] is None else "no value") + ". Not in the sums")
        elif not stage:
            out.append(f"{name}: no stage")
        else:
            r["age"] = ((today if kind == "open" else r["to"]) - r["from"]).days
            {"won": won, "lost": lost, "open": live}[kind].append(r)
    if not won and not lost and not live:
        fail("no deal could be read:\n  " + "\n  ".join(out[:10]))

    def rest():
        if out:
            print(f"\nLEFT OUT OR ODD ({len(out)}):\n  " + "\n  ".join(out))
    print(f"{len(won)} won, {len(lost)} lost, {len(live)} open, worth {c(sum(r['v'] for r in live))}. Target {c(target)} by {by}: {left} days.")
    if len(won) + len(lost) < ENOUGH or len(won) < 3:
        print(f"\nNO CHANCE GIVEN: {len(won)} won and {len(lost)} lost are too few. From {ENOUGH} closed deals with 3 won the sums mean something."
              + ("" if has_closed else " The file also has no column with the day a deal closed."))
        print("Until then count conversations, not money. Oldest open deals, ask each for a yes or a no this week:")
        for r in sorted(live, key=lambda r: -r["age"])[:10]:
            print(f"  {r['name']}  {c(r['v'])}  {r['age']} days old  {r['stage']}")
        rest()
        return 1
    wd, ld, ages = sorted(r["age"] for r in won), [r["age"] for r in lost], [r["age"] for r in live]
    slowest, usual, nine = wd[-1], statistics.median(wd), wd[math.ceil(0.9 * len(wd)) - 1]
    stale = [r for r in live if r["age"] > slowest]
    print(f"\nYOUR OWN HISTORY: deals you won took {wd[0]} to {slowest} days, half of them {c(usual)} or less, 9 in 10 within {nine}.")
    honest = len(won) / (len(won) + len(lost) + len(stale))
    print(f"  You win {len(won)} of {len(won) + len(lost)} closed deals." + (f" With the {len(stale)} open ones older than any deal you ever won: {len(won)} of "
          f"{len(won) + len(lost) + len(stale)}, {honest:.0%}." if stale else f" That is {honest:.0%}."))
    if len(lost) < len(won):
        print("  CAREFUL: fewer lost than won. That happens when lost deals are never marked. Close the dead ones first, then run again.")
    for r in live:
        r["k"], r["n"] = (0, 0) if r["age"] > slowest else chance(r["age"], left, wd, ld, [x["age"] for x in live if x is not r])
        r["p"] = 0.0 if r["age"] > slowest else share(r["k"], r["n"])
    print("\nOPEN DEALS, most worth your hour first:")
    print(f"  {'deal':<20}{'value':>9}{'days old':>10}{'won like it':>13}{'counts for':>12}")
    for r in sorted((r for r in live if r["p"] > 0), key=lambda r: -r["p"] * r["v"]):
        like = f"{r['k']} of {r['n']}"
        print(f"  {r['name'][:19]:<20}{c(r['v']):>9}{r['age']:>10}{like:>13}{c(round(r['p'] * r['v'])):>12}")
    if stale:
        print(f"  LET GO or ask for a clear yes or no: {', '.join(r['name'] + ' (' + str(r['age']) + ' days)' for r in sorted(stale, key=lambda r: -r['age']))}."
              f" No deal this old was ever won: {c(sum(r['v'] for r in stale))} counts as 0.")
    rnd, runs = random.Random(7), 20000
    sums = sorted(sum(r["v"] for r in live if rnd.random() < r["p"]) for _ in range(runs))
    hit = sum(s >= target for s in sums) / runs
    mean = sum(r["p"] * r["v"] for r in live)
    print(f"\nBY {by} WITH ONLY THESE DEALS: about {c(round(mean))}. In a bad case (1 in 10) {c(sums[runs // 10])} or less, in a good one (1 in 10) {c(sums[runs * 9 // 10])} or more.")
    print(f"  Chance to reach {c(target)}: {'under 1' if hit < 0.01 else 'over 99' if hit > 0.99 else f'about {100 * hit:.0f}'} in 100.")
    need = target - mean
    if need > 0:
        value = statistics.mean(r["v"] for r in won)
        last = by - dt.timedelta(days=math.ceil(usual))
        first = min(r["from"] for r in won + lost + live)
        weeks = max((today - first).days / 7, 1)
        pace = len(won + lost + live) / weeks
        room = (last - today).days / 7
        print(f"\nTHE GAP is about {c(round(need))}. A deal you win brings {c(round(value))} and takes {c(usual)} days.")
        if room <= 0:
            print("  NEW DEALS COME TOO LATE: half of yours need longer than the time that is left. Move the date, or sell more to people who already said yes.")
        else:
            k, n = chance(-1, max(1, left - (last - today).days // 2), wd, ld, ages)
            p = share(k, n)
            many = math.ceil(need / (value * p))
            print(f"  You need about {many} new conversations before {last}: {many / room:.1f} a week. Until now you started {pace:.1f} a week.")
            print("  " + ("THAT IS YOUR NORMAL PACE. Keep it and do not stop when it gets busy." if many / room <= pace * 1.1 else
                          "THAT IS MORE THAN YOU DO TODAY, but it can be done. Take the hours from something else now." if many / room <= pace * 2 else
                          "NOT AT THIS PACE. More than twice what you do today. Change the target, the date or the price before you change your week."))
    if any(r.get("source") for r in won + lost + stale):
        table = {}
        for r in won + lost + stale:
            t = table.setdefault((r.get("source") or "not noted").lower(), [0, 0])
            t[0] += r in won
            t[1] += 1
        print("\nWHERE THE WON DEALS CAME FROM: " + ", ".join(f"{s} {k} of {n}" for s, (k, n) in sorted(table.items(), key=lambda x: (-x[1][0] / x[1][1], -x[1][1]))) + ".")
        zero = [s for s, (k, n) in table.items() if k == 0 and n >= 8]
        if zero:
            print(f"  Nothing from {', '.join(zero)} yet. Stop there and ask the people who bought for one name each.")
    rest()
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
