"""
check_front_matter.py -- deploy guard (PLAN.md H7).

jekyll-build-pages only *logs* a YAML error in a post's front matter and then
publishes anyway, silently dropping that post's date so its URL moves (this
took every Issue URL down on 2026-11-30). Run this before the Jekyll build; it
exits non-zero, failing the deploy, if any post's front matter is broken.

Checks every file in _posts/, _field_notes/, _rtfm/ and _wire/:
  - starts with a --- front-matter block that is closed by a second ---
  - the block parses as a YAML mapping
  - it has a non-empty title and a date
  - the date matches the YYYY-MM-DD prefix of the filename (permalinks use it)

Run: python scraper/check_front_matter.py [repo_root]
"""
import re
import sys
from datetime import date, datetime
from pathlib import Path

import yaml

COLLECTIONS = ("_posts", "_field_notes", "_rtfm", "_wire")


def check_file(path: Path) -> list:
    problems = []
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return ["does not start with a --- front-matter block"]
    end = text.find("\n---\n", 3)
    if end == -1:
        return ["front matter is never closed with ---"]
    try:
        fm = yaml.safe_load(text[4:end])
    except yaml.YAMLError as e:
        first = str(e).splitlines()[0] if str(e) else type(e).__name__
        return [f"front matter is not valid YAML ({first})"]
    if not isinstance(fm, dict):
        return ["front matter is not a key: value mapping"]
    if not str(fm.get("title") or "").strip():
        problems.append("missing or empty title")
    d = fm.get("date")
    if isinstance(d, datetime):
        d = d.date()
    if not isinstance(d, date):
        problems.append(f"missing or unparseable date ({d!r})")
    else:
        m = re.match(r"(\d{4}-\d{2}-\d{2})-", path.name)
        if m and d.isoformat() != m.group(1):
            problems.append(f"date {d} does not match filename date {m.group(1)}")
    return problems


def main(root="."):
    root = Path(root)
    checked, failures = 0, []
    for coll in COLLECTIONS:
        for path in sorted((root / coll).glob("*.md")):
            checked += 1
            for p in check_file(path):
                failures.append(f"{path.relative_to(root).as_posix()}: {p}")
    for f in failures:
        print(f"::error::{f}")
    print(f"Front matter check: {checked} posts, {len(failures)} problem(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
