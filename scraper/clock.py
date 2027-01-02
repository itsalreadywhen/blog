"""The backup timer. GitHub may delay or drop a scheduled run, so every half hour this starts whatever is overdue.

    python scraper/clock.py tick      start overdue jobs, then line up the next tick (.github/workflows/clock.yml)
    python scraper/clock.py revive    start the timer again if it has stopped
    python scraper/clock.py platform  print skip, check or review for the platform check

The jobs keep their own schedules. This only steps in when one is late, and each job's own gate
stops a second run from publishing the same thing again.
"""
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

NOTES = Path(__file__).parent / "platform_notes.json"
DAILY = None
# file: (weekday with Monday 0, or DAILY; hour and minute UTC; minutes of grace; hours it is still worth running; inputs)
JOBS = {
    "daily-scrape.yml": (DAILY, 11, 0, 30, 20, {}),
    "daily-field-note.yml": (DAILY, 14, 0, 30, 14, {}),
    "weekly-rtfm.yml": (2, 14, 0, 30, 30, {}),
    "weekly-digest.yml": (6, 14, 0, 30, 40, {"backup": "true"}),
    "platform-team.yml": (DAILY, 17, 30, 45, 20, {"backup": "true"}),
    "backup-articles-db.yml": (6, 18, 0, 45, 24, {}),
}
WIRE_EVERY = 55    # minutes between the Wire's passes, about what GitHub's own schedule gave on a good day
MAX_TRIES = 2      # runs of one job for one slot, counting its own scheduled ones
SHORTEST_TICK = 20  # minutes. A tick that took less never waited, and repeating it would spin


def slot(job, now):
    """The last time this job was due."""
    weekday, hour, minute = JOBS[job][:3]
    at = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    while at > now or (weekday is not None and at.weekday() != weekday):
        at -= timedelta(days=1)
    return at


def when(run):
    return datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))


def active(run):
    return run["status"] != "completed"


def overdue(job, runs, now):
    """Whether to start this job: it is past its slot and nothing has run, or is running, since."""
    at, (_, _, _, grace, hours, _) = slot(job, now), JOBS[job]
    if not at + timedelta(minutes=grace) <= now < at + timedelta(hours=hours) or any(map(active, runs)):
        return False
    since = [r for r in runs if when(r) >= at and r["conclusion"] != "cancelled"]
    return len(since) < MAX_TRIES and not any(r["conclusion"] in ("success", "skipped") for r in since)


def wire_due(runs, now):
    return not any(map(active, runs)) and (not runs or now - max(map(when, runs)) >= timedelta(minutes=WIRE_EVERY))


def platform_plan(data, now):
    """A late run must not repeat the day's check, and Monday's check is also the weekly review."""
    at = slot("platform-team.yml", now)
    if data.get("checked") and datetime.fromisoformat(data["checked"]) >= at:
        return "skip"
    return "review" if at.weekday() == 0 else "check"


def api(path, body=None):
    req = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/{path}",
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"})
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read()
                return json.loads(text) if text else {}
        except OSError as e:
            if wait is None:
                raise
            print(f"{path}: {e}; trying again in {wait}s")
            time.sleep(wait)


def runs_of(job):
    return api(f"workflows/{job}/runs?per_page=30")["workflow_runs"]


def start(job, inputs=None):
    api(f"workflows/{job}/dispatches", {"ref": "main", "inputs": inputs or {}})
    print(f"started {job}")


def tick(now):
    for job in [*JOBS, "wire.yml"]:
        try:  # one job's trouble must not stop the others, or the timer
            if job == "wire.yml":
                if os.environ.get("WIRE_ENABLED") == "true" and wire_due(runs_of(job), now):
                    start(job)
            elif overdue(job, runs_of(job), now):
                print(f"::warning::{job} was due at {slot(job, now):%Y-%m-%d %H:%M} UTC and hasn't run")
                start(job, JOBS[job][5])
        except Exception as e:
            print(f"::warning::{job} could not be checked or started: {type(e).__name__}: {e}")


def main():
    now, what = datetime.now(timezone.utc), sys.argv[1]
    if what == "platform":
        try:
            data = json.loads(NOTES.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        print(platform_plan(data, now))
    elif what == "tick":
        began = when(api(f"runs/{os.environ['GITHUB_RUN_ID']}"))
        tick(now)
        if now - began < timedelta(minutes=SHORTEST_TICK):
            sys.exit("::error::This tick never waited, so the timer stops here. Check the wait timer on the repository's 'clock' environment.")
        start("clock.yml")
    elif what == "revive":
        if any(active(r) and r["event"] == "workflow_dispatch" for r in runs_of("clock.yml")):
            print("The timer is running.")
        else:
            print("::warning::The backup timer had stopped; starting it again")
            tick(now)
            start("clock.yml")
    else:
        sys.exit(f"unknown: {what}")


if __name__ == "__main__":
    main()
