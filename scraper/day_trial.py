"""Whole days of the Wire, one after another, each under its own budget. Publishes nothing."""
import json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import wire
from claude_client import make_client
days = [datetime.fromisoformat(d).replace(tzinfo=timezone.utc) for d in sys.argv[1].split(",")]
seed = json.loads((Path(__file__).parent / "day_seed.json").read_text(encoding="utf-8"))
wire.NOTES.write_text(json.dumps(seed.pop("notes"), ensure_ascii=False), encoding="utf-8")
state, client = wire.load_state(), make_client()
state.update(seed)
state["seen"] = {"replay": days[0].isoformat()}
articles = wire.fetch_all(datetime.now(timezone.utc))
at = lambda a: datetime.fromisoformat(a["published_at"])
kev = dict(wire.kev_catalog())
# CISA's own list, arriving at 11:00 on the day of each addition; a live run reads it every hour
articles = [a for a in articles if a["category"] != "kev"]
for day in days:
    wire._kev = {c: v for c, v in kev.items() if v["dateAdded"] == f"{day:%Y-%m-%d}"}
    articles += [{**a, "published_at": (day + timedelta(hours=11)).isoformat()} for a in wire.kev_articles(day)]
wire._kev = kev
print(f"[wire] CISA additions: {[a['title'] for a in articles if a['category'] == 'kev']}")
wire.REHEARSAL = ("This is a rehearsal on news from the last few days. Pages may have been updated since the time shown below. "
                  "Use the newest version of every fact, and never discuss, or object to, anything because it is later than that time.\n\n")
wire.REVIEW_HOUR = 25  # the review comes at each day's end; its cost stays set aside
# every form must be one the API accepts; find out now, not at the end of a day
for name in [n for n in vars(wire) if n.endswith("_SCHEMA")]:
    wire.generate(client, "Fill this form with the shortest valid test values.", max_tokens=4000, effort="low", label=f"form {name}", schema=getattr(wire, name))
for day in days:
    begin = day
    wire._kev = {c: v for c, v in kev.items() if v["dateAdded"] <= f"{day:%Y-%m-%d}"}  # no peeking at tomorrow
    print(f"[wire] ===== {day:%Y-%m-%d}: {sum(day < at(a) <= day + timedelta(days=1) for a in articles)} articles")
    for h in range(2, 25, 2):
        end = day + timedelta(hours=h) - (timedelta(minutes=1) if h == 24 else timedelta(0))
        try:
            wire.run(client, state, end, [a for a in articles if begin < at(a) <= end], [a for a in articles if at(a) <= end])
        finally:
            wire.save_state(state, end)
            wire.export_team(state, end, "test")
        begin = end
    if state.get("reviewed") != f"{day:%Y-%m-%d}":
        wire.review(wire.Team(client, state, end), end)
    wire.save_state(state, end)
    wire.export_team(state, end, "test")
    for s in state["pending"]:
        print(f"[wire] still waiting at day's end: {'URGENT ' if s['urgent'] else ''}{s.get('importance', 3)} {s['articles'][0]['title']}")
    print(f"[wire] {day:%Y-%m-%d} total ${state['spend'].get(f'{day:%Y-%m-%d}', 0):.2f} of ${wire.MAX_DOLLARS_PER_DAY:.2f}")
