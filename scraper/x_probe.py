"""Branch-only: can the X keys read our own numbers? Reads five posts, writes nothing."""
import os, tweepy
c = tweepy.Client(consumer_key=os.environ["X_API_KEY"], consumer_secret=os.environ["X_API_SECRET"], access_token=os.environ["X_ACCESS_TOKEN"], access_token_secret=os.environ["X_ACCESS_TOKEN_SECRET"])
try:
    me = c.get_me(user_auth=True, user_fields=["public_metrics"]).data
    print("ME", me.public_metrics)
    r = c.get_users_tweets(me.id, max_results=5, exclude=["replies", "retweets"], tweet_fields=["created_at", "public_metrics", "non_public_metrics"], expansions=["attachments.media_keys"], media_fields=["alt_text"], user_auth=True)
    for t in r.data or []:
        print("POST", t.created_at, t.public_metrics, t.non_public_metrics, t.text[:40].replace("\n", " "))
except Exception as e:
    print("PROBE FAILED", type(e).__name__, e)
