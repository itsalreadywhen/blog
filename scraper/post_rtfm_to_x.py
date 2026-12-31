"""
Posts a tweet announcing the latest RTFM article.
Called automatically by the weekly-rtfm GitHub Actions workflow.
Requires env vars: X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_TOKEN_SECRET
"""

import os
import glob
import re
import tweepy
from pathlib import Path

from x_thread import unlinked, utm, with_link

RTFM_DIR = Path(__file__).parent.parent / "_rtfm"
BLOG_URL = "https://itsalreadywhen.com"


def get_latest_article():
    articles = sorted(glob.glob(str(RTFM_DIR / "*.md")), reverse=True)
    return Path(articles[0]) if articles else None


def parse_article(path):
    content = path.read_text(encoding="utf-8")
    title = re.search(r'title:\s*"(.+)"', content)
    summary = re.search(r'summary:\s*"(.+)"', content)
    date = re.search(r"date:\s*(\d{4}-\d{2}-\d{2})", content)

    title_text = title.group(1) if title else "RTFM"
    summary_text = summary.group(1) if summary else ""
    article_date = date.group(1) if date else ""

    slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", path.stem)
    url = f"{BLOG_URL}/rtfm/{article_date.replace('-', '/')}/{slug}/" if article_date else BLOG_URL

    return title_text, summary_text, url


# A small, low-risk set of topic keywords -> an extra, more specific hashtag.
# Supplements (never replaces) the two static tags. Kept intentionally simple.
_TOPIC_TAGS = [
    ("ransomware", "#Ransomware"),
    ("zero-day", "#ZeroDay"),
    ("zero day", "#ZeroDay"),
    ("breach", "#DataBreach"),
    ("phishing", "#Phishing"),
    ("supply chain", "#SupplyChain"),
    ("malware", "#Malware"),
    (" ai ", "#AISecurity"),
    ("cloud", "#CloudSecurity"),
    ("wallet", "#CryptoSecurity"),
]


def extract_topic_tag(text):
    low = f" {text.lower()} "
    for kw, tag in _TOPIC_TAGS:
        if kw in low:
            return tag
    return None


def build_tweet(title, summary, url):
    """One post: the hook, the link, the tags. The link used to sit in a reply because
    X was thought to hide posts with links; X says it doesn't, and a reply is easy to miss."""
    topic_tag = extract_topic_tag(f"{title} {summary}")
    tags = "#CyberSecurity #CISO" + (f" {topic_tag}" if topic_tag else "")
    link = utm(url, "rtfm")
    whole = f"{title}\n\n{summary}"
    room = 276 - 23 - len("Full RTFM") - len(tags) - 6
    return with_link(whole if len(unlinked(whole)) <= room else summary, "Full RTFM", link, tags, title)  # the card carries the headline


def main():
    api_key = os.environ["X_API_KEY"]
    api_secret = os.environ["X_API_SECRET"]
    access_token = os.environ["X_ACCESS_TOKEN"]
    access_token_secret = os.environ["X_ACCESS_TOKEN_SECRET"]

    article_path = get_latest_article()
    if not article_path:
        print("No RTFM article found to tweet.")
        return

    title, summary, url = parse_article(article_path)
    tweet = build_tweet(title, summary, url)

    # The card: the art director picks its words, x_card.py draws it.
    thumb_path = None
    try:
        from art_director import card_for_post
        thumb_path = card_for_post("rtfm", article_path)
    except Exception as e:
        print(f"[x_card] WARNING: card generation failed ({e}); posting without image")

    # Auth: v1 is required for media_upload, v2 Client for create_tweet.
    auth = tweepy.OAuth1UserHandler(api_key, api_secret, access_token, access_token_secret)
    v1 = tweepy.API(auth)
    client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret,
        access_token=access_token,
        access_token_secret=access_token_secret,
    )

    # Upload media if thumbnail was generated
    media_ids = None
    if thumb_path:
        try:
            media = v1.media_upload(thumb_path)
            media_ids = [media.media_id]
            try:
                from art_director import alt_text
                v1.create_media_metadata(media.media_id, alt_text(thumb_path))
            except Exception as e:
                print(f"[x_card] WARNING: no alt text ({e})")
            print(f"[x_card] media_id={media.media_id}")
        except Exception as e:
            print(f"[x_post] WARNING: media upload failed ({e}); posting without image")

    print(f"Posting tweet:\n{tweet}\n")
    kwargs = {"text": tweet}
    if media_ids:
        kwargs["media_ids"] = media_ids
    response = client.create_tweet(**kwargs)
    tweet_id = response.data["id"]
    print(f"Tweet posted: https://x.com/itsalreadywhen/status/{tweet_id}")


if __name__ == "__main__":
    main()
