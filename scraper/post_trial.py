"""Branch-only trial: run the three X posters against a fake X. Nothing is posted."""
import os, shutil, sys, types
from pathlib import Path
Path("cards").mkdir(exist_ok=True)
n = [0]
class API:
    def __init__(self, *a): pass
    def create_media_metadata(self, i, a): print("ALT", a)
    def media_upload(self, p):
        n[0] += 1; shutil.copy(p, f"cards/post{n[0]}.png"); return types.SimpleNamespace(media_id=n[0])
class Client:
    def __init__(self, **k): pass
    def create_tweet(self, **k):
        print("FAKE POST", k.get("media_ids"), len(k["text"])); return types.SimpleNamespace(data={"id": 1})
sys.modules["tweepy"] = types.SimpleNamespace(OAuth1UserHandler=lambda *a: None, API=API, Client=Client)
for k in ("X_API_KEY", "X_API_SECRET", "X_ACCESS_TOKEN", "X_ACCESS_TOKEN_SECRET"): os.environ[k] = "x"
import post_field_note_to_x, post_rtfm_to_x, post_to_x
for m in (post_field_note_to_x, post_rtfm_to_x, post_to_x): m.main()
assert n[0] == 3, n
print("ALL THREE OK")
