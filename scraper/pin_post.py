"""The introduction post at the top of each profile. Run by hand.

  pin_post.py check   shows what is pinned now and the text; changes nothing
  pin_post.py post    publishes the post where it is missing, then pins it
  pin_post.py look    puts assets/brand's picture and banner on Bluesky; X and
                      Mastodon are changed on their own sites

Safe to run twice: an introduction that is already up is found and reused, and
something else that is already pinned is never replaced. X has no way to pin
through its API, so that one is pinned on the site, as is Mastodon's while our key may only post.
"""
import os
import re
import sys
from datetime import datetime, timezone

import requests

OPENING = "It's Already When. Free, anonymous security news"
TEXT = (OPENING + " for working defenders. No sponsors. What is being exploited and what to do, most days. "
        "A plain explainer on Wednesdays. An issue every Sunday.")
NEWS, RSS = "https://itsalreadywhen.com/subscribe/", "https://itsalreadywhen.com/all-feed.xml"
BSKY, TIMEOUT = "https://bsky.social/xrpc", 30


def words(short=False):
    n, r = (NEWS.split("//")[1].rstrip("/"), RSS.split("//")[1]) if short else (NEWS, RSS)
    return f"{TEXT}\n\nNewsletter: {n}\nRSS: {r}"


def ok(r):
    if not r.ok:
        raise RuntimeError(f"{r.status_code} {r.text[:200]}")
    return r.json()


def x(go):
    import tweepy
    c = tweepy.Client(consumer_key=os.environ["X_API_KEY"], consumer_secret=os.environ["X_API_SECRET"],
                      access_token=os.environ["X_ACCESS_TOKEN"], access_token_secret=os.environ["X_ACCESS_TOKEN_SECRET"])
    me = c.get_me(user_auth=True, user_fields=["pinned_tweet_id"]).data
    print(f"[x] @{me.username}, pinned now: {me.pinned_tweet_id or 'nothing'}")
    up = next((t.id for t in c.get_users_tweets(me.id, max_results=20, user_auth=True).data or [] if t.text.startswith(OPENING)), None)
    if go and not up:
        up = c.create_tweet(text=words()).data["id"]
    print(f"[x] introduction: {f'https://x.com/{me.username}/status/{up}' if up else 'not posted'}")


def bluesky(go):
    s = ok(requests.post(f"{BSKY}/com.atproto.server.createSession", timeout=TIMEOUT, json={
        "identifier": os.environ["BLUESKY_HANDLE"].strip().lstrip("@"), "password": os.environ["BLUESKY_APP_PASSWORD"].strip()}))
    h, did = {"Authorization": f"Bearer {s['accessJwt']}"}, s["did"]
    where = {"repo": did, "collection": "app.bsky.actor.profile", "rkey": "self"}
    profile = ok(requests.get(f"{BSKY}/com.atproto.repo.getRecord", params=where, headers=h, timeout=TIMEOUT))
    pinned = profile["value"].get("pinnedPost")
    print(f"[bluesky] {s['handle']}, pinned now: {pinned['uri'] if pinned else 'nothing'}")
    rows = ok(requests.get(f"{BSKY}/com.atproto.repo.listRecords", headers=h, timeout=TIMEOUT,
                           params={"repo": did, "collection": "app.bsky.feed.post", "limit": 50}))["records"]
    up = next(({"uri": r["uri"], "cid": r["cid"]} for r in rows if r["value"]["text"].startswith(OPENING)), None)
    if go and not up:
        text, facets = words(short=True), []
        for url in (NEWS, RSS):
            shown = url.split("//")[1].rstrip("/")
            at = len(text[:text.index(shown)].encode())
            facets.append({"index": {"byteStart": at, "byteEnd": at + len(shown.encode())},
                           "features": [{"$type": "app.bsky.richtext.facet#link", "uri": url}]})
        card = {"uri": "https://itsalreadywhen.com/", "title": "It's Already When.",
                "description": "Cybersecurity, minus the hype: what actually mattered, and what to patch first."}
        picture = requests.get("https://itsalreadywhen.com/assets/og-card.png", timeout=TIMEOUT)
        if picture.ok:
            card["thumb"] = ok(requests.post(f"{BSKY}/com.atproto.repo.uploadBlob", data=picture.content, timeout=TIMEOUT,
                                             headers={**h, "Content-Type": "image/png"}))["blob"]
        made = ok(requests.post(f"{BSKY}/com.atproto.repo.createRecord", headers=h, timeout=TIMEOUT, json={
            "repo": did, "collection": "app.bsky.feed.post", "record": {
                "$type": "app.bsky.feed.post", "text": text, "facets": facets, "langs": ["en"],
                "createdAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
                "embed": {"$type": "app.bsky.embed.external", "external": card}}}))
        up = {"uri": made["uri"], "cid": made["cid"]}
    if go and not pinned:  # the rest of the profile goes back exactly as it was
        ok(requests.post(f"{BSKY}/com.atproto.repo.putRecord", headers=h, timeout=TIMEOUT, json={
            **where, "swapRecord": profile["cid"], "record": {**profile["value"], "pinnedPost": up}}))
        print("[bluesky] pinned")
    link = f"https://bsky.app/profile/{s['handle']}/post/{up['uri'].rsplit('/', 1)[-1]}" if up else "not posted"
    print(f"[bluesky] introduction: {link}")


