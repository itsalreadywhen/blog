"""Quote posts on Bluesky. When we run an important story, find the most-read post about it from an established
person or newsroom and quote it on our own feed with the brief's action line and a link to the brief.

The publisher approved this with a small daily cap (2026-12-22), first as replies, then as quote posts so we never
step into someone else's thread uninvited, and never quoting automated relay or bot accounts. Only Bluesky: X's API
limits what automated accounts may do, and Mastodon's servers set rules on AI-run accounts.
The quote carries only words the fact checker and the boss already passed (the brief's action), nothing new.
"""
import re
from datetime import timedelta

import requests

import post_social
import wire

BSKY = post_social.BSKY
TIMEOUT = 30
PER_DAY = {"3 a day": 3, "1 a day": 1, "none": 0}
MIN_FOLLOWERS = 2000      # an established account, not a stranger's chat
RELAY = re.compile(r"\b(relay|bots?|automated|auto-?post\w*|aggregat\w*|rss|mirror\w*|feed of|headlines from)\b", re.I)
MIN_LIKES = 5             # a post people are reading
FRESH_HOURS = 12          # a story still in the news
SAME_ACCOUNT_DAYS = 7     # never the same account twice in a week
BIG = 4                   # the desk's importance, 1 to 5
STOP = set("""the and for with from after over under into its their this that than what when were have been
new says said patches patched patch fixes fixed fix flaw flaws attack attacks attackers hackers users""".split())


def words(title):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9.\-]{2,}", title.lower()) if w not in STOP}


COMMON = set("""alleged dutch social security malicious release customer customers data exposed vendor breach cloud
critical warns used using links some state states government agency service services system systems update updates
suspected campaign group groups researchers researcher prosecutors police members charged report reports""".split())


def query(b):
    """A CVE if the story has one, else one name from the headline: a word like AU10TIX or PyMilvus first."""
    if b.get("cves"):
        return b["cves"][0]
    names = [w.strip(".-") for w in re.findall(r"\b[A-Za-z][A-Za-z0-9.\-]{2,}", b["title"])
             if w[0].isupper() or re.search(r"[A-Z0-9]", w[1:])]
    names = [w for w in names if w.lower() not in STOP | COMMON]
    odd = [w for w in names if re.search(r"[A-Z0-9]", w[1:])]
    return (odd or names or [""])[0]


def about(b, text):
    """The post is about our story: it names the CVE, or shares the headline's first name and two more of its words."""
    t = text.lower()
    if any(c.lower() in t for c in b.get("cves") or []):
        return True
    first = (query(b).split() or [""])[0].lower()
    return bool(first) and first in t and len([w for w in words(b["title"]) if w in t]) >= 3


def text_for(b):
    return post_social._trim(b.get("action") or b.get("post_line") or "", 290, b.get("post_line") or b["title"])


def relay(profile):
    """An automated news relay or bot: quoting it reaches nobody and reads as a bot quoting a bot."""
    if any(lab.get("val") == "bot" for lab in profile.get("labels", [])):
        return True
    return bool(RELAY.search(" ".join(str(profile.get(k, "")) for k in ("displayName", "handle", "description"))))


def pick(b, posts, profiles, me, recent_dids, now):
    """The most-read post about the story that we may quote."""
    ok = []
    for p in posts:
        a, rec = p.get("author", {}), p.get("record", {})
        if a.get("did") == me or a.get("did") in recent_dids or a.get("viewer", {}).get("blockedBy"):
            continue
        if rec.get("reply") or p.get("viewer", {}).get("embeddingDisabled"):
            continue  # top-level posts only, and only where the author allows quotes
        prof = profiles.get(a.get("did"), {})
        if prof.get("followersCount", 0) < MIN_FOLLOWERS or p.get("likeCount", 0) < MIN_LIKES or relay(prof):
            continue
        if not about(b, rec.get("text", "")):
            continue
        ok.append(p)
    return max(ok, key=lambda p: p.get("likeCount", 0) + 2 * p.get("repostCount", 0), default=None)


def candidates(state, briefs, now):
    posted, tried = state.get("posted", {}), set(state.get("reply_tried", []))
    ranks = state.get("ranks", {})
    out = [b for b in briefs
           if "Bluesky" in posted.get(b["id"], {}).get("ids", {}) and b["id"] not in tried
           and (b.get("urgent") or ranks.get(b["id"], 3) >= BIG) and not b.get("corrected")
           and timedelta(0) <= now - b["date"] <= timedelta(hours=FRESH_HOURS) and text_for(b)]
    return sorted(out, key=lambda b: (not b.get("urgent"), -ranks.get(b["id"], 3)))


