#!/usr/bin/env python3
"""habitlog - tiny offline habit tracker with streaks."""
import argparse, json, os, sys
from datetime import date, timedelta

STORE = os.environ.get("HABITLOG_FILE", os.path.expanduser("~/.habitlog.json"))

def load():
    if os.path.exists(STORE):
        with open(STORE, encoding="utf-8") as f:
            return json.load(f)
    return {}

def save(d):
    with open(STORE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2)

def streaks(days, today=None):
    """Return (current, longest). Current streak survives if today isn't logged yet."""
    today = today or date.today()
    s = {date.fromisoformat(x) for x in days}
    cur, d = 0, today if today in s else today - timedelta(days=1)
    while d in s:
        cur, d = cur + 1, d - timedelta(days=1)
    best = run = 0
    for x in sorted(s):
        run = run + 1 if (x - timedelta(days=1)) in s else 1
        best = max(best, run)
    return cur, best

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sp = p.add_subparsers(dest="cmd", required=True)
    d = sp.add_parser("done"); d.add_argument("habit"); d.add_argument("--date")
    sp.add_parser("status")
    a = p.parse_args(argv)
    data = load()
    if a.cmd == "done":
        day = a.date or date.today().isoformat()
        date.fromisoformat(day)
        days = set(data.get(a.habit, [])); days.add(day)
        data[a.habit] = sorted(days); save(data)
        print(f"{a.habit}: logged {day}. Current streak {streaks(days)[0]}")
    else:
        today = date.today()
        for h, days in sorted(data.items()):
            cur, best = streaks(days)
            grid = "".join("#" if (today - timedelta(days=i)).isoformat() in days else "."
                           for i in range(13, -1, -1))
            print(f"{h:<18} {grid}  streak {cur}  best {best}")
        if not data: print("No habits yet. Try: habitlog.py done reading")
    return 0

if __name__ == "__main__":
    sys.exit(main())
