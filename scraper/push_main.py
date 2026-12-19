"""Push the commit this job just made to main, when another job may have pushed first.

    python scraper/push_main.py

Two jobs write the list of public corrections (the Wire and the daily platform check). When both
add one, git can't tell which to keep, and the answer is both. Everything else a job writes is its
own, so any other clash stops here, with the work undone rather than half done.
"""
import os
import subprocess
import sys
import time

import yaml

LEDGER = "_data/corrections.yml"
OURS = ("scraper/wire_notes.json", "scraper/wire_sources.json", "scraper/wire_posted.json")  # only the Wire writes these


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "GIT_EDITOR": "true"})
    return r.returncode, r.stdout, r.stderr


def both(base, theirs, mine):
    """Every correction on main, with the ones this job added on top."""
    base, theirs, mine = (yaml.safe_load(x) or [] for x in (base, theirs, mine))
    return [r for r in mine if r not in base and r not in theirs] + theirs


def settle(path):
    """Resolve one clash. In a rebase, stage 2 is main and stage 3 is this job's version."""
    base, theirs, mine = (git("show", f":{n}:{path}")[1] for n in (1, 2, 3))
    if path == LEDGER:
        text = yaml.safe_dump(both(base, theirs, mine), allow_unicode=True, sort_keys=False, width=1000)
    elif path in OURS:
        text = mine
    else:
        return False
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return git("add", path)[0] == 0


def rebase():
    code, _, err = git("rebase", "--autostash", "origin/main")
    for _ in range(10):
        if code == 0:
            return True
        clash = git("diff", "--name-only", "--diff-filter=U")[1].split()
        if not clash or not all([settle(p) for p in clash]):
            print(f"::warning::could not combine {', '.join(clash) or 'the changes'} {err.strip()[:300]}")
            git("rebase", "--abort")
            return False
        print(f"combined with another job's change: {', '.join(clash)}")
        code, _, err = git("rebase", "--continue")
    git("rebase", "--abort")
    return False


def main(tries=5, pause=5):
    for n in range(1, tries + 1):
        if git("fetch", "origin", "main")[0] == 0 and rebase():
            code, _, err = git("push", "origin", "HEAD:main")
            if code == 0:
                print("pushed")
                return 0
            print(f"push refused: {err.strip()[:300]}")
        time.sleep(n * pause)
    print(f"::error::push to main failed after {tries} attempts")
    return 1


if __name__ == "__main__":
    sys.exit(main())
