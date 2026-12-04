"""F15: name the fixed version.

Feed summaries are short teasers and almost never carry version numbers, so a
draft Field Note tends to say "upgrade to the fixed release". This module
gathers the facts a defender needs (the official NVD record for each CVE in the
draft, plus the full text of the articles the draft cited) and runs one
revision pass that names the fixed versions and vendor mitigations those facts
state. It never lets a version through that the facts don't contain; if
anything looks off, the original draft is kept.
"""

import html
import re
import time
from html.parser import HTMLParser

import requests

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}")
# Version or build numbers: 2026.1.7, 1.9.3.1031, 7.5 (CVSS) and the like.
VERSION_RE = re.compile(r"\b\d+(?:\.\d+){1,3}\b")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/150.0 Safari/537.36")
NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
MAX_CVES = 5
MAX_ARTICLE_CHARS = 6000


def nvd_facts(cves, session=None, pause=6.5):
    """Official description (and CISA KEV required action, if any) per CVE.
    NVD allows 5 requests per 30 seconds without a key, hence the pause."""
    s = session or requests
    out = []
    for n, cve in enumerate(cves[:MAX_CVES]):
        if n:
            time.sleep(pause)
        try:
            r = s.get(NVD, params={"cveId": cve}, timeout=20)
            r.raise_for_status()
            for v in r.json().get("vulnerabilities", []):
                c = v["cve"]
                desc = next((d["value"] for d in c.get("descriptions", []) if d.get("lang") == "en"), "")
                line = f"{cve} (NVD): {desc}"
                if c.get("cisaRequiredAction"):
                    line += f" CISA KEV required action: {c['cisaRequiredAction']}"
                out.append(line)
        except Exception as e:  # a missing record must never stop the note
            print(f"[fix_facts] NVD lookup failed for {cve}: {e}")
    return out