def bluesky_look():
    from pathlib import Path
    s = ok(requests.post(f"{BSKY}/com.atproto.server.createSession", timeout=TIMEOUT, json={
        "identifier": os.environ["BLUESKY_HANDLE"].strip().lstrip("@"), "password": os.environ["BLUESKY_APP_PASSWORD"].strip()}))
    h = {"Authorization": f"Bearer {s['accessJwt']}"}
    where = {"repo": s["did"], "collection": "app.bsky.actor.profile", "rkey": "self"}
    profile = ok(requests.get(f"{BSKY}/com.atproto.repo.getRecord", params=where, headers=h, timeout=TIMEOUT))
    brand = Path(__file__).parent.parent / "assets" / "brand"
    new = {k: ok(requests.post(f"{BSKY}/com.atproto.repo.uploadBlob", data=(brand / f).read_bytes(), timeout=TIMEOUT,
                               headers={**h, "Content-Type": "image/png"}))["blob"]
           for k, f in (("avatar", "profile-picture.png"), ("banner", "banner.png"))}
    ok(requests.post(f"{BSKY}/com.atproto.repo.putRecord", headers=h, timeout=TIMEOUT, json={
        **where, "swapRecord": profile["cid"], "record": {**profile["value"], **new}}))
    print("[bluesky] new picture and banner are up")


def mastodon(go):
    base = os.environ["MASTODON_INSTANCE"].strip().rstrip("/")
    base = base if base.startswith("http") else f"https://{base}"
    h = {"Authorization": f"Bearer {os.environ['MASTODON_ACCESS_TOKEN'].strip()}"}
    # our key may only post, so the profile is read the way any visitor sees it
    me = ok(requests.get(f"{base}/api/v1/accounts/lookup", params={"acct": "itsalreadywhen"}, timeout=TIMEOUT))
    api = f"{base}/api/v1/accounts/{me['id']}/statuses"
    pinned = ok(requests.get(api, params={"pinned": "true"}, timeout=TIMEOUT))
    print(f"[mastodon] @{me['acct']}, pinned now: {[p['url'] for p in pinned] or 'nothing'}")
    plain = lambda p: re.sub(r"<[^>]+>", "", p["content"]).replace("&#39;", "'")
    up = next((p for p in ok(requests.get(api, params={"limit": 40}, timeout=TIMEOUT)) if plain(p).startswith(OPENING)), None)
    if go and not up:
        up = ok(requests.post(f"{base}/api/v1/statuses", headers={**h, "Idempotency-Key": "iaw-introduction"}, timeout=TIMEOUT,
                              data={"status": words() + "\n\n#infosec #cybersecurity #vulnerability", "visibility": "public", "language": "en"}))
    print(f"[mastodon] introduction: {up['url'] if up else 'not posted'}")
    if go and not pinned:
        r = requests.post(f"{base}/api/v1/statuses/{up['id']}/pin", headers=h, timeout=TIMEOUT)
        print("[mastodon] pinned" if r.ok else f"::warning::[mastodon] not pinned, the key isn't allowed to ({r.status_code}): pin it on the site")


if __name__ == "__main__":
    if sys.argv[1:] == ["look"]:
        sys.exit(bluesky_look())
    go, failed = sys.argv[1:] == ["post"], False
    assert len(words(short=True)) <= 300 and len(re.sub(r"https://\S+", "x" * 23, words())) <= 280
    print(words(short=True) + "\n")
    for f in (x, bluesky, mastodon):
        try:
            f(go)
        except Exception as e:
            print(f"::error::{f.__name__}: {type(e).__name__}: {e}")
            failed = True
    sys.exit(failed)
