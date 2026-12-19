"""Branch-only trial: build countermeasures for existing test drafts."""
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import wire
WANT = ("barracuda", "pingam", "drupal", "acronis", "sonicwall", "suomirat", "litellm", "apache")
now = datetime.now(timezone.utc)
team = wire.Team(wire.make_client(), {"seen": {}, "pending": [], "spend": {}}, now)
jobs = []
for b in wire.published():
    if any(w in b["id"] for w in WANT):
        s = {"to_reporter": "", "articles": [{**x, "summary": "", "category": "news", "published_at": b["date"].isoformat()} for x in b["sources"]]}
        jobs.append((b, s))
with ThreadPoolExecutor(4) as ex:
    list(ex.map(lambda j: wire.research(team, j[1], now), jobs))
facts = [wire.gather(s)[0] for _, s in jobs]
def go(j):
    (b, s), f = j
    try:
        return wire.countermeasures(team, {"headline": b["title"], "brief": b["summary"], "action": b["action"]}, f, now)
    except Exception as e:
        return {"error": repr(e)}
with ThreadPoolExecutor(4) as ex:
    out = list(ex.map(go, zip(jobs, facts)))
for (b, _), c in zip(jobs, out):
    if c.get("countermeasures"):
        fm = {k: v for k, v in b.items() if k != "id"}
        wire.write_brief(wire.WIRE_DIR / f"{b['id']}.md", {**fm, **c})
print("COST", team.spent)
json.dump([{"title": b["title"], **c} for (b, _), c in zip(jobs, out)], open("cm_trial.json", "w"), indent=1)
