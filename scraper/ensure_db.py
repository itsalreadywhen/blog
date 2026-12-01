"""
ensure_db.py -- is scraper/articles.db the real, current database? (PLAN.md H6)

The live DB lives in the Actions cache; the copy committed to the repo stops at
2026-06-29. If the cache is ever lost, a workflow would silently carry on with
that stale copy. This exits 0 only when the DB passes SQLite's integrity check,
has at least --min-rows articles, and has fetched something within
--max-age-days; otherwise it exits 1 so the workflow can fall back to the
db-backup release (or refuse to overwrite a good backup with a bad copy).

Run: python scraper/ensure_db.py [--db scraper/articles.db] [--max-age-days 7] [--min-rows 1000]
"""
import argparse
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(Path(__file__).parent / "articles.db"))
    ap.add_argument("--max-age-days", type=float, default=7)
    ap.add_argument("--min-rows", type=int, default=1000)
    a = ap.parse_args()

    p = Path(a.db)
    if not p.exists() or p.stat().st_size == 0:
        print(f"articles.db check: {p} is missing or empty")
        return 1
    try:
        c = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
        ok = c.execute("PRAGMA integrity_check").fetchone()[0]
        rows, newest = c.execute("SELECT COUNT(*), MAX(fetched_at) FROM articles").fetchone()
        c.close()
    except sqlite3.Error as e:
        print(f"articles.db check: unreadable ({e})")
        return 1
    problems = []
    if ok != "ok":
        problems.append(f"integrity_check says {ok!r}")
    if rows < a.min_rows:
        problems.append(f"only {rows} articles (< {a.min_rows})")
    age = None
    if newest:
        ts = datetime.fromisoformat(newest)
        if ts.tzinfo is None:
            ts = ts.replace(tzinfo=timezone.utc)
        age = datetime.now(timezone.utc) - ts
        if age > timedelta(days=a.max_age_days):
            problems.append(f"newest article fetched {age.days} days ago (> {a.max_age_days})")
    else:
        problems.append("no fetched_at values")
    print(f"articles.db check: {rows} articles, newest fetch {newest}"
          + (f" -> PROBLEM: {'; '.join(problems)}" if problems else " -> OK"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
