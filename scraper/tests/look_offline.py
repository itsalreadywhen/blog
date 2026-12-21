"""The editor in chief looks past the desk: finds what it never saw or turned down, once, and never blames the desk
for what it never saw. And no page links to attack code or to a page the boss dropped."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wire as W

now = datetime(2026, 12, 20, 4, 0, tzinfo=timezone.utc)
art = lambda n, hours, **k: {"id": f"a{n}", "category": "news", "title": f"Story {n}", "url": f"https://news.test/{n}", "source": "News",
                             "summary": f"Summary {n}", "published_at": (now - timedelta(hours=hours)).isoformat(), **k}
asked = []
def team(state, picks, at=now):
    t = W.Team(None, state, at)
    def ask(role, prompt, schema, effort, **k):
        asked.append(prompt); assert role == "lookback"
        return {"stories": [dict(articles=p, beat="attack", urgent=False, importance=i, why="Millions hit.", to_reporter="Say who.") for p, i in picks]}
    t.ask = ask
    return t
new = lambda **k: {"seen": {}, "pending": [], "spend": {}, **k}
briefs = [{"id": "b", "title": "Covered one", "summary": "s", "date": now - timedelta(hours=5), "sources": [{"url": "https://news.test/7"}]}]

# tonight's failure: marked as seen by the first pass, never shown to the desk, 13 hours old at launch
pool = [art(1, 37), art(2, 20), art(3, 100), art(7, 6), art(8, 4)]
st = new(seen={a["id"]: now.isoformat() for a in pool}, skipped=[pool[1]], desk_saw=["a2", "a8"])
W.look_past_the_desk(team(st, [([2], 4), ([2], 4), ([1], 2), ([99], 5)]), briefs, pool, now)
p = asked[-1]
assert "Story 1\n" in p and "Story 2\n" in p and "Covered one" in p
assert "Story 3\n" not in p and "Story 7\n" not in p and "Story 8\n" not in p  # too old, already used, the desk picked it
assert "the desk has not seen it | Story 1" in p and "the desk passed on it | Story 2" in p
assert [s["articles"][0]["id"] for s in st["pending"]] == ["a1"] and st["pending"][0]["importance"] == 4
assert [e["what"] for e in st["log"]] == ["slipped_past"] and "desk" not in W.own_mistakes(st["log"])
n = len(asked); W.look_past_the_desk(team(st, []), briefs, pool, now); assert len(asked) == n  # shown once; nothing new costs nothing
s2 = new(skipped=[pool[1]], desk_saw=["a2"]); W.look_past_the_desk(team(s2, [([1], 3)]), briefs, [pool[1]], now)
assert [e["what"] for e in s2["log"]] == ["desk_missed"] and "desk" in W.own_mistakes(s2["log"])
assert not W.look_due(st, now + timedelta(hours=7)) and W.look_due(st, now + timedelta(hours=8)) and W.look_due(new(), now)
six = datetime(2026, 12, 20, 13, 13, tzinfo=timezone.utc)
assert W.look_due(new(looked_at=(six - timedelta(hours=3)).isoformat()), six)  # before the review, whatever the hour
many = [art(1000 + i, 1) for i in range(400)]; s3 = new(); W.look_past_the_desk(team(s3, []), [], many, now); assert len(s3["boss_has_read"]) == W.LOOK_AT_MOST

# three picks is a full hand, not the end of the list: the rest is shown again next pass, and it stops after four looks
pool = [art(n, 2) for n in range(20, 30)]; s4 = new(); W.look_past_the_desk(team(s4, [([1], 4), ([2], 4), ([3], 4)]), [], pool, now)
assert len(s4["boss_has_read"]) == 3 and len(s4["pending"]) == 3 and W.look_due(s4, now)
W.look_past_the_desk(team(s4, [([1], 4)]), [], pool, now); assert "Story 23\n" in asked[-1] and "| Story 20\n" not in asked[-1] and len(s4["boss_has_read"]) == 10 and not W.look_due(s4, now)
s5 = new(costs={f"{now:%Y-%m-%d}": {"lookback": [4, 0.5]}}); W.look_past_the_desk(team(s5, [([1], 4), ([2], 4), ([3], 4)]), [], pool, now); assert not W.look_due(s5, now) and len(s5["boss_has_read"]) == 3

# a story that has run is off the list, unless it is an update
row = lambda n, u="": {"articles": [art(n, 1)], "update_of": u}
s6 = new(pending=[row(7), row(8), row(7, "b")]); W.drop_told(s6, briefs); assert [(s["articles"][0]["id"], s["update_of"]) for s in s6["pending"]] == [("a8", ""), ("a7", "b")]
# what this pass just ran is on the list the boss checks against
import inspect; assert "boss_rounds(team, published()," in inspect.getsource(W.run)

# a repeat never goes out on social; an update does
import wire_social as S
one, two = {"date": now, "sources": [{"url": "https://n.test/1"}]}, {"date": now + timedelta(minutes=7), "sources": [{"url": "https://n.test/1"}]}
assert S.repeats(two, [one, two]) and not S.repeats(one, [one, two]) and not S.repeats({**two, "update_of": "x"}, [one, two]) and not S.repeats({"date": now}, [one, {"date": now - timedelta(1)}])

# links
W.vendor_pages = lambda s: PAGES
W.listed_page = lambda s: []
story, b = {"articles": [art(1, 1)]}, {"cves": ["CVE-2017-10271"]}
PAGES = [{"title": "t", "url": "https://www.exploit-db.com/exploits/43458/", "source": "exploit-db.com"}]
assert W.advisory(b, story) is None
PAGES = [{"title": "t", "url": "https://maker.test/adv", "source": "maker.test"}]
assert W.advisory(b, story)["url"] == "https://maker.test/adv" and W.advisory({**b, "dropped": ["https://maker.test/adv"]}, story) is None
class Rec:
    def json(self): return {"containers": {"cna": {"references": [{"url": "https://x.test/poc", "tags": ["exploit"]}, {"url": "https://maker.test/adv", "tags": ["vendor-advisory"]}]}}}
get = W.requests.get; W.requests.get = lambda *a, **k: Rec(); assert W._cna_links("CVE-1") == ["https://maker.test/adv"]; W.requests.get = get
W.kev_catalog = lambda: {"CVE-1": {"cveID": "CVE-1", "dateAdded": "2022-02-10", "dueDate": "2022-08-10"}, "CVE-2": {"cveID": "CVE-2", "dateAdded": "2026-12-18", "dueDate": "2027-01-01"}}
assert "August 10, 2022" in W.kev_status(["CVE-1"], now) and W.kev_status(["CVE-2"], now).endswith("January 1.")
print("LOOK OK")

# a story the desk never saw says how old it was when code first read it; a new one says nothing, so a real leak would show
s7 = new(seen={"a1": now.isoformat(), "a30": now.isoformat()})
assert "ran 37 hours before code first read" in W.why_unseen(s7, art(1, 37)) and W.why_unseen(s7, art(30, 2)) == "" and W.why_unseen(s7, art(31, 40)) == ""
assert "ran 37 hours before" in st["log"][0]["detail"] and "ran" not in s2["log"][0]["detail"]
