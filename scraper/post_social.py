"""
post_social.py -- announce the latest post on Bluesky and Mastodon (PLAN.md G2).

    python scraper/post_social.py field_note|rtfm|issue

Unlike X, both networks treat links normally, so each gets ONE post that
carries the link (Bluesky as a link card, Mastodon as a plain URL that it
turns into a preview card from the page's Open Graph tags).

Each network is optional and switches on by itself once its secrets exist:
  Bluesky:  BLUESKY_HANDLE, BLUESKY_APP_PASSWORD   (an app password, not the
            account password: Settings > Privacy and security > App passwords)
  Mastodon: MASTODON_INSTANCE (e.g. https://infosec.exchange),
            MASTODON_ACCESS_TOKEN (Preferences > Development > New
            application, scope write:statuses)
A failure on one network is reported and does not stop the other. The
workflow step runs with continue-on-error, so it never blocks the X post.

Set SOCIAL_DRY_RUN=1 to print what would be posted without posting.
`post_social.py check` signs in to each configured network and posts nothing
(run by the manual social-check workflow).
"""
import glob
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from x_thread import utm

ROOT = Path(__file__).parent.parent
BLOG_URL = "https://itsalreadywhen.com"
TIMEOUT = 30

KINDS = {
    # kind: (folder, url prefix, base tags, card label, campaign)
    "field_note": ("_field_notes", "/field-notes", ["CyberSecurity", "BlueTeam"], "Field Note", "field_note"),
    "rtfm": ("_rtfm", "/rtfm", ["CyberSecurity", "InfoSec"], "RTFM", "rtfm"),
    "issue": ("_posts", "", ["CyberSecurity", "ThreatIntel"], "Weekly Issue", "issue"),
    "wire": ("_wire", "/wire", ["CyberSecurity"], "The Wire", "wire"),   # posted by wire_social.py
}

# Same small keyword -> tag map the X posters use.
_TOPIC_TAGS = [
    ("ransomware", "Ransomware"), ("zero-day", "ZeroDay"), ("zero day", "ZeroDay"),
    ("breach", "DataBreach"), ("phishing", "Phishing"), ("supply chain", "SupplyChain"),
    ("malware", "Malware"), (" ai ", "AISecurity"), ("cloud", "CloudSecurity"),
    ("wallet", "CryptoSecurity"),
]


def _fm_value(text, key):
    m = re.search(rf'^{key}:\s*"((?:[^"\\]|\\.)*)"', text, re.M) or re.search(rf"^{key}:\s*(.+)$", text, re.M)
    return m.group(1).strip().replace('\\"', '"') if m else ""


def latest(kind):
    folder = KINDS[kind][0]
    files = sorted(glob.glob(str(ROOT / folder / "*.md")), reverse=True)
    files = [f for f in files if "issue-000" not in f]
    return one(kind, Path(files[0])) if files else None


def one(kind, path):
    """What the posters need to know about one page."""
    folder, prefix, tags, label, campaign = KINDS[kind]
    text = path.read_text(encoding="utf-8")
    date = path.stem[:10]
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    url = f"{BLOG_URL}{prefix}/{date.replace('-', '/')}/{slug}/"
    summary = _fm_value(text, "summary")
    title = _fm_value(text, "title") or label
    low = f" {summary.lower()} "
    extra = next((t for kw, t in _TOPIC_TAGS if kw in low), None)
    if extra and extra not in tags:
        tags = tags + [extra]
    return {"kind": kind, "path": path, "date": date, "url": url, "title": title,
            "summary": summary, "tags": tags, "label": label, "campaign": campaign}


def _trim(text, limit, instead=""):
    from x_thread import trim
    return trim(text, limit, instead)


# --- Bluesky ------------------------------------------------------------------
BSKY = "https://bsky.social/xrpc"
BSKY_LIMIT = 300            # graphemes; plain chars is a safe stand-in here


def bluesky_text(post):
    tag_line = " ".join("#" + t for t in post["tags"])
    body = _trim(post["summary"] or post["title"], BSKY_LIMIT - len(tag_line) - 2, post["title"])
    return f"{body}\n\n{tag_line}"


def _tag_facets(text):
    """Bluesky needs explicit facets (UTF-8 byte offsets) for clickable tags."""
    facets = []
    for m in re.finditer(r"(?<!\w)#(\w+)", text):
        start = len(text[: m.start()].encode("utf-8"))
        end = start + len(m.group(0).encode("utf-8"))
        facets.append({"index": {"byteStart": start, "byteEnd": end},
                       "features": [{"$type": "app.bsky.richtext.facet#tag", "tag": m.group(1)}]})
    return facets


def _thumb_bytes(post):
    """The same card image the X posts use, as JPEG under Bluesky's ~1 MB cap."""
    try:
        import io
        from PIL import Image
        from art_director import card_for_post
        png = card_for_post(post["kind"], post["path"])
        buf = io.BytesIO()
        Image.open(png).convert("RGB").save(buf, "JPEG", quality=85, optimize=True)
        data = buf.getvalue()
        return data if len(data) < 950_000 else None
    except Exception as e:
        print(f"[bluesky] no thumbnail ({e})")
        return None


