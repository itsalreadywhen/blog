"""
Shared helper for building verified resource links (NVD, SigmaHQ) from CVE IDs
found in generated text. Links are constructed programmatically from the CVE ID
itself, never LLM-generated, to avoid hallucinated URLs.
"""

import datetime
import math
import re
from pathlib import Path

CVE_PATTERN = re.compile(r"CVE-\d{4}-\d{4,7}")

# GitHub Pages baseurl for this blog. Hardcoded (not `{{ site.baseurl }}`) so the
# internal links don't depend on Liquid being rendered inside post bodies.
_BASEURL = ""  # site is served from the root of itsalreadywhen.com
_FNAME_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})-(.+)\.md$")
# collection dir -> URL prefix (Issues have no prefix; the others are namespaced).
_COLLECTIONS = [("_posts", ""), ("_field_notes", "/field-notes"), ("_rtfm", "/rtfm")]


# --- topical "Related" ranking -------------------------------------------------
# History: Related was first the 3 most-recent posts (dead-ended readers), then a
# raw keyword-frequency overlap. That version scored each candidate's WHOLE file,
# including its own Related/Sources lists, so already-popular posts kept winning,
# and it summed raw counts, so long Issues beat short notes. (PLAN.md F6)
#
# Now each post is reduced to its own body (no Related / Resources / Sources /
# footer), and candidates are scored on DISTINCT shared signals:
#   shared CVE ID            x5
#   shared distinctive name  x1.5 x rarity (log inverse frequency across posts)
#   shared title term        x1
# The total is damped for very long candidates. A capitalised word that the
# archive also writes in lowercase ("Central", "There") is not a name.
#
# Topics (_data/topics.yml, matched the way the site matches them) keep the pick
# on subject: shared topics add to the score, and a post
# qualifies only on a shared CVE, or on a shared topic plus a shared name from
# its own title or summary (a passing mention is not enough). If too few posts qualify, back-fill prefers
# posts on the same topics (rarer topics count more) that are close in date.
# At most _PER_COLL picks come from one collection, so readers see Issues, Field
# Notes and RTFM. Deterministic: reads real files, so no URL is ever invented.
_MIN_SCORE = 9
_TOPIC_WEIGHT = 6
_FILL_DAYS = 400  # in back-fill, this many days apart cancels a perfect topic match
_PER_COLL = 2
_STOP = set(
    "the a an and or of to in on at for is are was were be been by from as with "
    "that this it its you your their they them we our not but if how why what "
    "which when while then than into about over after before more most some any "
    "all can will just like one two new today week weekly daily field note notes "
    "issue rtfm read follow subscribe rss related resources here there also only "
    "very much many made make using used".split()
)
# Capitalised words too generic to signal a shared story.
_NAME_STOP = set(
    """The This That These Those What When Where Which While With Without Your You Our Its
    And But For From Into Over Under After Before Again Still Just Also Both Each Every Some Most
    Patch Now Today Action Field Note Week Issue Verdict Breaches Vulnerabilities Threat Actors
    Campaigns Bigger Picture Resources Related More Search Sigma NVD CVE CVSS KEV CISA RCE PoC
    Microsoft Windows Google Linux Apple Android Cloud Security Critical Zero Day Zero-Day
    January February March April May June July August September October November December
    Monday Tuesday Wednesday Thursday Friday Saturday Sunday If In On At As Of To By An A Is Are
    Update Apply Rotate Review Audit Hunt Treat Inventory Disable Restrict Check Confirm Verify
    New Old Two Three Four Five One First Second Third Active Actively Exploited Exploitation
    Attackers Attack Attacks Hackers Ransomware Malware Phishing Breach Data Users Customers
    Standard Doing Right Breaks Down Bottom Line Sources Assume Do Don't Not No Yes It's
    US U.S. AI API SSH VPN MFA""".split()
)
_MD_LINK = re.compile(r"\[([^\]]+)\]\([^)]+\)")
_NAME_RE = re.compile(r"\b(?:[A-Z][A-Za-z0-9]+(?:[-.][A-Za-z0-9]+)*|[a-z]+[A-Z][A-Za-z0-9]*)\b")
_CUT_MARKERS = ("\n## Resources", "\n## Sources", "\n## Related", "\n---\n")