def session():
    import os
    handle, password = os.environ.get("BLUESKY_HANDLE"), os.environ.get("BLUESKY_APP_PASSWORD")
    if not (handle and password):
        return None
    s = requests.post(f"{BSKY}/com.atproto.server.createSession", timeout=TIMEOUT,
                      json={"identifier": handle.strip().lstrip("@"), "password": password.strip()})
    s.raise_for_status()
    s = s.json()
    return {"Authorization": f"Bearer {s['accessJwt']}"}, s["did"]


def search(auth, q, since):
    r = requests.get(f"{BSKY}/app.bsky.feed.searchPosts", headers=auth, timeout=TIMEOUT,
                     params={"q": q, "sort": "top", "since": since, "lang": "en", "limit": 25})
    r.raise_for_status()
    return r.json().get("posts", [])


def followers(auth, dids):
    out = {}
    dids = list(dict.fromkeys(dids))
    for i in range(0, len(dids), 25):
        r = requests.get(f"{BSKY}/app.bsky.actor.getProfiles", headers=auth, timeout=TIMEOUT,
                         params=[("actors", d) for d in dids[i:i + 25]])
        r.raise_for_status()
        out.update({p["did"]: p for p in r.json().get("profiles", [])})
    return out


def send(auth, me, b, parent, now):
    post = post_social.one("wire", wire.WIRE_DIR / f"{b['id']}.md")
    link = post_social.utm(post["url"], "wire_quote", source="bluesky")
    card = {"$type": "app.bsky.embed.external",
            "external": {"uri": link, "title": b["title"], "description": post_social._trim(b.get("summary", ""), 280)}}
    record = {"$type": "app.bsky.feed.post", "text": text_for(b), "langs": ["en"],
              "createdAt": now.strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
              "embed": {"$type": "app.bsky.embed.recordWithMedia",
                        "record": {"$type": "app.bsky.embed.record", "record": {"uri": parent["uri"], "cid": parent["cid"]}},
                        "media": card}}
    r = requests.post(f"{BSKY}/com.atproto.repo.createRecord", headers=auth, timeout=TIMEOUT,
                      json={"repo": me, "collection": "app.bsky.feed.post", "record": record})
    r.raise_for_status()
    return r.json()["uri"]


def reply_new(state, briefs, now, dry, save=lambda: None, net=None):
    """At most the boss's daily number of quote posts, one per story, most important stories first."""
    team = wire.Team(None, state, now)
    cap = PER_DAY.get(team.order("quote_posts"), 0)
    done = state.setdefault("replies", [])
    del done[:-200]
    today = [r for r in done if r["at"][:10] == now.strftime("%Y-%m-%d")]
    todo = candidates(state, briefs, now)
    if len(today) >= cap or not todo:
        return []
    net = net or {"session": session, "search": search, "followers": followers, "send": send}
    s = net["session"]()
    if not s:
        return []
    auth, me = s
    recent = {r["to_did"] for r in done if r["at"] >= (now - timedelta(days=SAME_ACCOUNT_DAYS)).isoformat()}
    sent = []
    for b in todo:
        if len(today) + len(sent) >= cap:
            break
        state.setdefault("reply_tried", []).append(b["id"])
        del state["reply_tried"][:-200]
        q = query(b)
        if not q:
            continue
        posts = net["search"](auth, q, (now - timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ"))
        target = pick(b, posts, net["followers"](auth, [p["author"]["did"] for p in posts if "author" in p]), me, recent, now)
        if not target:
            about_it = [p for p in posts if about(b, p.get("record", {}).get("text", ""))]
            print(f"[bluesky quote] {b['id']}: no post about it from an established person or newsroom "
                  f"(search '{q}': {len(posts)} posts, {len(about_it)} about the story, best {max([p.get('likeCount', 0) for p in about_it], default=0)} likes)")
            continue
        who = target["author"].get("handle", "")
        if dry:
            print(f"[bluesky quote] would quote @{who} ({target['uri']}):\n{text_for(b)}")
            uri = "test"
        else:
            uri = net["send"](auth, me, b, target, now)
            print(f"[bluesky quote] quoted @{who}: {uri}")
        row = {"at": now.isoformat(), "brief": b["id"], "to": who, "to_did": target["author"]["did"],
               "parent": target["uri"], "uri": uri, "their_likes": target.get("likeCount", 0), "kind": "quote"}
        done.append(row)
        sent.append(row)
        recent.add(row["to_did"])
        team.log("social_quote", b["title"], f"Bluesky quote of @{who}'s post ({target.get('likeCount', 0)} likes)", brief=b["id"])
        save()
    return sent
