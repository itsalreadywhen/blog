"""Every offline test, side by side, each in its own copy of the repository. No Claude calls and nothing posted.

    python scraper/tests/run_all.py
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
JOBS = {p.stem: [f"scraper/tests/{p.name}"] for p in sorted(Path(__file__).parent.glob("*_offline.py"))}
JOBS |= {"onboarding": ["scraper/tests/onboarding.py", "--offline"], "front matter": ["scraper/check_front_matter.py"]}


def run(job):
    name, args = job
    start = time.time()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        repo = Path(tmp) / "repo"
        shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git", "__pycache__", "_site"))
        real = (repo / "_data/corrections.yml").read_bytes()
        env = {k: v for k, v in os.environ.items() if k != "GITHUB_STEP_SUMMARY"} | {"PYTHONIOENCODING": "utf-8"}
        try:
            r = subprocess.run([sys.executable, *args], cwd=repo, env=env, capture_output=True, text=True, encoding="utf-8", timeout=300)
            bad, said = r.returncode, r.stdout + r.stderr
        except subprocess.TimeoutExpired:
            bad, said = 1, "took more than five minutes"
        if (repo / "_data/corrections.yml").read_bytes() != real:
            bad, said = 1, said + "\nthe test changed the real corrections list"
    return name, bad, said, time.time() - start


def main():
    failed = 0
    with ThreadPoolExecutor(4) as ex:
        for name, bad, said, took in ex.map(run, JOBS.items()):
            print(f"{'FAILED' if bad else 'ok    '} {name} ({took:.0f}s)")
            if bad:
                failed += 1
                print("\n".join(said.splitlines()[-25:]))
    sys.exit(bool(failed))


if __name__ == "__main__":
    main()