def _core(body: str) -> str:
    """The post's own prose: drop everything from Resources/Sources/Related or
    the footer rule onward, so other posts' titles can't leak into scoring."""
    body = (body or "").replace("\r\n", "\n")
    cut = len(body)
    for m in _CUT_MARKERS:
        i = body.find(m)
        if i != -1:
            cut = min(cut, i)
    return _MD_LINK.sub(r"\1", body[:cut])


def _keywords(text: str) -> set:
    text = re.sub(r"`[^`]*`", " ", _MD_LINK.sub(r"\1", text or ""))
    out = set()
    for w in re.findall(r"[a-zA-Z][a-zA-Z0-9\-']{2,}", text.lower()):
        w = w.strip("-'")
        if len(w) >= 3 and w not in _STOP:
            out.add(w)
    return out


def _signals(title: str, body: str) -> dict:
    core = _core(body)
    names = {n.lower() for n in _NAME_RE.findall(f"{title} {core}")
             if n not in _NAME_STOP and len(n) > 2 and not n.startswith("CVE")}
    return {
        "cves": set(CVE_PATTERN.findall(f"{title} {core}")),
        "names": names,
        "title": _keywords(title),
    }


def _topic_rules(root) -> dict:
    """slug -> keywords from _data/topics.yml; {} if unreadable, in which case
    Related falls back to names and dates rather than stopping a publish."""
    try:
        import yaml
        data = yaml.safe_load((Path(root) / "_data" / "topics.yml").read_text(encoding="utf-8"))
        return {t["slug"]: t["keywords"] for t in data}
    except Exception as e:
        print(f"[related] topics unavailable: {e}")
        return {}


def _topics_of(text: str, rules: dict) -> set:
    """Same matching as _includes/topic-text.html."""
    t = f" {text} ".lower().replace("\u2019", "'").replace("\u2018", "'")
    t = re.sub(r'[\u201c\u201d.,:;!?"()\[\]/|]', " ", t)
    return {slug for slug, kws in rules.items() if any(k in t for k in kws)}


def _relevance(cur: dict, cand: dict, df: dict, total: int) -> float:
    """Shared CVEs, plus shared names weighted by rarity (log inverse document
    frequency), plus shared title terms; damped for very long candidates so a
    1,300-word Issue naming 80 vendors doesn't win on volume alone."""
    rare = sum(math.log(total / df.get(n, 1)) for n in cur["names"] & cand["names"])
    raw = (5 * len(cur["cves"] & cand["cves"])
           + 1.5 * rare
           + len((cur["title"] | cur["names"]) & cand["title"]))
    return raw / (1 + len(cand["names"]) / 150)


def _post_text(path: Path):
    """(title, body) for a post file; body is the markdown minus front-matter."""
    try:
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError:
        return "", ""
    m = re.search(r'^title:\s*"(.+?)"', text, re.M)
    title = m.group(1) if m else ""
    body = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)
    return title, body


