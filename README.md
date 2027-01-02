# It's Already When.

*Cybersecurity news for people who know how this ends.*

A fully automated, self-publishing cybersecurity publication. It scrapes, writes, publishes, and posts to X — no manual steps required.

**Live site:** https://itsalreadywhen.com  
**X:** [@itsalreadywhen](https://x.com/itsalreadywhen)

---

## Three sections, three cadences

| Section | Cadence | What it is |
|---|---|---|
| **Issues** | Weekly, Sunday 8am MT | Long-form digest: breaches, vulnerabilities, threat actors, the week's verdict |
| **Field Notes** | Daily, 6:30am MT | Short tactical entries on the highest-signal item(s) from the last 24 hours |
| **RTFM** | Weekly, Wednesday 8am MT | Evergreen best-practice articles grounded in NIST, CIS, OWASP, MITRE — not news-driven |

Each section has its own index page, RSS feed, and X hashtag pairing.

---

## How it works

```
6:00 AM MT daily          6:30 AM MT daily         Sunday 8 AM MT           Wednesday 8 AM MT
─────────────────         ─────────────────         ──────────────           ─────────────────
12 RSS feeds              Last 24h articles          Week's articles          Next unused topic
      │                         │                         │                         │
      ▼                         ▼                         ▼                         ▼
  scraper.py              field_note.py              digest.py                  rtfm.py
      │                         │                         │                         │
      ▼                         ▼                         ▼                         ▼
 articles.db              _field_notes/ post          _posts/ post             _rtfm/ post
                                │                         │                         │
                                └─────────────────────────┴─────────────────────────┘
                                                          │
                                                          ▼
                                              deploy.yml → GitHub Pages
                                                          │
                                                          ▼
                                          X card thumbnail generated (Pillow)
                                                          │
                                                          ▼
                                                  Tweet posted to X
```

Everything runs on GitHub Actions. No local machine, server, or cron required.

---

## Workflows

| Workflow | Schedule (UTC) | What it does |
|---|---|---|
| `daily-scrape.yml` | 11:00 daily | Pulls 12 RSS feeds, deduplicates by URL hash, saves `articles.db` to the Actions cache |
| `daily-field-note.yml` | 14:00 daily, 15:00 catch-up | Generates a Field Note if anything clears the quality floor; pushes it; tweets with card. One note per day (the second run no-ops) |
| `weekly-digest.yml` | Sunday 14:00 | Restores the article DB, catches up the feeds, generates the Issue; pushes; tweets with card; emails a LinkedIn draft |
| `weekly-rtfm.yml` | Wednesday 14:00 | Picks the next RTFM topic; generates the article; pushes; tweets with card. Fails loudly if the topic list is empty |
| `clock.yml` | Every half hour or so | Backup timer. Starts any job above, or the Wire, that GitHub's schedule skipped. Set `CLOCK_ENABLED` to `false` to stop it |
| `deploy.yml` | Every push to `main` | Checks every post's front matter (fails on broken YAML), then builds and deploys the Jekyll site |
| `tests.yml` | Every change to the code | Runs every offline test (`python scraper/tests/run_all.py`). Posts nothing |
| `backup-articles-db.yml` | Sunday 18:00 | Copies the cached `articles.db` to the `db-backup` release (latest + 8 dated snapshots) after checking it is intact and current |
| `check-framework-links.yml` | 1st of month, 15:00 | Checks every RTFM `framework_url`; opens an issue if a NIST page is withdrawn or a link is broken |
| `export-articles-db.yml` | Manual | Hands you the live `articles.db` as a 1-day artifact for maintenance work |
| `tweet-latest-rtfm.yml` | Manual | Tweets the most recent RTFM article with card (use if the tweet step missed a publish) |
| `catchup_tweet.yml` | Manual | Tweets the most recent Field Note (same purpose, for Field Notes) |
| `fix-tweet.yml` | Manual | Reposts a corrected tweet for a given Issue number |

If the Actions cache holding `articles.db` is ever lost, the scrape, Field Note and digest workflows fall back to the `db-backup` release and log a warning (`scraper/ensure_db.py`). The `articles.db` committed in the repo stops at 2026-06-29 and is not the live database.

All scheduled workflows support `workflow_dispatch` for manual runs. Publish workflows skip the tweet silently if nothing new was generated.

---

## Scraper components

| File | Purpose |
|---|---|
| `scraper/feeds.py` | 12 RSS sources: CISA Advisories, US-CERT, NVD CVEs, Krebs, Hacker News, Bleeping Computer, Dark Reading, SecurityWeek, Schneier, Recorded Future, Malwarebytes, Project Zero |
| `scraper/scraper.py` | Pulls feeds, deduplicates, stores to `articles.db` |
| `scraper/digest.py` | Generates weekly Issue from this week's unused articles via Claude API |
| `scraper/field_note.py` | Generates daily Field Note from last 24h of unused articles; skips if nothing high-signal |
| `scraper/note_quality.py` | Deterministic editorial substance floor for Field Notes: asserts word count / structure / concrete specifics. A thin note is regenerated once (stricter), then skipped — better a skipped day than a generic post |
| `scraper/rtfm.py` | Picks next unused topic from `rtfm_topics.yml`; generates evergreen RTFM article |
| `scraper/resources.py` | Builds deterministic NVD + SigmaHQ links for CVE IDs, the **Sources** list (the model cites article numbers; URLs come from `articles.db`), and the **Related** links (shared CVEs and rare names, not raw word counts). No URL is ever LLM-generated |
| `scraper/ensure_db.py` | Checks `articles.db` is intact and current; workflows use it to decide whether to fall back to the backup |
| `scraper/check_front_matter.py` | Deploy guard: fails the build if any post's front matter is broken |
| `scraper/check_framework_links.py` | Monthly check for withdrawn NIST publications or broken RTFM framework links |
| `scraper/rtfm_topics.yml` | RTFM topic backlog. Each entry cites a stable, hand-verified framework URL. Entries are marked `used: true` after publishing |
| `scraper/x_thumbnail.py` | Generates 1200×675 X card image (Pillow) from post front matter: dark theme, red accent, blog name + issue + summary |
| `scraper/post_to_x.py` | Tweets weekly Issue announcement with thumbnail card attached |
| `scraper/post_field_note_to_x.py` | Tweets Field Note announcement with thumbnail card attached |
| `scraper/post_rtfm_to_x.py` | Tweets RTFM announcement with thumbnail card attached |

---

## X strategy

Each section uses a distinct two-tag pairing. X suppresses reach above ~3 tags per post, and different sub-communities follow each topic:

| Section | Tags | Audience |
|---|---|---|
| Issues | `#CyberSecurity #ThreatIntel` | Threat intel and IR teams |
| Field Notes | `#CyberSecurity #BlueTeam` | Defenders who act on tactical content |
| RTFM | `#CyberSecurity #CISO` | Leadership and compliance audience |

**Every** tweet — Issue, Field Note, and RTFM — includes a generated 1200×675 card image: dark background, red accent, issue number and summary pulled from post front matter. Field Notes and RTFM entries have no issue number, so their cards read `ISSUE #?` (the same as the sister blogs' Field Note and RTFM cards).

Card generation and media upload are each wrapped in try/except: if either fails, the tweet still posts, just without the image.

---

## Content rules

- **Headline-first titles** — the generator asks the model for a `HEADLINE:` line and promotes it to the post title; the `Issue #NNN · Week of …` label drops to a kicker line above the body. The title slot does click-work instead of filing the post. Falls back to the summary, then the old label, if no headline comes back
- **Every post closes with a follow CTA** — weekly Issues and daily Field Notes both end with a follow/subscribe line ([@itsalreadywhen](https://x.com/itsalreadywhen) or RSS), so a post is never a dead end
- **No em dashes** — a deliberate choice to avoid an obvious AI-writing tell
- **No AI disclosure** in post copy
- **RTFM is not news-driven** — it cites only stable framework documents (NIST, CIS, OWASP, MITRE ATT&CK), never the scraped article DB
- **CVE links are deterministic** — `resources.py` builds NVD + SigmaHQ URLs from the CVE ID directly; never hallucinated
- **Articles are tracked separately** — `used_in_fieldnote` and `used_in_digest` columns prevent daily and weekly generators from competing for the same articles
- **Every post cites its sources** — Issues and Field Notes end with a Sources list built from the article DB
- **Issues open with a five-bullet TL;DR**, and every Patch. Now. item carries its CVE ID when it has one
- **Headlines rotate their lead** — the digest sees the last four Issue titles and must not open the same way; a repetitive or missing headline triggers one cheap retry
- **No stock phrasing** — prompts ban "not just X", "isn't just" and "it's not X, it's Y"; RTFM picks its own closing heading and never cites section or page numbers of a standard
- **Every page carries a disclaimer and an X follow link** via `_includes/post-footer.html`
- **Fixes are retrofitted** — when a generator rule changes, existing posts are brought into line too (see `PLAN.md`)

---

## Required secrets

Settings → Secrets and variables → Actions:

| Secret | Purpose |
|---|---|
| `GH_PAT` | Personal access token with repo write access (used for committing posts) |
| `ANTHROPIC_API_KEY` | Claude API for content generation |
| `X_API_KEY` / `X_API_SECRET` | X app consumer keys (OAuth 1.0a) |
| `X_ACCESS_TOKEN` / `X_ACCESS_TOKEN_SECRET` | X user access tokens |
| `GMAIL_USER` | Gmail address the weekly LinkedIn draft is sent from and to |
| `GMAIL_APP_PASSWORD` | Gmail SMTP app password, used only to email the weekly LinkedIn draft |

---

## Site structure

```
_posts/           Weekly Issues
_field_notes/     Daily Field Notes
_rtfm/            Evergreen RTFM articles
_layouts/         Jekyll templates
_includes/        Shared partials (post footer: disclaimer + follow link)
assets/           CSS, fonts, images
subscribe.md      All feeds in one place (/subscribe/)
*-feed.xml        Field Notes, RTFM and combined feeds (Issues use jekyll-feed's feed.xml)
PLAN.md           Fix and improvement tracker (excluded from the site)
scraper/          All automation scripts
.github/workflows/ GitHub Actions workflows
```

Issue numbers are derived by scanning `_posts/*.md` front matter for the highest `issue:` value. (An older `scraper/issue_number.txt` counter mislabeled Issues #002 to #004 because CI never committed it back; do not reintroduce it.)

---

## Adding an RTFM topic

Open `scraper/rtfm_topics.yml` and add an entry:

```yaml
- topic: "Your Topic Title"
  framework: NIST SP 800-53 Rev. 5 — AC Family (Access Control)
  framework_url: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
  angle: The one-sentence argument the piece should make
  used: false
```

Quote the `topic` if it contains a colon. Use the current revision of a standard (the monthly link check flags withdrawn NIST pages). The next Wednesday run picks the first unused entry in the list; if none are left, the run fails so you notice.
## License

- **Code** (generators, workflows, templates, config): [MIT](LICENSE)
- **Written content** (posts, articles, field notes): [CC BY-NC 4.0](LICENSE-CONTENT.md) — attribution required, non-commercial reuse only.
