import copy, glob, json, sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import wire
from claude_client import make_client

COSTS = {"2026-12-18": {"desk": [2, 0.062], "researcher": [8, 2.155], "reporter": [19, 1.064], "checker": [12, 1.139], "boss": [17, 0.881], "engineer": [8, 0.557], "huddle": [5, 0.162], "review": [1, 0.228]}, "2026-12-19": {"desk": [1, 0.032], "researcher": [4, 0.835], "reporter": [8, 0.326], "checker": [4, 0.296], "boss": [5, 0.245], "engineer": [1, 0.066], "huddle": [5, 0.408], "review": [1, 0.33]}}
load = lambda pat: json.loads(Path(glob.glob(pat, recursive=True)[0]).read_text(encoding="utf-8"))
d, platform = load("in/wire/**/wire_team.json"), load("in/plat/**/platform_notes.json")
now = datetime.fromisoformat(d["updated"])
wire.WIRE_DIR = Path(glob.glob("in/wire/**/_wire", recursive=True)[0])
wire.save_state = lambda *a: None
state = {"seen": {}, "pending": [], "spend": d["spend"], "costs": COSTS, **{k: d[k] for k in ("scores", "messages", "reviews", "conflicts", "log")}}
day = now.strftime("%Y-%m-%d")
one, two = copy.deepcopy(state), copy.deepcopy(state)
one["reviews"] = one["reviews"][:-1]  # the last day's review, done again with the auditor and goals
one["messages"] = [m for m in one["messages"] if not (m["to"] == "team" and m["at"] == d["reviews"][-1]["at"])]
notes = {r: [n for n in ns if n["since"] != day] for r, ns in d["notes"].items()}
wire.NOTES = Path("notes_trial.json"); wire.NOTES.write_text(json.dumps(notes), encoding="utf-8")
client = make_client()
with ThreadPoolExecutor(2) as ex:
    g = ex.submit(wire.gaps, wire.Team(client, two, now), platform)
    ex.submit(wire.review, wire.Team(client, one, now), now).result()
out = {"gaps": g.result(), "review": one["reviews"][-1], "notes": wire.load_notes(), "messages": one["messages"], "trial": one.get("trial"),
       "budget_log": one["budget_log"], "dials": one["dials"], "costs": one["costs"], "extra": round(sum(one["spend"].values()) + sum(two["spend"].values()) - 2 * sum(d["spend"].values()), 3)}
Path("review_trial.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
