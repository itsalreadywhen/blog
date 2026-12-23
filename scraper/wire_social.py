"""Posts the Wire's new briefs on X, Bluesky and Mastodon, after their pages are live.

How much goes out is the boss's order "social_posts" (wire.py): every story, urgent
stories only, or none. The words come straight from the approved brief: its headline
and as many whole sentences as fit, or its checked one-line version when none does, so
nothing new is claimed and nothing is cut off.
No Claude calls. What was posted is kept in wire_state.json, so a story goes out once
per network; a network that failed gets another try on the next pass.

    python scraper/wire_social.py          posts (SOCIAL_DRY_RUN=1 prints instead)
"""
import html
import os
import re
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

import post_social
import wire
from x_thread import unlinked, utm, with_link, x_len

FRESH = timedelta(hours=6)   # older than this is not news on a timeline
MAX_TRIES = 3
PER_PASS = 3                 # a burst reads like a bot; the rest go out on the next pass
# X charges about 20 cents for a post with a link and 1.5 cents without one, so links are shared out (wire.LINK_TRIAL)
X_LINKS = {"8 a day": {"day": 6, "night": 2}, "4 a day": {"day": 3, "night": 1}, "urgent stories only": {"day": 0, "night": 0}}
DAY_STARTS, HOLD_ENDS, DAY_ENDS = 7, 15, 17  # Mountain; from 3pm nothing is held back any more
BIG = 4                      # the desk's importance, 1 to 5: half of each share waits for stories from here up
CHANNELS = ("X", "Bluesky", "Mastodon")
ABBREVIATION = re.compile(r"(?:\b(?:U\.S|U\.K|Inc|Corp|Co|Ltd|No|vs|St|Dr|Mr|Ms|e\.g|i\.e|approx)|\b[A-Z])\.$")


def sentences(text):
    out = []
    for part in re.split(r"(?<=[.!?])\s+", text.strip()):
        if out and ABBREVIATION.search(out[-1]):
            out[-1] += " " + part
        else:
            out.append(part)
    return out


def words(title, brief, room, line=""):
    """The headline, then whole sentences while they fit, or the checked one-liner when not even the first does."""
    said = title.rstrip(".")
    body = ""
    for s in sentences(brief):
        if x_len(f"{said}\n\n{body} {s}".strip()) > room:
            break
        body = f"{body} {s}".strip()
    if not body and line and x_len(f"{said}\n\n{line}") <= room:
        body = line
    return f"{said}\n\n{body}" if body else said


def card(path, b):
    """The plain Wire card, saved where every network's poster looks for it."""
    import art_director
    import x_card
    out = str(Path(tempfile.gettempdir()) / f"iaw-wire-{path.stem}.png")
    x_card.render("wire", b["title"], f"{b['date']:%B} {b['date'].day}", bold=bool(b.get("urgent")), out_path=out)
    art_director.said(out, b["title"])
    return out


