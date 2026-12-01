"""
check_framework_links.py -- stale-standard check for RTFM (PLAN.md H8).

Two of the first 20 RTFM pieces turned out to be grounded in NIST publications
that had been withdrawn months earlier (SP 800-61 Rev. 2, SP 800-63B). Nothing
noticed. This script collects every framework_url from scraper/rtfm_topics.yml
and from _rtfm/*.md front matter, fetches each one, and reports:

  STALE        a NIST CSRC page showing a "Withdrawn on ..." status banner
               (the banner names what superseded it)
  BROKEN       HTTP 404/410, or a connection error
  UNVERIFIED   the site refused an automated fetch (401/403/429/5xx); reported,
               never treated as stale

Writes a Markdown report to --report (default: framework_report.md) and exits
1 if anything is STALE or BROKEN, 0 otherwise. The workflow turns a failing run
into a GitHub issue.

Run: python scraper/check_framework_links.py [--root .] [--extra URL ...]
"""
import argparse
import re
import sys
import time
from html import unescape
from pathlib import Path

import requests
import yaml

UA = "Mozilla/5.0 (compatible; framework-link-check/1.0; +https://itsalreadywhen.com)"
WITHDRAWN = re.compile(r"Withdrawn on\s+([A-Z][a-z]+ \d{1,2}, \d{4})", re.I)
SUPERSEDED = re.compile(
    r"Superseded by\s+((?:NIST\s+)?(?:SP|FIPS|NISTIR|IR|CSWP)\s+[\w-]+(?:\s+Rev\.\s*\d+)?(?:-\d+)?)", re.I)


def collect(root: Path) -> dict:
    """url -> sorted list of where it is used."""
    uses = {}
    topics = yaml.safe_load((root / "scraper" / "rtfm_topics.yml").read_text(encoding="utf-8")) or []
    for t in topics:
        u = (t.get("framework_url") or "").strip()
        if u:
            uses.setdefault(u, set()).add(f"rtfm_topics.yml: {t.get('topic')}")
    for p in sorted((root / "_rtfm").glob("*.md")):
        m = re.search(r'^framework_url:\s*"?([^"\n]+)"?\s*$', p.read_text(encoding="utf-8"), re.M)
        if m:
            uses.setdefault(m.group(1).strip(), set()).add(f"_rtfm/{p.name}")
    return {u: sorted(w) for u, w in uses.items()}


def check(url: str) -> tuple:
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=30, allow_redirects=True)
    except requests.RequestException as e:
        return "BROKEN", f"request failed: {type(e).__name__}"
    if r.status_code in (404, 410):
        return "BROKEN", f"HTTP {r.status_code}"
    if r.status_code >= 400:
        return "UNVERIFIED", f"HTTP {r.status_code} (site refused an automated check)"
    text = unescape(re.sub(r"<[^>]+>", " ", r.text))
    w = WITHDRAWN.search(text)
    if w:
        s = SUPERSEDED.search(text)
        by = f"; superseded by {s.group(1).strip()}" if s else ""
        return "STALE", f"withdrawn on {w.group(1)}{by}"
    note = f" (redirected to {r.url})" if r.url.rstrip("/") != url.rstrip("/") else ""
    return "OK", f"HTTP {r.status_code}{note}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--report", default="framework_report.md")
    ap.add_argument("--extra", nargs="*", default=[], help="extra URLs to check (self-test)")
    a = ap.parse_args()

    uses = collect(Path(a.root))
    for u in a.extra:
        uses.setdefault(u, ["(self-test)"])
    results = []
    for url in sorted(uses):
        status, detail = check(url)
        results.append((status, url, detail, uses[url]))
        print(f"{status:10} {url}  {detail}")
        time.sleep(1)  # be polite to the standards bodies

    bad = [r for r in results if r[0] in ("STALE", "BROKEN")]
    unverified = [r for r in results if r[0] == "UNVERIFIED"]
    lines = ["Monthly check of every RTFM `framework_url` (PLAN.md H8).", ""]
    if bad:
        lines += ["## Needs attention", ""]
        for status, url, detail, where in bad:
            lines.append(f"- **{status}** {url}: {detail}")
            lines += [f"  - used by {w}" for w in where]
        lines += ["", "Fix: move the piece to the current revision (see F9/F10 in PLAN.md for how), "
                  "update its `framework`/`framework_url`, and the matching entry in `rtfm_topics.yml`.", ""]
    if unverified:
        lines += ["## Could not verify (not counted as stale)", ""]
        lines += [f"- {url}: {detail}" for _, url, detail, _ in unverified]
        lines.append("")
    lines.append(f"Checked {len(results)} URLs: {len(bad)} need attention, "
                 f"{len(unverified)} unverified, {len(results) - len(bad) - len(unverified)} OK.")
    Path(a.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(lines[-1])
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
