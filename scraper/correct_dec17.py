"""One-off: the December 17 correction, approved by the publisher. Run once."""
import os
import sys
from datetime import datetime, timezone

import requests
import tweepy

TEXT = ("Correction to our December 17 post: only one of the two Microsoft IIS flaws, NemesIIS, is linked to the "
        "Justice Department and Trend Micro breaches, and the Justice Department link is reported, not confirmed.")
E = {k: v.strip() for k, v in os.environ.items()}
BSKY = "https://bsky.social/xrpc"


def x():
    c = tweepy.Client(consumer_key=E["X_API_KEY"], consumer_secret=E["X_API_SECRET"],
                      access_token=E["X_ACCESS_TOKEN"], access_token_secret=E["X_ACCESS_TOKEN_SECRET"])
    return "https://x.com/itsalreadywhen/status/" + str(c.create_tweet(text=TEXT).data["id"])


def bluesky():
    s = requests.post(f"{BSKY}/com.atproto.server.createSession", timeout=30,
                      json={"identifier": E["BLUESKY_HANDLE"].lstrip("@"), "password": E["BLUESKY_APP_PASSWORD"]})
    s.raise_for_status()
    s = s.json()
    auth = {"Authorization": f"Bearer {s['accessJwt']}"}
    r = requests.get(f"{BSKY}/com.atproto.repo.listRecords", headers=auth, timeout=30,
                     params={"repo": s["did"], "collection": "app.bsky.feed.post", "limit": 20})
    r.raise_for_status()
    if any(p["value"].get("text") == TEXT for p in r.json()["records"]):
        return "already there"
    r = requests.post(f"{BSKY}/com.atproto.repo.createRecord", headers=auth, timeout=30, json={
        "repo": s["did"], "collection": "app.bsky.feed.post",
        "record": {"$type": "app.bsky.feed.post", "text": TEXT, "langs": ["en"],
                   "createdAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")}})
    r.raise_for_status()
    return "post " + r.json()["uri"].rsplit("/", 1)[-1]


def mastodon():
    host = E["MASTODON_INSTANCE"].rstrip("/")
    host = host if host.startswith("http") else "https://" + host
    r = requests.post(f"{host}/api/v1/statuses", timeout=30,
                      headers={"Authorization": f"Bearer {E['MASTODON_ACCESS_TOKEN']}", "Idempotency-Key": "iaw-correction-2026-12-17"},
                      data={"status": TEXT, "visibility": "public", "language": "en"})
    r.raise_for_status()
    return "status " + str(r.json()["id"])


bad = 0
for f in (x, bluesky, mastodon):
    try:
        print(f"RESULT {f.__name__}: {f()}")
    except Exception as e:
        bad = 1
        print(f"RESULT {f.__name__}: FAILED {type(e).__name__}: {str(e)[:200]}")
sys.exit(bad)
