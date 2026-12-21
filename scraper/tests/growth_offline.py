"""The weekly review with both directors, offline."""
import json, sys, os
from datetime import datetime, timedelta, timezone
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent if (here.parent / "platform_team.py").exists() else here / "w" / "scraper"))
import platform_team as P
from newsroom import card
P.NOTES = Path("no-such-file.json")
NOW = datetime(2026, 12, 21, 18, tzinfo=timezone.utc)
seen, over = [], {}
def fill(s):
    if "enum" in s: return s["enum"][0]
    return {"string": "Plain words that say something.", "integer": 1, "boolean": True, "number": 1, "array": []}.get(s.get("type")) if s.get("type") != "object" else {k: fill(v) for k, v in s["properties"].items()}
def ask(client, role, prompt, schema, effort="medium", max_tokens=0):
    seen.append((role, prompt)); r = fill(schema); r.update(over.get(role, {})); assert set(r) == set(schema["required"]), role; return r
P.ask = ask
ch = lambda **k: {c: {"followers": n} for c, n in k.items()}
move = lambda t: dict(what="Pin a post", reader="Admins", ready_to_paste=t, measure="followers")
over["boss"] = dict(follower_goal=dict(total=30, weeks=20, why="w"), moves=[move("Plain text."), move("Bad \u2014 dash")],
                    growth_director=dict(rating="good", assessment="a", notes=[dict(note="Name the reader each move is for, every time.", why="w"), dict(note="Visit https://x.test now please", why="w")]),
                    experiment=dict(decision="none", idea="", instruction="", measure="", why=""))
d = P.load(); P.weekly(None, d, [], ch(X=5, Bluesky=4), [], [], NOW)
assert [r for r, _ in seen] == ["art director", "growth director", "boss"]
assert d["goal"]["total"] == 30 and d["goal"]["from"] == 9 and d["goal"]["by"] == "2027-02-15"      # never more than 8 weeks
assert len(d["moves"]) == 1 and len(d["growth_director"]) == 1 and d["reviews"][-1]["growth"]["rating"] == "good"
json.dumps(d)
# a running goal stands, and a channel that can't be read can't fail it
over["boss"]["follower_goal"] = dict(total=10, weeks=2, why="easier"); P.weekly(None, d, [], ch(X=6, Bluesky=4), [], [], NOW + timedelta(7)); assert d["goal"]["total"] == 30
P.weekly(None, d, [], ch(X=6), [], [], NOW + timedelta(70)); assert d["goal"] and not d["goals"]
# met early, judged by code, then a new one starts; missed on the day is a miss
over["boss"]["follower_goal"] = dict(total=60, weeks=4, why="w"); P.weekly(None, d, [], ch(X=20, Bluesky=12), [], [], NOW + timedelta(14)); assert d["goals"][-1]["met"] and d["goal"]["total"] == 60
P.weekly(None, d, [], ch(X=20, Bluesky=13), [], [], NOW + timedelta(45)); assert d["goals"][-1]["met"] is False and d["goals"][-1]["result"] == 33
# a goal below today's count, or with no channel read, is not a goal
d2 = P.load(); over["boss"]["follower_goal"] = dict(total=3, weeks=4, why="w"); P.weekly(None, d2, [], ch(X=5), [], [], NOW); assert d2["goal"] is None
P.weekly(None, d2, [], {}, [], [], NOW); assert d2["goal"] is None
for who in ("growth director", "art director"): assert card(who).startswith("YOUR JOB CARD")
assert "director of follower and exposure growth" in card("boss") and "revenue" not in card("boss")
# finished corrections are shown as finished, with the channels that carry them
P.ROOT = Path(__file__).resolve().parent / "growth_tmp"; (P.ROOT / "_data").mkdir(parents=True, exist_ok=True)
(P.ROOT / "_data" / "corrections.yml").write_text("- {date: December 18, url: /field-notes/x/, text: It was wrong.}\n", encoding="utf-8")
assert P.corrected([dict(url=P.SITE + "/field-notes/x/", settled=["X", "Bluesky"])]) == "- December 18, /field-notes/x/: It was wrong. Correction posted on: X, Bluesky."
import shutil; shutil.rmtree(P.ROOT)
# a post that is little more than its headline still finds its page, and a stranger's doesn't
import platform_team as _pt
_pg=dict(title="Konami Style Breach May Have Exposed Up to 2.24 Million Customer Records",summary="Konami says attackers may have taken customer records from its online shop. "*5)
assert _pt.likeness("Konami Style Breach May Have Exposed Up to 2.24 Million Customer Records\n\n#CyberSecurity",_pg)>.9
assert _pt.likeness("Drupal Core JSON:API Flaw Can Expose Restricted Data Without Login\n\n#CyberSecurity",_pg)<.45
# the team sees what the profiles already say, so it doesn't ask for it
_s=_pt.profiles({"X":dict(followers=5,bio="Security news.",pinned=True),"Mastodon":dict(followers=0,bio="",pinned=False),"Bluesky":dict(followers=9)})
assert "- X: a post is pinned. Bio: Security news." in _s and "- Mastodon: nothing is pinned. Bio: (empty)" in _s and "- Bluesky: pins could not be read" in _s
# an approved experiment that runs long is said shorter, not dropped
_d=P.load(); _d["experiment"]=None; _old,_calls=P.ask,[]
def _ask(client,role,prompt,schema,*a,**k):
    if schema["required"]==["instruction"]: _calls.append(prompt); return {"instruction":"Lead with the affected product every time."}
    r=_old(client,role,prompt,schema,*a,**k)
    if role=="boss": r=json.loads(json.dumps(r)); r["experiment"]=dict(decision="start",idea="i",instruction="word "*120,measure="m",why="w")
    return r
P.ask=_ask; P.weekly(None,_d,[],ch(X=6),[],[],NOW); P.ask=_old
assert len(_calls)==1 and _d["experiment"]["instruction"].startswith("Lead with")
print("GROWTH OK")
