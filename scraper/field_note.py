"""
Daily Field Note generator — pulls today's highest-signal articles from SQLite,
sends to Claude API, writes a short tactical Jekyll post to _field_notes/.

Run: python field_note.py
Requires: ANTHROPIC_API_KEY environment variable
"""

import os
import sqlite3
import subprocess
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from pathlib import Path
import re
import anthropic
from claude_client import generate
from note_quality import HOUSE_STYLE, headline_case
from resources import (build_resources_section, insert_before_signoff, build_related_section,
                       extract_sources, build_sources_section, add_concept_links)
from scraper import init_db
from note_quality import assess
from fix_facts import fact_check

# Concrete-specificity signals for a cyber Field Note: a CVE id or any number.
_CONCRETE = re.compile(r"CVE-\d{4}-\d{4,7}|\b\d[\d.,]*\b")


def _quality_problems(content: str) -> list:
    """Deterministic substance floor: the two sections, enough substance, at
    least one concrete ref, and no hedge-filler."""
    return assess(content, min_words=90,
                  require=["## Today's Field Note", "## Today's Action"],
                  concrete_re=_CONCRETE, need_specifics=1)


DB_PATH = Path(__file__).parent / "articles.db"
NOTES_DIR = Path(__file__).parent.parent / "_field_notes"
MT = ZoneInfo("America/Denver")


def get_todays_articles(conn, now=None):
    """Stories the scraper collected in the last 24 hours.

    Windowing on published_at missed every story published between the daily
    scrape (~12:00 UTC) and the note (~14:40 UTC), about a quarter of all
    stories: the next day's 24-hour window had already moved past them.
    Windowing on fetched_at gives each scraped story exactly one Field Note,
    since no scrape runs near note time. Items published over 72 hours ago
    (feeds re-surfacing old posts) are left out.
    """
    now = now or datetime.now(timezone.utc)
    since = (now - timedelta(hours=24)).isoformat()
    oldest_story = (now - timedelta(hours=72)).isoformat()
    rows = conn.execute("""
        SELECT title, url, source, category, summary, published_at
        FROM articles
        WHERE fetched_at >= ? AND fetched_at <= ? AND published_at >= ?
          AND used_in_fieldnote = 0
        ORDER BY published_at DESC
        LIMIT 60
    """, (since, now.isoformat(), oldest_story)).fetchall()
    return rows


def mark_used(conn, urls):
    for url in urls:
        conn.execute("UPDATE articles SET used_in_fieldnote = 1 WHERE url = ?", (url,))
    conn.commit()


def build_prompt(articles):
    lines = []
    for n, (title, url, source, category, summary, published_at) in enumerate(articles, 1):
        lines.append(f"[{n}] [{category.upper()}] {source}\nTitle: {title}\nURL: {url}\nSummary: {summary}\n")

    articles_text = "\n---\n".join(lines)

    return f"""You are the anonymous author of "It's Already When." — a cybersecurity digest. This is a "Field Note": a short, tactical daily entry, distinct from the weekly Issue. Same dry, world-weary, authoritative voice — but tighter and more operational, like a note scrawled between incidents rather than a full dossier.

Below are today's cybersecurity articles. Pick the 1-3 highest-signal items (active exploitation, a CVE with a public PoC, a confirmed breach with real impact — skip vendor PR and low-signal noise). Write a Field Note in Markdown with exactly this structure:

## Today's Field Note
One tight paragraph (3-5 sentences) in voice covering what happened and why it matters right now.

## Today's Action
A short list (3-5 items) of concrete, specific things a defender should do today in response. When an item is to patch or upgrade, name the fixed version or build if the article gives it; if it doesn't, point to the vendor's advisory for it. Never guess a version.

Rules:
- Name vendors, threat actors, and CVE IDs specifically
- No fear-mongering, no vendor PR language
- Keep the whole thing under 300 words
- Do not mention that you used AI to write this
- Do not use em dashes (—) anywhere in the text. Use periods, commas, or parentheses instead
- Avoid the stock constructions "not just X", "isn't just", "more than just" and "it's not X, it's Y"; say the thing directly
{HOUSE_STYLE}
- End with a single italicized one-line sign-off that fits the brand voice

Also provide, on the very first line before the content, a one-sentence summary (for the blog index) prefixed with "SUMMARY:" — this will be stripped from the post.

On the second line, before the content, provide the post's headline prefixed with "HEADLINE:" — this will be stripped from the post and used as its title. The headline must be 40 to 70 characters, lead with the single most concrete thing in today's note (a named vendor, product, threat actor or number), contain no date and no "Field Note" label, use no em dashes, and never overstate what the articles say. Prefer a plain statement of what happened over a question or a pun.

On the third line, before the content, list the numbers of the articles you actually drew on, prefixed with "SOURCES:" (for example SOURCES: 3, 7, 12). Use only the bracketed numbers shown in the article list. This line will be stripped from the post. Never write URLs yourself.

If nothing in today's articles is genuinely high-signal, write SUMMARY: SKIP and nothing else.

---

TODAY'S ARTICLES:

{articles_text}
"""


