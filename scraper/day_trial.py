"""One whole day of the Wire under one day's budget. Publishes nothing."""
import json, sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
import wire
from claude_client import make_client
day = datetime.fromisoformat(sys.argv[1]).replace(tzinfo=timezone.utc)
seed = json.loads((Path(__file__).parent / "day_seed.json").read_text(encoding="utf-8"))
wire.NOTES.write_text(json.dumps(seed.pop("notes"), ensure_ascii=False), encoding="utf-8")
state, client = wire.load_state(), make_client()
state.update(seed)
state["seen"] = {"replay": day.isoformat()}
articles = wire.fetch_all(datetime.now(timezone.utc))
at = lambda a: datetime.fromisoformat(a["published_at"])
begin = day
wire.REVIEW_HOUR = 25  # the review comes at the end, when it has the whole day to judge; its cost stays set aside
for h in range(2, 25, 2):
    end = day + timedelta(hours=h) - (timedelta(minutes=1) if h == 24 else timedelta(0))
    new = [a for a in articles if begin < at(a) <= end]
    try:
        wire.run(client, state, end, new, [a for a in articles if at(a) <= end])
    finally:
        wire.save_state(state, end)
        wire.export_team(state, end, "test")
    begin = end
if state.get("reviewed") != f"{day:%Y-%m-%d}":
    wire.review(wire.Team(client, state, end), end)
wire.save_state(state, end)
wire.export_team(state, end, "test")
print(f"[wire] day total ${sum(state['spend'].values()):.2f} of ${wire.MAX_DOLLARS_PER_DAY:.2f}")