def _related_links(root, current_filename: str, limit: int, current_text: str,
                   topic_text: str = ""):
    root = Path(root)
    rules = _topic_rules(root)
    cur_topics = _topics_of(topic_text, rules)
    lower = {}  # word -> number of posts that write it in lowercase
    cur = _signals("", current_text) if current_text else None
    cands = []  # (filename, coll, url, title, signals, topics)
    for coll, prefix in _COLLECTIONS:
        try:
            files = list((root / coll).glob("*.md"))
        except OSError:
            files = []
        for p in files:
            if p.name == current_filename:
                continue
            m = _FNAME_RE.match(p.name)
            if not m:
                continue
            y, mo, d, slug = m.groups()
            if coll == "_posts" and slug == "issue-000":
                continue  # the launch post is not related to anything
            url = f"{_BASEURL}{prefix}/{y}/{mo}/{d}/{slug}/"
            title, body = _post_text(p)
            title = title or slug.replace("-", " ").strip().capitalize()
            m = re.search(r'^summary:\s*"(.+?)"\s*$', p.read_text(encoding="utf-8"), re.M)
            headline = f"{title} {m.group(1) if m else ''}"
            topics = _topics_of(headline, rules)
            for w in set(re.findall(r"\b[a-z][a-z0-9.-]+\b", _core(body))):
                w = w.rstrip(".-")
                lower[w] = lower.get(w, 0) + 1
            sig = _signals(title, body)
            # names the post is about, not just ones it mentions in passing
            sig["main"] = {n.lower() for n in _NAME_RE.findall(headline)} & sig["names"]
            cands.append((p.name, coll, url, title, sig, topics))
    if cur:
        cur["names"] = {n for n in cur["names"] if lower.get(n, 0) < 2}

    # Rarity weight per name: a vendor named in two posts is a far stronger
    # link than one named in forty.
    df = {}
    tdf = {}
    for *_, sig, topics in cands:
        for t in topics:
            tdf[t] = tdf.get(t, 0) + 1
        for n in sig["names"]:
            df[n] = df.get(n, 0) + 1
    total = max(len(cands), 1)
    day = datetime.date.fromisoformat(current_filename[:10])
    entries = []  # (score, filename, coll, url, title, qualifies, fill rank)
    for name, coll, url, title, sig, topics in cands:
        shared = cur_topics & topics
        # rarity-weighted overlap, 0 to 1, so a post tagged with everything
        # does not match everything
        def weight(ts):
            return sum(math.log(total / tdf[t]) for t in ts if t in tdf)
        overlap = weight(shared) / (weight(cur_topics | topics) or 1)
        same_topic = _TOPIC_WEIGHT * overlap
        score = (_relevance(cur, sig, df, total) if cur else 0) + same_topic
        cves = bool(cur and cur["cves"] & sig["cves"])
        names = len(cur["names"] & sig["main"]) if cur else 0
        ok = score >= _MIN_SCORE and (cves or (names and (shared or not cur_topics)))
        gap = abs((datetime.date.fromisoformat(name[:10]) - day).days)
        entries.append((score, name, coll, url, title, ok, (not shared, gap / _FILL_DAYS - overlap, name)))
    entries.sort(key=lambda e: (e[0], e[1]), reverse=True)

    picked, per_coll = [], {}
    for e in entries:  # topical picks first, capped per collection
        if len(picked) >= limit:
            break
        if not e[5] or per_coll.get(e[2], 0) >= _PER_COLL:
            continue
        picked.append(e)
        per_coll[e[2]] = per_coll.get(e[2], 0) + 1
    if len(picked) < limit:
        # No more shared stories: offer posts on the same topics, one from each
        # collection not yet represented first, closest in date as tie-break.
        # With no shared topic this is simply the contemporaries of the post.
        fill = sorted(entries, key=lambda e: e[6])
        for coll, _ in _COLLECTIONS:
            if len(picked) >= limit or per_coll.get(coll):
                continue
            best = next((e for e in fill if e[2] == coll and not e[6][0]), None)
            if best:
                picked.append(best)
                per_coll[coll] = 1
        for e in fill:
            if len(picked) >= limit:
                break
            if e not in picked and per_coll.get(e[2], 0) < _PER_COLL:
                picked.append(e)
                per_coll[e[2]] = per_coll.get(e[2], 0) + 1
    return picked


def build_related_section(root, current_filename: str, limit: int = 3,
                          current_text: str = "", topic_text: str = "") -> str:
    """Link the `limit` most RELEVANT other posts across every collection, plus
    the section indexes, so a reader has a path deeper into the site."""
    picked = _related_links(root, current_filename, limit, current_text, topic_text)
    if not picked:
        return ""
    out = ["## Related", ""]
    out += [f"- [{t}]({u})" for _, _, _, u, t, *_ in picked]
    out += [
        "",
        f"More: [Issues]({_BASEURL}/) · [Field Notes]({_BASEURL}/field-notes/) · [RTFM]({_BASEURL}/rtfm/)",
    ]
    return "\n".join(out) + "\n"


