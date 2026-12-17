"""Local, dependency-free session log creator and progress reporter."""
import argparse
import json
import re
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAILY = ROOT / "daily"
SESSIONS = json.loads((ROOT / "docs/SESSIONS.json").read_text())

def new(day, date_str):
    if not 1 <= day <= len(SESSIONS):
        raise SystemExit("Session must be 1–48.")
    when = date.fromisoformat(date_str)
    path = DAILY / f"day-{day:02d}.md"
    if path.exists():
        raise SystemExit(f"{path.name} already exists; edit it without overwriting.")
    session = SESSIONS[day - 1]
    review = ", ".join(f"+{n}: {(when + timedelta(days=n)).isoformat()}" for n in (1,3,7,14,30))
    a, b = session["tracks"]
    content = f"""# Session {day:02d} — Week {session['week']}

Date: {when.isoformat()}
Status: planned
Actual minutes: 0

## Planned activities (240 minutes)

| Activity | Planned minutes | Actual result / evidence |
|---|---:|---|
| Udemy: {a} | 45 | |
| Udemy: {b} | 45 | |
| KodeKloud Engineer / MLOps | 30 | |
| System Design Sim | 30 | |
| Production lab: {session['lab']} | 60 | |
| DSA | 15 | |
| Active recall and revision | 15 | |

## Today's production ticket
- Objective: {session['lab']}
- Acceptance criteria:
- My independent attempt:
- Test commands and observed results:
- PR/commit link (if available):

## Learning and review
- New concepts:
- Recall questions and actual answers:
- Correctness / uncertainty:
- Review dates for today's concepts: {review}

## Actual blockers and next-day handoff
- Unfinished tasks:
- Review findings:
- Next action:
"""
    DAILY.mkdir(exist_ok=True)
    with path.open("x") as f:
        f.write(content)
    print(path.relative_to(ROOT))

def summary():
    sessions = {}
    for path in sorted(DAILY.glob("day-*.md")):
        match = re.fullmatch(r"day-(\d{2})\.md", path.name)
        if not match or not 1 <= int(match[1]) <= len(SESSIONS):
            raise SystemExit(f"Invalid daily log name: {path.name}")
        body = path.read_text()
        status = re.search(r"^Status: (planned|partial|complete)$", body, re.M)
        minutes = re.search(r"^Actual minutes: (\d+)$", body, re.M)
        date_field = re.search(r"^Date: (\d{4}-\d{2}-\d{2})$", body, re.M)
        if not all((status, minutes, date_field)):
            raise SystemExit(f"Check status, actual minutes and date in {path.name}")
        date.fromisoformat(date_field[1])
        if int(minutes[1]) > 1440 or (status[1] == "planned" and int(minutes[1]) != 0) or (status[1] == "complete" and int(minutes[1]) == 0):
            raise SystemExit(f"Inconsistent actual minutes/status in {path.name}")
        sessions[int(match[1])] = (status[1], int(minutes[1]), date_field[1], path.name)
    complete = sum(x[0] == "complete" for x in sessions.values())
    partial = sum(x[0] == "partial" for x in sessions.values())
    actual = sum(x[1] for x in sessions.values())
    lines = ["# Training progress", "", f"- Sessions completed: {complete}/48", f"- Sessions partial: {partial}", f"- Actual study hours: {actual/60:.2f} / 192 planned", "", "Reported by the learner; this tracker does not verify course completion or tests.", "", "| Session | Week | Status | Date | Actual minutes | Log |", "|---:|---:|---|---|---:|---|"]
    for s in SESSIONS:
        i = s["session"]
        item = sessions.get(i)
        if item:
            status, mins, when, name = item
            lines.append(f"| {i:02d} | {s['week']} | {status} | {when} | {mins} | [Log](daily/{name}) |")
        else:
            lines.append(f"| {i:02d} | {s['week']} | not started | — | 0 | — |")
    (ROOT / "PROGRESS.md").write_text("\n".join(lines)+"\n")
    print(f"Updated PROGRESS.md: {complete}/48 completed; {actual} actual minutes.")

parser = argparse.ArgumentParser()
sub = parser.add_subparsers(dest="command", required=True)
p = sub.add_parser("new")
p.add_argument("day", type=int)
p.add_argument("--date", default=date.today().isoformat(), help="Actual local session date, YYYY-MM-DD")
sub.add_parser("summary")
args = parser.parse_args()
if args.command == "new":
    new(args.day, args.date)
else:
    summary()