class _Paragraphs(HTMLParser):
    """Collect the text of <p> and <li> elements, skipping scripts and styles.
    Many news sites leave <p> unclosed, so any new block element ends the
    current paragraph."""

    _BLOCKS = {"p", "li", "div", "section", "article", "ul", "ol", "table",
               "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "figure", "footer", "header", "nav"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self._buf, self._in, self._skip = [], [], False, 0

    def _flush(self):
        if self._in:
            text = " ".join("".join(self._buf).split())
            if len(text) > 40:
                self.parts.append(text)
        self._buf, self._in = [], False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript"):
            self._skip += 1
        elif tag in self._BLOCKS:
            self._flush()
            self._in = tag in ("p", "li")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            self._skip = max(0, self._skip - 1)
        elif tag in self._BLOCKS:
            self._flush()

    def handle_data(self, data):
        if self._in and not self._skip:
            self._buf.append(data)

    def close(self):
        super().close()
        self._flush()


def article_text(url, session=None):
    """Main paragraph text of a news article, or "" if it can't be fetched."""
    s = session or requests
    try:
        r = s.get(url, headers={"User-Agent": UA}, timeout=20)
        r.raise_for_status()
        if not r.encoding or r.encoding.lower() == "iso-8859-1":
            r.encoding = "utf-8"  # undeclared charset: news sites serve UTF-8
    except Exception as e:
        print(f"[fix_facts] could not fetch {url}: {e}")
        return ""
    p = _Paragraphs()
    try:
        p.feed(r.text)
        p.close()
    except Exception:
        return ""
    return html.unescape("\n".join(p.parts))[:MAX_ARTICLE_CHARS]


def gather_facts(content, cited_articles, session=None):
    """Facts block for the revision prompt: NVD records for the draft's CVEs,
    then the text of each cited article. cited_articles are (title, url, source)."""
    cves = list(dict.fromkeys(CVE_RE.findall(content)))
    blocks = nvd_facts(cves, session=session)
    for title, url, source in cited_articles:
        text = article_text(url, session=session)
        if text:
            blocks.append(f"ARTICLE: {title} ({source})\n{text}")
    return "\n\n---\n\n".join(blocks)


def revision_prompt(content, facts):
    return f"""Below is a draft "Field Note" for a cybersecurity blog, followed by source facts: official NVD records for the CVEs it names and the full text of the articles it drew on.

Revise the draft so every patch or upgrade action names the exact fixed version(s) or build(s) the source facts give, and passes along any vendor mitigation or workaround the facts give (for example a patch plugin, a config change, or restricting a path to trusted IPs). Where the facts give no fixed version for an item, say so plainly (for example "the advisory linked from the NVD record lists the fixed builds") instead of a vague "the fixed release". Never guess or infer a version that the facts do not state word for word.

Keep everything else: the same items, the same voice, the same two sections (## Today's Field Note and ## Today's Action), the italic sign-off line, under 300 words. Add no new CVE IDs, no URLs, no em dashes, and none of the constructions "not just X", "isn't just", "more than just" or "it's not X, it's Y". If the draft already names every fixed version the facts give, return it unchanged.

Return only the revised note, starting with "## Today's Field Note".

DRAFT:

{content}

SOURCE FACTS:

{facts}
"""


def check_revision(draft, revised, facts):
    """Problems that mean the revision must be thrown away (empty list = ok)."""
    problems = []
    for h in ("## Today's Field Note", "## Today's Action"):
        if h not in revised:
            problems.append(f"lost section {h}")
    if "—" in revised:
        problems.append("em dash")
    if "http://" in revised or "https://" in revised:
        problems.append("URL written")
    new_cves = set(CVE_RE.findall(revised)) - set(CVE_RE.findall(draft))
    if new_cves:
        problems.append(f"new CVE IDs {sorted(new_cves)}")
    known = set(VERSION_RE.findall(draft)) | set(VERSION_RE.findall(facts))
    unbacked = sorted(set(VERSION_RE.findall(revised)) - known)
    if unbacked:
        problems.append(f"versions not in the facts {unbacked}")
    if len(revised.split()) > 330:
        problems.append("over length")
    return problems


def name_fixed_versions(client, generate, content, cited_articles, quality_problems):
    """Return the revised note, or the original draft if anything goes wrong."""
    try:
        facts = gather_facts(content, cited_articles)
    except Exception as e:
        print(f"[fix_facts] fact gathering failed: {e}; keeping draft")
        return content
    if not facts:
        print("[fix_facts] no source facts available; keeping draft")
        return content
    try:
        raw, _ = generate(client, revision_prompt(content, facts), max_tokens=8000,
                          effort="medium", label="field_note_versions")
    except Exception as e:
        print(f"[fix_facts] revision call failed: {e}; keeping draft")
        return content
    revised = raw.strip()
    start = revised.find("## Today's Field Note")
    revised = revised[start:].strip() if start >= 0 else ""
    problems = check_revision(content, revised, facts) if revised else ["empty revision"]
    problems += quality_problems(revised) if revised else []
    if problems:
        print(f"[fix_facts] revision rejected {problems}; keeping draft")
        return content
    print("[fix_facts] revision accepted" + ("" if revised != content else " (unchanged)"))
    return revised


def _draft_from_post(text):
    """(draft, cited) from a published Field Note: the two sections plus the
    sign-off, and the (title, url, source) of each listed source."""
    body = text.split("---", 2)[2] if text.startswith("---") else text
    start = body.index("## Today's Field Note")
    end = min(i for i in (body.find("## Resources"), body.find("## Sources"), len(body)) if i > 0)
    draft = body[start:end].strip()
    signoff = re.search(r"^\*[^*\n].*\*\s*$", body, re.M)
    if signoff and signoff.group(0).strip() not in draft:
        draft += "\n\n" + signoff.group(0).strip()
    cited = [(t, u, s) for t, u, s in
             re.findall(r"^- \[(.+?)\]\((https?://[^)\s]+)\) \((.+?)\)\s*$", body, re.M)]
    return draft, cited[:5]


def main():
    """Dry run on a published note: python fix_facts.py _field_notes/<file>.md
    Prints the draft, the revision and whether it was accepted. Writes nothing."""
    import sys
    from pathlib import Path
    from claude_client import generate, make_client
    from note_quality import assess
    path = Path(sys.argv[1])
    if not path.is_absolute():
        path = Path(__file__).parent.parent / path
    draft, cited = _draft_from_post(path.read_text(encoding="utf-8"))
    print("=== DRAFT ===\n" + draft + "\n\n=== CITED ===")
    for c in cited:
        print(" -", c[2], c[1])
    quality = lambda t: assess(t, min_words=90, require=["## Today's Field Note", "## Today's Action"],
                               concrete_re=CVE_RE, need_specifics=1)
    revised = name_fixed_versions(make_client(), generate, draft, cited, quality)
    print("\n=== RESULT ===\n" + revised)


if __name__ == "__main__":
    main()