def build_resources_section(content, heading="## Resources"):
    cves = sorted(set(CVE_PATTERN.findall(content)))
    if not cves:
        return ""

    lines = [f"{heading}\n", ("Official NVD records for each CVE above, plus a search of the public SigmaHQ rule "
                         "repository. A new CVE often has no detection rule yet, so an empty search is normal.\n")]
    for cve in cves:
        nvd_url = f"https://nvd.nist.gov/vuln/detail/{cve}"
        sigma_url = f"https://github.com/SigmaHQ/sigma/search?q={cve}"
        lines.append(f"- **{cve}**: [NVD advisory]({nvd_url}) · [Search SigmaHQ for detection rules]({sigma_url})")

    return "\n".join(lines) + "\n"


def insert_before_signoff(content, resources):
    """Inserts the resources block before a trailing italicized sign-off line, if present."""
    if not resources:
        return content
    body_lines = content.splitlines()
    if body_lines and body_lines[-1].strip().startswith("*") and body_lines[-1].strip().endswith("*"):
        sign_off = body_lines.pop()
        return "\n".join(body_lines).rstrip() + "\n\n" + resources + "\n" + sign_off
    return content + "\n\n" + resources


# --- Sources (F4) ---------------------------------------------------------
# The model never writes a URL. It returns the 1-based numbers of the articles
# it drew on ("SOURCES: 3, 7, 12"); code maps them to rows from articles.db.
_SOURCES_LINE = re.compile(r"^\s*SOURCES:\s*(.*)$", re.I)


def extract_sources(body):
    """Remove any SOURCES: line from the body; return (indices, body)."""
    idx, keep = [], []
    for line in (body or "").splitlines():
        m = _SOURCES_LINE.match(line)
        if m:
            idx += [int(n) for n in re.findall(r"\d+", m.group(1))]
        else:
            keep.append(line)
    return idx, "\n".join(keep).strip()


def build_sources_section(articles, indices, heading="## Sources", limit=8):
    """Markdown list of the cited articles. `articles` are DB rows whose first
    three fields are (title, url, source). Out-of-range or duplicate indices
    are dropped; returns "" when nothing valid was cited."""
    seen, lines = set(), []
    for i in indices:
        if not 1 <= i <= len(articles):
            continue
        title, url, source = articles[i - 1][:3]
        if url in seen or not str(url).startswith(("https://", "http://")):
            continue
        seen.add(url)
        safe = " ".join(str(title).split()).replace("[", "(").replace("]", ")")
        lines.append(f"- [{safe}]({url}) ({source})")
        if len(lines) >= limit:
            break
    if not lines:
        return ""
    return f"{heading}\n\nThe reporting this post draws on:\n\n" + "\n".join(lines) + "\n"