def post_x(post, text, picture):
    import tweepy
    keys = [os.environ[k] for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET")]
    client = tweepy.Client(consumer_key=keys[0], consumer_secret=keys[1], access_token=keys[2], access_token_secret=keys[3])
    media = None
    if picture:
        try:
            v1 = tweepy.API(tweepy.OAuth1UserHandler(*keys))
            media = [v1.media_upload(picture).media_id]
            v1.create_media_metadata(media[0], post["title"])
        except Exception as e:
            print(f"[x] picture problem ({type(e).__name__}); going on")
    made = str(client.create_tweet(text=text, **({"media_ids": media} if media else {})).data["id"])
    return {"id": made}


def share(now):
    """Which share of X links a moment draws from: its day, or the night before it, with the hour in Mountain time."""
    home = now.astimezone(wire.HOME)
    if DAY_STARTS <= home.hour < DAY_ENDS:
        return f"{home:%Y-%m-%d} day", home.hour
    return f"{home + timedelta(days=home.hour >= DAY_ENDS):%Y-%m-%d} night", home.hour


def links_left(state, now):
    name = share(now)[0]
    mine = lambda v, at: v if " " in v else share(datetime.fromisoformat(at))[0]  # before December 20 only the date was kept
    used = sum(mine(r["x_link"], r["at"]) == name for r in state.get("posted", {}).values() if r.get("x_link"))
    return X_LINKS[wire.Team(None, state, now).order("x_links")][name.split()[1]] - used


def gets_link(state, b, now):
    """An urgent story always has a link. An important one has one while any are left, and half of each share
    is held for those until 3pm."""
    left, (name, hour) = links_left(state, now), share(now)
    if b.get("urgent"):
        return True
    cap = X_LINKS[wire.Team(None, state, now).order("x_links")][name.split()[1]]
    held = 0 if state.get("ranks", {}).get(b["id"], 3) >= BIG or HOLD_ENDS <= hour < DAY_ENDS else cap // 2
    return left > held


def late_link(state, briefs, now, dry, save=lambda: None):
    """From 3pm, a link nobody used goes under the day's strongest story that went out without one. One a day."""
    name, hour = share(now)
    if not name.endswith("day") or hour < HOLD_ENDS or state.get("late_link") == name or links_left(state, now) <= 0:
        return
    day = name.split()[0]
    posted = state.get("posted", {})
    todays = [b for b in briefs if b["id"] in posted and share(b["date"])[0].startswith(day) and "X" in posted[b["id"]]["ids"]
              and not posted[b["id"]].get("x_link") and not b.get("corrected")]
    if not todays:
        return
    from standards_desk import REPLY
    b = max(todays, key=lambda b: (state.get("ranks", {}).get(b["id"], 3), b["date"]))
    row, text = posted[b["id"]], "Full brief: " + utm(post_social.one("wire", wire.WIRE_DIR / f"{b['id']}.md")["url"], "wire")
    state["late_link"] = name  # before it goes out: a run cut off here must not send it twice
    save()
    try:
        if not dry:
            REPLY["X"](row["ids"]["X"], text)
        row.update(x_link=name, late=True)
        print(f"[X] a link nobody used went under {b['id']}")
    except Exception as e:
        print(f"::warning::X did not take the late link: {type(e).__name__}")
    save()


FEED_TAGS = ["InfoSec"]  # Mastodon has no algorithm and Bluesky's security feeds follow tags: #InfoSec is where defenders look


def send(channel, post, b, picture, dry, linked=True):
    if channel != "X":
        post = {**post, "tags": post["tags"] + [t for t in FEED_TAGS if t not in post["tags"]]}
    tags = " ".join("#" + t for t in post["tags"])
    if channel == "X":
        text = with_link(words(b["title"], b["summary"], 276 - 23 - len("Full brief") - len(tags) - 6, b.get("post_line", "")), "Full brief", utm(post["url"], "wire"), tags) if linked else \
            unlinked(words(b["title"], b["summary"], 276 - len(tags) - 4, b.get("post_line", ""))) + "\n\n" + tags
        if dry:
            print(f"[x] {x_len(text)} chars:\n{text}")
            return {"id": "test"}
        return post_x(post, text, picture)
    room = {"Bluesky": post_social.BSKY_LIMIT - len(tags) - 2, "Mastodon": post_social.MASTO_LIMIT - 23 - len(tags) - 4}[channel]
    done = {"Bluesky": post_social.post_bluesky, "Mastodon": post_social.post_mastodon}[channel](
        {**post, "summary": words(b["title"], b["summary"], room, b.get("post_line", ""))}, dry)
    return done if isinstance(done, dict) else {"id": "test"} if dry else None  # None: not set up


def live(url):
    try:
        return requests.get(url, timeout=20).status_code == 200
    except requests.RequestException:
        return False


def plain(text):
    return " ".join(html.unescape(text).replace("\u2060", "").replace("\u2019", "'").lower().split())


def on_x(since):
    import tweepy
    c = tweepy.Client(consumer_key=os.environ["X_API_KEY"], consumer_secret=os.environ["X_API_SECRET"],
                      access_token=os.environ["X_ACCESS_TOKEN"], access_token_secret=os.environ["X_ACCESS_TOKEN_SECRET"])
    got = c.get_users_tweets(c.get_me(user_auth=True).data.id, max_results=20, user_auth=True, exclude=["retweets", "replies"], start_time=since)
    return [{"id": str(t.id), "text": t.text} for t in got.data or []]


def on_network(channel, since):
    """Our own posts there since a moment."""
    if channel == "X":  # X charges for what we read, so only the hours that matter
        return on_x(since)
    import platform_team
    _, posts = {"Bluesky": platform_team.from_bluesky, "Mastodon": platform_team.from_mastodon}[channel](1)
    return [p for p in posts if p["at"] >= since]


def there(channel, b, cache):
    """The post a brief already has on a network, if an earlier run was cut off before it could note it. None if it has none."""
    if channel not in cache:
        cache[channel] = on_network(channel, b["date"])
    elif cache[channel] and b["date"] < cache[f"{channel} since"]:
        cache[channel] = on_network(channel, b["date"])
    cache[f"{channel} since"] = min(b["date"], cache.get(f"{channel} since", b["date"]))
    title = plain(b["title"].rstrip("."))
    p = next((p for p in cache[channel] if plain(p["text"]).startswith(title)), None)
    return p and {k: p[k] for k in ("id", "cid") if k in p}


def wanted(order, b):
    return order == "every story" or (order == "urgent stories only" and bool(b.get("urgent")))


def repeats(b, briefs):
    """A brief resting on the same lead article as an earlier one, and not an update: readers have had it."""
    lead = lambda x: (x.get("sources") or [{}])[0].get("url")
    return not b.get("update_of") and bool(lead(b)) and any(o["date"] < b["date"] and lead(o) == lead(b) for o in briefs)


def post_new(state, briefs, now, dry, wait=240, save=lambda: None):
    """A try is written down before it is made and its result right after, so a run that is cut off leaves a
    trace. Where the record can't say whether a post went out, we look on the network before posting."""
    fresh_ids = {b["id"] for b in briefs if state.get("last_pass", "")[:19] == f"{b['date']:%Y-%m-%dT%H:%M:%S}"}
    cache = {}
    posted, order = state.setdefault("posted", {}), wire.Team(None, state, now).order("social_posts")
    down = set()
    out = 0
    for b in sorted(briefs, key=lambda b: (not b.get("urgent"), -state.get("ranks", {}).get(b["id"], 3))):  # urgent first, then the most important
        row = posted.get(b["id"], {})
        todo = [c for c in CHANNELS if c not in row.get("ids", {}) and row.get("tries", {}).get(c, 0) < MAX_TRIES]
        if b.get("corrected") or repeats(b, briefs) or not wanted(order, b) or not timedelta(0) <= now - b["date"] <= FRESH or not todo:
            continue
        new = lambda: {"at": now.isoformat(), "urgent": bool(b.get("urgent")), "ids": {}, "tries": {}}
        known = b["id"] in fresh_ids or b["id"] in posted and not posted[b["id"]].get("unsure")
        if out >= PER_PASS:
            if known:  # on the record as not sent yet, so the next pass needn't look
                posted.setdefault(b["id"], new())
            continue
        path = wire.WIRE_DIR / f"{b['id']}.md"
        post = post_social.one("wire", path)
        until = time.time() + wait
        while not dry and not live(post["url"]) and time.time() < until:
            time.sleep(10)
        if not dry and not live(post["url"]):
            print(f"::warning::{b['id']} is not on the site yet; the next pass will post it")
            if known:
                posted.setdefault(b["id"], new())
            wait = 0  # the rest came in the same push
            continue
        try:
            picture = card(path, b)
        except Exception as e:
            print(f"::warning::No card for {b['id']}: {type(e).__name__}")
            picture = None
        row = posted.setdefault(b["id"], new())
        linked = gets_link(state, b, now)
        out += 1
        before = dict(row["tries"])
        for c in todo:
            if c in down:
                continue
            if not dry and (not known or row["tries"].get(c)):  # it may be out there already
                try:
                    found = there(c, b, cache)
                except Exception as e:  # better late than twice
                    down.add(c)
                    if not known:
                        row["tries"].setdefault(c, 0)
                        row["unsure"] = True
                    print(f"::warning::{c} could not be read, so {b['id']} waits: {type(e).__name__}")
                    continue
                if found:
                    row["ids"][c] = found
                    save()
                    print(f"[{c}] {b['id']} was already posted")
                    continue
            row["tries"][c] = row["tries"].get(c, 0) + 1
            save()
            try:
                got = send(c, post, b, picture, dry, linked)
                if got:
                    row["ids"][c] = got
                    if c == "X" and linked:
                        row.update({"x_over": True} if links_left(state, now) <= 0 else {}, x_link=share(now)[0])
                    save()
            except Exception as e:
                down.add(c)  # a network that is down or over its limit rests until the next pass
                print(f"::warning::{c} did not take {b['id']}: {type(e).__name__}: {str(e)[:120]}")
        if not down and row["tries"] == before:  # every post was already there, so nothing new took a place
            out -= 1


def correct(state, briefs, dry, now=None, save=lambda: None):
    """A corrected brief's posts get a reply that says so. Three tries each, then the publisher hears about it."""
    from standards_desk import REPLY
    for b in briefs:
        row = state["posted"].get(b["id"])
        if not row or not b.get("corrected"):
            continue
        told = row.setdefault("corrected", {})
        if row.setdefault("corrected_note", b["corrected"]) != b["corrected"]:  # corrected a second time
            told.clear()
            row.update(corrected_note=b["corrected"], corrected_tries={})
        tries = row.setdefault("corrected_tries", {})
        text = post_social._trim("Correction: " + b["corrected"].split(": ", 1)[-1], 278)
        for c, p in row["ids"].items():
            if c in told or tries.get(c, 0) >= MAX_TRIES:
                continue
            tries[c] = tries.get(c, 0) + 1
            save()
            try:
                told[c] = "test" if dry else REPLY[c](p, text)
                print(f"[{c}] {text}")
            except Exception as e:
                if "duplicate content" in str(e).lower():  # X took it last time after all
                    told[c] = "already there"
                    continue
                print(f"::warning::The correction to {b['id']} did not reach {c}: {type(e).__name__}")
                if tries[c] >= MAX_TRIES and now:
                    wire.Team(None, state, now).log("correction_unsent", b["title"], c, brief=b["id"])
            finally:
                save()


def numbers(state, now):
    """What readers did with each post, once a day, for the boss's review."""
    if state.get("social_counted") == f"{now:%Y-%m-%d}":
        return
    rows = [r for r in state["posted"].values() if now - datetime.fromisoformat(r["at"]) < timedelta(days=8)]
    ids = {r["ids"]["X"]["id"]: r for r in rows if "X" in r["ids"]}
    try:
        import tweepy
        me = tweepy.Client(consumer_key=os.environ["X_API_KEY"], consumer_secret=os.environ["X_API_SECRET"], access_token=os.environ["X_ACCESS_TOKEN"],
                           access_token_secret=os.environ["X_ACCESS_TOKEN_SECRET"]).get_me(user_auth=True, user_fields=["public_metrics"]).data
        state["x_followers"] = {**dict(list(state.get("x_followers", {}).items())[-40:]), f"{now:%Y-%m-%d}": me.public_metrics["followers_count"]}
    except Exception as e:
        print(f"::warning::X followers could not be read: {type(e).__name__}")
    try:
        if ids:
            import tweepy
            c = tweepy.Client(consumer_key=os.environ["X_API_KEY"], consumer_secret=os.environ["X_API_SECRET"],
                              access_token=os.environ["X_ACCESS_TOKEN"], access_token_secret=os.environ["X_ACCESS_TOKEN_SECRET"])
            for t in c.get_tweets(list(ids)[-100:], tweet_fields=["public_metrics"], user_auth=True).data or []:
                m = t.public_metrics
                ids[str(t.id)]["X_numbers"] = {"views": m["impression_count"], "likes": m["like_count"],
                                               "reposts": m["retweet_count"] + m["quote_count"], "replies": max(0, m["reply_count"] - ("X" in ids[str(t.id)].get("corrected", {})) - bool(ids[str(t.id)].get("late")))}
    except Exception as e:
        print(f"::warning::X numbers could not be read: {type(e).__name__}")
    try:
        uris = {r["ids"]["Bluesky"]["id"]: r for r in rows if "Bluesky" in r["ids"]}
        for n in range(0, len(uris), 25):
            got = requests.get("https://public.api.bsky.app/xrpc/app.bsky.feed.getPosts", timeout=30,
                               params=[("uris", u) for u in list(uris)[n:n + 25]])
            got.raise_for_status()
            for p in got.json()["posts"]:
                uris[p["uri"]]["Bluesky_numbers"] = {"likes": p.get("likeCount", 0), "reposts": p.get("repostCount", 0)}
    except Exception as e:
        print(f"::warning::Bluesky numbers could not be read: {type(e).__name__}")
    state["social_counted"] = f"{now:%Y-%m-%d}"


INDEXNOW_KEY = "be073091bb999ff599ff6b3d98ec3eb5"  # the same key sits at the site root as be073091bb999ff599ff6b3d98ec3eb5.txt


def index_now(state, briefs, now, dry):
    """Bing, DuckDuckGo, Yandex and the AI search tools that use Bing hear of a new brief once it is on the site."""
    told = state.setdefault("indexed", [])
    urls = [u for u in (post_social.one("wire", wire.WIRE_DIR / f"{b['id']}.md")["url"] for b in briefs
            if timedelta(0) <= now - b["date"] <= timedelta(days=1)) if u not in told]
    urls = [u for u in urls if dry or live(u)]
    if not urls or dry:
        return urls
    try:
        r = requests.post("https://api.indexnow.org/indexnow", timeout=20, json={
            "host": "itsalreadywhen.com", "key": INDEXNOW_KEY,
            "keyLocation": f"https://itsalreadywhen.com/{INDEXNOW_KEY}.txt", "urlList": urls})
        if r.status_code in (200, 202):
            told.extend(urls)
            del told[:-200]
        else:
            print(f"::warning::IndexNow said {r.status_code} for {len(urls)} pages")
    except requests.RequestException as e:
        print(f"::warning::IndexNow could not be reached: {type(e).__name__}")
    return urls


def main():
    now, dry = datetime.now(timezone.utc), os.environ.get("SOCIAL_DRY_RUN") == "1"
    state, briefs = wire.load_state(), wire.published()
    save = (lambda: None) if dry else lambda: wire.save_state(state, now)
    try:
        post_new(state, briefs, now, dry, save=save)
        late_link(state, briefs, now, dry, save)
        correct(state, briefs, dry, now, save)
        index_now(state, briefs, now, dry)
        try:
            import wire_replies
            wire_replies.reply_new(state, briefs, now, dry, save)
        except Exception as e:  # a quote post never stops posting
            print(f"::warning::Bluesky quote posts skipped this pass: {type(e).__name__}: {str(e)[:120]}")
        if not dry:
            numbers(state, now)
    finally:
        wire.save_state(state, now)


if __name__ == "__main__":
    main()
