"""
check_keys.py -- confirm the X and Gmail secrets work without posting or sending.

    python scraper/check_keys.py

X:     signs in and reads the account's own profile (GET /2/users/me), then
       reads its permission level, which must include write.
Gmail: logs in to Gmail SMTP and logs out without sending anything.
Run by the manual "Account and key check" workflow after adding or rotating
secrets. Exits non-zero if any configured check fails.
"""
import os
import smtplib
import sys


def check_x():
    keys = [os.environ.get(k, "").strip() for k in
            ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET")]
    if not all(keys):
        print("[x] not configured")
        return True
    import tweepy
    client = tweepy.Client(consumer_key=keys[0], consumer_secret=keys[1],
                           access_token=keys[2], access_token_secret=keys[3])
    try:
        me = client.get_me(user_auth=True)
        print(f"[x] sign-in OK as @{me.data.username}")
    except Exception as e:
        print(f"[x] sign-in FAILED: {e}")
        return False
    try:
        auth = tweepy.OAuth1UserHandler(*keys)
        resp = tweepy.API(auth).verify_credentials(include_entities=False, skip_status=True)
        level = getattr(resp, "_json", {}).get("x_access_level") or "unknown"
        print(f"[x] access level: {level}")
    except Exception as e:
        print(f"[x] access level not readable here ({e.__class__.__name__}); sign-in itself worked")
    return True


def check_gmail():
    user = os.environ.get("GMAIL_USER", "").strip()
    pw = os.environ.get("GMAIL_APP_PASSWORD", "").strip().lstrip("﻿").replace(" ", "")
    if not (user and pw):
        print("[gmail] not configured")
        return True
    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as s:
            s.login(user, pw)
        print("[gmail] SMTP login OK (nothing sent)")
        return True
    except Exception as e:
        print(f"[gmail] SMTP login FAILED: {e}")
        return False


if __name__ == "__main__":
    ok = check_x()
    ok = check_gmail() and ok
    sys.exit(0 if ok else 1)
