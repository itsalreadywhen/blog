"""Trial of the standards desk and the boss's decisions. Posts nothing: live is False throughout."""
import copy, glob, json, os
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timezone
from pathlib import Path
import platform_team as P, standards_desk as D, wire
from claude_client import make_client
client, now = make_client(), datetime.now(timezone.utc)
D.REPLY = {}
site, channels, problems = P.collect(6)
real = [p for p in site if p["kind"] != "rtfm"]
def plant(p, swaps, title=None, summary=None):
    q = copy.copy(p); t = p["path"].read_text(encoding="utf-8").replace("\r\n", "\n"); n = 0
    for a, b in swaps:
        assert a in t, a
        t = t.replace(a, b)
    f = Path("planted") / f"{len(list(Path('planted').glob('*')))}" ; f.mkdir(parents=True); f = f / p["path"].name
    f.write_text(t, encoding="utf-8"); q["path"] = f; fm = P.yaml.safe_load(t.split("---", 2)[1]); q["title"], q["summary"] = fm["title"], fm["summary"]
    q["settled"] = []; q["social"] = {c: [{"channel": c, "id": "x", "text": q["summary"]}] for c in D.CHANNELS}
    return q
Path("planted").mkdir()
by = {str(p["date"])[-2:]: p for p in real if p["kind"] == "field_note"}
PLANTS = json.loads(Path("scraper/desk_plants.json").read_text(encoding="utf-8"))
jobs = {f"real {p['url'][-35:]}": p for p in real if p["date"] < now.date() or True}
for name, x in PLANTS.items():
    jobs[name] = plant(by[x["day"]], x["swaps"])
jobs = {k: v for k, v in jobs.items() if "issue" in k or "version" in k or "false" in k}
def one(kv):
    data = {}
    c = D.work(P.ask, client, data, [], {}, [], now, False, pages=[kv[1]])
    return kv[0], c
state = json.loads(Path(glob.glob("in/wire/**/wire_team.json", recursive=True)[0]).read_text(encoding="utf-8"))
def review():
    d = state; t = datetime.fromisoformat(d["updated"]); wire.WIRE_DIR = Path(glob.glob("in/wire/**/_wire", recursive=True)[0])
    s = {"seen": {}, "pending": [], "spend": d["spend"], "costs": json.loads(Path("scraper/desk_costs.json").read_text()), **{k: copy.deepcopy(d[k]) for k in ("scores", "messages", "reviews", "conflicts", "log")}}
    s["reviews"] = s["reviews"][:-1]; s["messages"] = [m for m in s["messages"] if not (m["to"] == "team" and m["at"] == d["reviews"][-1]["at"])]
    wire.NOTES = Path("notes_trial.json"); wire.NOTES.write_text(json.dumps({r: [n for n in ns if n["since"] != d["updated"][:10]] for r, ns in d["notes"].items()}), encoding="utf-8")
    wire.review(wire.Team(client, s, t), t)
    return {"review": s["reviews"][-1], "notes": wire.load_notes(), "messages": s["messages"], "decisions": s["decisions"], "orders": s["orders"]}
with ThreadPoolExecutor(5) as ex:
    desk = dict(ex.map(one, jobs.items()))
live = [f for f in P.audit(client, site)]
out = {"desk": desk, "problems": problems, "audit": [{k: f[k] for k in ("url", "channel", "severity", "problem")} for f in live],
       "settled": {p["url"]: p["settled"] for p in site}, "reposts": D.repost_missing(site, channels, now, False)}
Path("review_trial.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