def parse_response(raw):
    """Split the model output into (summary, headline, body). The SUMMARY: and
    HEADLINE: lines are metadata and never reach the post body."""
    summary, headline, body = "", "", []
    for line in raw.splitlines():
        if line.startswith("SUMMARY:"):
            summary = line[len("SUMMARY:"):].strip()
        elif line.startswith("HEADLINE:") and not headline:
            headline = line[len("HEADLINE:"):].strip()
        else:
            body.append(line)
    return summary, headline, "\n".join(body).strip()


def make_title(headline, today_fmt):
    """Use the model's headline as the title, falling back to the dated title
    when it is missing or unusable. The permalink comes from the filename, so
    the title can change without breaking any links."""
    h = (headline or "").strip().strip('"').strip("'").strip("*").strip()
    h = h.rstrip(".").replace(" \u2014 ", ": ").replace("\u2014", ", ")
    h = h.replace('"', "'").replace("\\", "")
    if not (15 <= len(h) <= 100) or h.upper() == "SKIP":
        return f"Field Note \u2014 {today_fmt}"
    return h


def write_note(title, summary, content):
    today = datetime.now(MT).strftime("%Y-%m-%d")
    slug = "field-note"
    filename = NOTES_DIR / f"{today}-{slug}.md"

    safe_summary = summary.replace('"', "'")
    frontmatter = f"""---
layout: field_note
title: "{title}"
date: {today}
summary: "{safe_summary}"
description: "{safe_summary}"
---

"""
    cta = (
        "\n\n---\n\n*Daily field notes, weekly Issues. Follow "
        "[@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*"
    )
    NOTES_DIR.mkdir(exist_ok=True)
    content = add_concept_links(content, NOTES_DIR.parent)
    related = build_related_section(NOTES_DIR.parent, filename.name, current_text=f"{title} {content}",
                                    topic_text=f"{title} {summary}")
    filename.write_text(
        frontmatter + content + ("\n\n" + related if related else "") + cta,
        encoding="utf-8",
    )
    print(f"Field Note written: {filename}")
    return filename


def git_push(filepath):
    repo_root = Path(__file__).parent.parent
    subprocess.run(["git", "add", str(filepath)], cwd=repo_root, check=True)
    subprocess.run(
        ["git", "commit", "-m", f"Add {filepath.name}"],
        cwd=repo_root, check=True
    )
    subprocess.run(["git", "push"], cwd=repo_root, check=True)
    print("Pushed to GitHub — GitHub Actions will deploy in ~60 seconds.")


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit("ERROR: Set the ANTHROPIC_API_KEY environment variable.")

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    articles = get_todays_articles(conn)

    if not articles:
        print("No new articles today. Skipping Field Note.")
        conn.close()
        return

    print(f"Generating Field Note from {len(articles)} articles...")

    client = anthropic.Anthropic(api_key=api_key)
    # Thinking counts toward max_tokens on Opus 5.5; the note itself stays
    # under 300 words because the prompt says so.
    raw, _ = generate(client, build_prompt(articles), max_tokens=8000,
                      effort="medium", label="field_note")
    summary, headline, content = parse_response(raw)
    # Pull SOURCES: out before the quality gate so its numbers can't count as
    # concrete specifics.
    src_idx, content = extract_sources(content)

    urls = [a[1] for a in articles]
    mark_used(conn, urls)
    conn.close()

    if summary == "SKIP" or not content:
        print("Nothing high-signal today. Skipping Field Note.")
        return

    # Editorial substance floor: regenerate a thin/generic note once, stricter,
    # and skip it rather than publish filler.
    problems = _quality_problems(content)
    if problems:
        print(f"Field Note below the floor {problems}; regenerating once, stricter.")
        strict = build_prompt(articles) + (
            "\n\nYour previous draft fell short: " + "; ".join(problems) +
            ". Rewrite it far more specific and tactical: name exact vendors, CVE "
            "IDs, versions, and concrete defender actions. Keep both sections and "
            "stay under 300 words.")
        raw2, _ = generate(client, strict, max_tokens=8000,
                           effort="medium", label="field_note_retry")
        s2, h2, c2 = parse_response(raw2)
        i2, c2 = extract_sources(c2)
        if c2 and s2 != "SKIP" and not _quality_problems(c2):
            content, summary, headline = c2, (s2 or summary), (h2 or headline)
            src_idx = i2 or src_idx
            print("  retry cleared the floor.")
        else:
            print("  retry still below the floor; skipping today's Field Note.")
            return

    # F15/F16: check the headline, summary and body against the official records
    # and the full cited articles, not just the teasers the draft came from.
    cited = [articles[i - 1] for i in dict.fromkeys(src_idx) if 1 <= i <= len(articles)][:8]
    headline, summary, content = fact_check(client, generate, "note", headline, summary,
                                            content, cited, _quality_problems)

    content = insert_before_signoff(content, build_resources_section(content, heading="## Resources"))
    sources = build_sources_section(articles, src_idx)
    if not sources:
        print("WARNING: no valid SOURCES indices; publishing without a Sources list.")
    content = insert_before_signoff(content, sources)

    today_fmt = datetime.now(MT).strftime("%B %d, %Y")
    title = make_title(headline_case(headline), today_fmt)
    print(f"Title: {title}")

    filepath = write_note(title, summary, content)

    if not os.environ.get("GITHUB_ACTIONS"):
        git_push(filepath)


if __name__ == "__main__":
    main()
