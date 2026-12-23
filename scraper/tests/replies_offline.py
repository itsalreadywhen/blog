"""Bluesky quote posts: the right post, the cap, one per story, no relays, never the same account twice in a week."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import wire_replies as R

now = datetime(2026, 12, 23, 2, tzinfo=timezone.utc)
ids = [p.stem for p in sorted(R.wire.WIRE_DIR.glob("*.md"))[-4:]]
def brief(i, title, cves=(), urgent=True, hours=1, action="Rotate the keys now."):
    return {"id": ids[i], "title": title, "cves": list(cves), "urgent": urgent, "date": now - timedelta(hours=hours),
            "action": action, "summary": "s"}
briefs = [brief(0, "Coinbase Customer ID Data Exposed in AU10TIX Vendor Breach"),
          brief(1, "Apache Traffic Server Patches Request Smuggling", cves=["CVE-2026-1111"]),
          brief(2, "Old Story About Something", hours=20),
          brief(3, "Minor Story Nobody Needs", urgent=False)]
state = {"posted": {b["id"]: {"ids": {"Bluesky": {"id": "x"}}} for b in briefs}, "ranks": {ids[3]: 2}}

def post(did, text, likes, reply=False, closed=False):
    return {"uri": f"at://{did}/p", "cid": "c", "author": {"did": did, "handle": did + ".bsky"}, "likeCount": likes,
            "repostCount": 0, "record": {"text": text, **({"reply": {"root": {"uri": "r"}}} if reply else {})},
            "viewer": {"embeddingDisabled": closed}}
feeds = {"AU10TIX": [post("small", "Coinbase AU10TIX vendor breach exposed customer data", 50),
                              post("big1", "Coinbase says AU10TIX vendor breach hit customer data", 40),
                              post("big2", "Coinbase AU10TIX breach, customer data out", 90, reply=True),
                              post("big3", "Coinbase AU10TIX vendor breach, customer IDs", 99, closed=True),
                              post("big4", "Totally unrelated Coinbase price news", 500)],
         "CVE-2026-1111": [post("relay", "CVE-2026-1111 Traffic Server", 900), post("big1", "Patch CVE-2026-1111 in Traffic Server", 30), post("big5", "CVE-2026-1111 is bad", 20)]}
sent = []
net = {"session": lambda: ({}, "me"), "search": lambda a, q, s: feeds.get(q, []),
       "followers": lambda a, d: {x: {"followersCount": 100 if x == "small" else 5000, "description": "News relay" if x == "relay" else "Reporter"} for x in d},
       "send": lambda a, me, b, p, n: sent.append((b["id"], p["author"]["did"])) or "at://me/r"}
out = R.reply_new(state, briefs, now, dry=False, net=net)
assert sent == [(ids[0], "big1"), (ids[1], "big5")], sent  # big1 already had a reply this week, so the CVE story goes to big5
assert set(state["reply_tried"]) == {ids[0], ids[1]}
again = R.reply_new(state, briefs, now, dry=False, net=net)   # nothing new to try
assert again == [] and len(sent) == 2
state["orders"] = {"quote_posts": "none"}; state["reply_tried"] = []
assert R.reply_new(state, briefs, now, dry=False, net=net) == []
state["orders"] = {"quote_posts": "3 a day"}; state["replies"] = [{"at": now.isoformat(), "to_did": "z"}] * 3
assert R.reply_new(state, briefs, now, dry=False, net=net) == []
assert R.query(briefs[0]) == "AU10TIX" and R.about(briefs[0], "coinbase au10tix vendor breach")
for title, q in [("Malicious PyMilvus Release on PyPI Tried to Steal Developer Credentials", "PyMilvus"),
                 ("Alleged ShinyHunters Members Charged in US Over Hacks of 60+ Companies", "ShinyHunters"),
                 ("Keycloak Flaw Suspected in Attacks Lets Brokered Users Log In as Admins", "Keycloak"),
                 ("CISA Describes Apple iOS Backup Flaw as SQL Injection in MobileBackup", "CISA")]:
    assert R.query({"title": title}) == q, (title, R.query({"title": title}))
assert R.relay({"description": "InfoSec Relay Tracking News & Blogs"}) and R.relay({"labels": [{"val": "bot"}]})
assert not R.relay({"displayName": "Jane Doe", "description": "Security reporter at a newsroom"})
print("ok")
