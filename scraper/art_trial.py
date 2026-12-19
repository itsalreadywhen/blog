"""Branch-only trial: cards for recent posts, nothing is posted."""
import glob
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
import yaml
from art_director import make_card
from claude_client import make_client
Path("cards").mkdir(exist_ok=True)
client = make_client()
jobs = [("field_note", p) for p in sorted(glob.glob("_field_notes/*.md"))[-5:]] + [("issue", sorted(glob.glob("_posts/*.md"))[-1])] + [("rtfm", p) for p in sorted(glob.glob("_rtfm/*.md"))[-2:]]
def go(j):
    kind, p = j
    _, fm, body = Path(p).read_text(encoding="utf-8").split("---", 2)
    fm = yaml.safe_load(fm)
    d = date.fromisoformat(Path(p).name[:10])
    make_card(kind, fm["title"], f"{fm.get('summary', '')}\n{body}", f"{d:%B} {d.day}", client, out_path=f"cards/{kind}-{Path(p).name[:10]}.png")
with ThreadPoolExecutor(4) as ex:
    list(ex.map(go, jobs))