def post_bluesky(post, dry):
    handle, password = os.environ.get("BLUESKY_HANDLE"), os.environ.get("BLUESKY_APP_PASSWORD")
    if not (handle and password):
        print("[bluesky] skipped: BLUESKY_HANDLE / BLUESKY_APP_PASSWORD not set")
        return True
    text = bluesky_text(post)
    link = utm(post["url"], post["campaign"], source="bluesky")
    print(f"[bluesky] text ({len(text)} chars):\n{text}\n[bluesky] card: {link}")
    if dry:
        return True
    s = requests.post(f"{BSKY}/com.atproto.server.createSession",
                      json={"identifier": handle.strip().lstrip("@"), "password": password.strip()}, timeout=TIMEOUT)
    s.raise_for_status()
    sess = s.json()
    auth = {"Authorization": f"Bearer {sess['accessJwt']}"}
    external = {"uri": link, "title": post["title"], "description": _trim(post["summary"], 280)}
    thumb = _thumb_bytes(post)
    if thumb:
        b = requests.post(f"{BSKY}/com.atproto.repo.uploadBlob", data=thumb, timeout=TIMEOUT,
                          headers={**auth, "Content-Type": "image/jpeg"})
        if b.ok:
            external["thumb"] = b.json()["blob"]
        else:
            print(f"[bluesky] thumbnail upload failed ({b.status_code}); posting without it")
    record = {
        "$type": "app.bsky.feed.post",
        "text": text,
        "facets": _tag_facets(text),
        "langs": ["en"],
        "createdAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
        "embed": {"$type": "app.bsky.embed.external", "external": external},
    }
    r = requests.post(f"{BSKY}/com.atproto.repo.createRecord", headers=auth, timeout=TIMEOUT,
                      json={"repo": sess["did"], "collection": "app.bsky.feed.post", "record": record})
    r.raise_for_status()
    rkey = r.json()["uri"].rsplit("/", 1)[-1]
    print(f"[bluesky] posted: https://bsky.app/profile/{sess['handle']}/post/{rkey}")
    return {"id": r.json()["uri"], "cid": r.json()["cid"]}


# --- Mastodon -----------------------------------------------------------------
MASTO_LIMIT = 500           # every URL counts as 23 characters


def mastodon_text(post):
    link = utm(post["url"], post["campaign"], source="mastodon")
    tag_line = " ".join("#" + t for t in post["tags"])
    room = MASTO_LIMIT - 23 - len(tag_line) - 4
    body = _trim(post["summary"] or post["title"], room, post["title"])
    return f"{body}\n\n{link}\n\n{tag_line}"


def post_mastodon(post, dry):
    instance, token = os.environ.get("MASTODON_INSTANCE"), os.environ.get("MASTODON_ACCESS_TOKEN")
    if not (instance and token):
        print("[mastodon] skipped: MASTODON_INSTANCE / MASTODON_ACCESS_TOKEN not set")
        return True
    instance = instance.strip().rstrip("/")
    if not instance.startswith("http"):
        instance = "https://" + instance
    text = mastodon_text(post)
    print(f"[mastodon] text:\n{text}")
    if dry:
        return True
    for wait in (20, 60, 180, 0):
        # the key makes a repeat safe: the server posts it once
        r = requests.post(f"{instance}/api/v1/statuses", timeout=TIMEOUT,
                          headers={"Authorization": f"Bearer {token.strip()}",
                                   "Idempotency-Key": f"iaw-{post['path'].stem}"},
                          data={"status": text, "visibility": "public", "language": "en"})
        if r.status_code not in (429, 500, 502, 503, 504) or not wait:
            break
        print(f"[mastodon] server said {r.status_code}; trying again in {wait}s")
        time.sleep(wait)
    r.raise_for_status()
    print(f"[mastodon] posted: {r.json().get('url')}")
    return {"id": str(r.json().get("id"))}


def check():
    """Sign in to each configured network without posting."""
    ok = True
    handle, password = os.environ.get("BLUESKY_HANDLE"), os.environ.get("BLUESKY_APP_PASSWORD")
    if handle and password:
        r = requests.post(f"{BSKY}/com.atproto.server.createSession",
                          json={"identifier": handle.strip().lstrip("@"), "password": password.strip()}, timeout=TIMEOUT)
        print(f"[bluesky] sign-in {'OK as ' + r.json()['handle'] if r.ok else 'FAILED: ' + str(r.status_code) + ' ' + r.text[:200]}")
        ok = ok and r.ok
    else:
        print("[bluesky] not configured")
    instance, token = os.environ.get("MASTODON_INSTANCE"), os.environ.get("MASTODON_ACCESS_TOKEN")
    if instance and token:
        instance = instance.strip().rstrip("/")
        if not instance.startswith("http"):
            instance = "https://" + instance
        r = requests.get(f"{instance}/api/v1/accounts/verify_credentials", timeout=TIMEOUT,
                         headers={"Authorization": f"Bearer {token.strip()}"})
        if r.ok:
            print(f"[mastodon] token OK as @{r.json()['acct']} on {instance}")
        elif r.status_code == 403:
            print("[mastodon] token accepted but lacks the 'profile' scope, so it can't be checked without posting")
        else:
            print(f"[mastodon] token FAILED: {r.status_code} {r.text[:200]}")
            ok = False
    else:
        print("[mastodon] not configured")
    if not ok:
        sys.exit(1)


def main():
    kind = sys.argv[1] if len(sys.argv) > 1 else ""
    if kind == "check":
        return check()
    if kind not in KINDS:
        sys.exit(f"usage: post_social.py {'|'.join(KINDS)}")
    post = latest(kind)
    if not post:
        print(f"No {kind} found.")
        return
    dry = os.environ.get("SOCIAL_DRY_RUN") == "1"
    ok = True
    for fn in (post_bluesky, post_mastodon):
        try:
            ok = fn(post, dry) and ok
        except Exception as e:
            print(f"[{fn.__name__[5:]}] FAILED: {e}")
            ok = False
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
