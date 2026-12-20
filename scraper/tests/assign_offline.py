"""A story the publisher assigns joins the list once, and never when it is old or already covered."""
import sys, json, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace
import wire as W
live = json.loads((W.NOTES.parent / "wire_publisher.json").read_text(encoding="utf-8")).get("assign", [])
T = Path("atest"); shutil.rmtree(T, ignore_errors=True); T.mkdir(); W.NOTES = T / "wire_notes.json"
now = datetime(2026, 12, 20, 4, 0, tzinfo=timezone.utc)
row = dict(on="2026-12-20", beat="attack", importance=4, why="w", title="t", url="https://a.test/x", source="s", summary="y", published_at="2026-12-18T15:22:00+00:00")
def go(asks, state=None, briefs=(), at=now):
    (T / "wire_publisher.json").write_text(json.dumps({"assign": asks}), encoding="utf-8")
    state = state or {"seen": {}, "pending": []}
    W.assigned(SimpleNamespace(state=state, now=at), list(briefs)); return state
s = go([row]); assert len(s["pending"]) == 1 and s["pending"][0]["importance"] == 4 and not W.is_flaw(s["pending"][0]) and W.one_report(s["pending"][0])
s["pending"] = []; assert not go([row], s)["pending"]                                      # once only
assert not go([row], briefs=[{"sources": [{"url": row["url"]}]}])["pending"]               # already covered
assert not go([row], at=now + timedelta(days=4))["pending"]                                # a forgotten line never comes back
(T / "wire_publisher.json").unlink(); W.assigned(SimpleNamespace(state={"seen": {}, "pending": []}, now=now), [])
for a in live: assert set(a) == set(row) and a["beat"] in W.BEATS and datetime.fromisoformat(a["published_at"]).tzinfo, a
shutil.rmtree(T); print("ASSIGN OK")