# --- In-body concept links (F12) --------------------------------------------
# Deterministic: a fixed list of precise phrases, each pointing at the RTFM
# piece that explains it. A phrase only links if that RTFM file exists, so the
# queued topics (KEV, edge devices, leaked secrets...) switch on by themselves
# the Wednesday their piece publishes. First mention per target, at most 3 per
# post, never in headings, existing links, code, URLs, or the Resources /
# Sources / Related blocks. No model involvement, so no invented links.
CONCEPT_LINKS = [
    # published pieces
    (r"phishing-resistant (?:MFA|multi-factor authentication|authentication|authenticators?)|MFA fatigue|push[- ]bombing", "mfa-fatigue-and-push-bombing"),
    (r"least[- ]privilege", "least-privilege-actually-enforced"),
    (r"patch cadence", "patch-cadence-vs-patch-theater"),
    (r"log retention|centrali[sz]ed logging", "logging-without-anyone-reading-the-logs"),
    (r"(?:third-party|vendor|supplier) risk", "third-party-and-vendor-risk-management"),
    (r"(?:network )?segmentation", "segmentation-as-an-assumption-not-a-diagram"),
    (r"incident response plans?", "incident-response-plans-nobody-has-run"),
    (r"backup integrity|immutable backups?|restore tests?", "backup-integrity-vs-backup-existence"),
    (r"default (?:credentials?|passwords?)", "default-credentials-and-configuration-drift"),
    (r"security awareness", "the-human-factor-security-awareness-that-isn-t-theater"),
    (r"asset inventory", "asset-inventory-you-can-t-protect-what-you-don-t-know-you-have"),
    (r"input validation", "application-security-basics-input-validation-still-matters"),
    (r"alert fatigue|detection engineering", "detection-engineering-over-alert-fatigue"),
    (r"zero trust", "identity-is-the-new-perimeter"),
    (r"secure[- ]by[- ]design", "secure-by-design-vs-secure-by-bolt-on"),
    (r"change management", "change-management-as-a-security-control"),
    (r"data classification", "data-classification-before-data-protection"),
    (r"encryption (?:at rest|in transit)", "encryption-in-transit-and-at-rest-where-programs-still-skip-it"),
    (r"privileged access(?: management)?", "privileged-access-management-beyond-the-vault"),
    (r"tabletop(?: exercises?)?", "tabletop-exercises-that-aren-t-checkbox-drills"),
    # queued topics: inactive until the piece exists
    (r"edge (?:devices?|appliances?)", "edge-devices-are-the-new-front-door"),
    (r"\bKEV\b|Known Exploited Vulnerabilities", "vulnerability-prioritization-beyond-cvss"),
    (r"(?:leaked|exposed|stolen|hard-coded) (?:secrets|API keys|tokens)", "secrets-in-source-code-and-ci-pipelines"),
    (r"service accounts?|non-human identit(?:y|ies)", "non-human-identities-nobody-owns"),
    (r"threat model(?:ing|s)?", "threat-modeling-before-the-first-line-of-code"),
    (r"DMARC|SPF and DKIM", "email-authentication-that-actually-rejects-spoofing"),
    (r"SBOMs?", "software-supply-chain-knowing-what-you-ship"),
    (r"insider (?:threat|risk)s?", "insider-risk-without-the-paranoia"),
    (r"offboarding", "offboarding-people-and-systems"),
]
_CONCEPT_RES = [(re.compile(r"(?<![\w/-])(?:" + p + r")(?![\w-])", re.I), s) for p, s in CONCEPT_LINKS]
_NO_LINK_SPANS = re.compile(r"\[[^\]]*\]\([^)]*\)|`[^`]*`|https?://\S+|<[^>]+>")
_STOP_HEADINGS = ("## Resources", "## Sources", "## Related")


def _rtfm_urls(root):
    """slug -> site URL for every published RTFM piece."""
    out = {}
    for p in (Path(root) / "_rtfm").glob("*.md"):
        m = _FNAME_RE.match(p.name)
        if m:
            y, mo, d, slug = m.groups()
            out[slug] = f"{_BASEURL}/rtfm/{y}/{mo}/{d}/{slug}/"
    return out


def add_concept_links(body, root, limit=3, exclude_slug=None):
    """Link the first mention of each mapped concept in a post body to its
    RTFM piece. `body` is Markdown after the front matter. Returns the body."""
    urls = _rtfm_urls(root)
    active = [(rx, slug) for rx, slug in _CONCEPT_RES if slug in urls and slug != exclude_slug]
    if not active:
        return body
    lines = body.split("\n")
    used, added, stop = set(), 0, False
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith(_STOP_HEADINGS) or s == "---":
            stop = True
        if stop or added >= limit:
            break
        if not s or s.startswith(("#", ">", "|", "<")):
            continue
        blocked = [m.span() for m in _NO_LINK_SPANS.finditer(line)]
        hits = []
        for rx, slug in active:
            if slug in used:
                continue
            for m in rx.finditer(line):
                a, b = m.span()
                if not any(a < y and b > x for x, y in blocked):
                    hits.append((a, b, slug))
                    break
        # choose earliest first (no overlaps, per-post limit), then rewrite the
        # line right to left so earlier positions stay valid
        chosen = []
        for a, b, slug in sorted(hits):
            if added >= limit or slug in used:
                continue
            if any(a < y and b > x for x, y in blocked + [(c[0], c[1]) for c in chosen]):
                continue
            chosen.append((a, b, slug))
            used.add(slug)
            added += 1
        for a, b, slug in sorted(chosen, reverse=True):
            line = line[:a] + f"[{line[a:b]}]({urls[slug]})" + line[b:]
        lines[i] = line
    return "\n".join(lines)
