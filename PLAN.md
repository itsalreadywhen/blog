# It's Already When: Fix & Improvement Plan

Started 2026-11-30 (this file is in the repo but excluded from the site) from a full review of the site, the repo, and the Audit_User_Agent daily critique (issue #1).
Tick items off here as they ship. One item at a time: this pipeline auto-commits and auto-tweets, so each change is validated with `workflow_dispatch` and a read of the real post/tweet before the next one starts (see CLAUDE.md).

**Legend:** effort S (< 1 hr) · M (half day) · L (multi-day) · impact ★ to ★★★ · 👤 = needs you (an account, a decision, or manual time)

**▶ Phase 1 code work is done (F1 to F7 and H7 shipped 2026-11-30).** Next up, after Sunday 2026-12-06's run: F11, P1, P2 (all digest-prompt changes, held so Sunday's many new changes can be judged one at a time). G3, G5 (code part) and P4 shipped 2026-11-30; all Phase 4 items shipped; Phase 2 items marked 👤 need accounts from you. Live checks still open on F1, F2, F4, F5. Reasoning at the bottom.

> **Retrofit rule.** Every fix is applied to the existing archive too, not just to new posts. Each item below has a **Retrofit** line saying how old posts get fixed, and an item is only ticked when both the generator change *and* the retrofit are done. Retrofits keep URLs unchanged (permalinks come from filenames) and preserve each file's line endings so diffs stay one line per fix.

---

## Done (2026-11-30, commit efba7fa)

- [x] "Views are my own" disclaimer + follow @itsalreadywhen on X, on every post (shared `_includes/post-footer.html` in all three layouts)
- [x] X link in header nav and site footer; `rel="me"` + `social.links` for SEO metadata
- [x] `/subscribe/` page and combined `all-feed.xml` (Issues + Field Notes + RTFM)
- [x] Duplicate `<title>` tag removed; site-wide share image pointed at `og-card.png` (note: `og-image.png` was not actually dead, `deploy.yml` generates it at build time; either works)
- [x] About page rewritten (all three formats, working feed links, contact via X)
- [x] Stopped the site serving `CLAUDE.md` (it described the AI pipeline publicly at /itsalreadywhen/CLAUDE.md), `PLAN.md` and the stray `assets/convert.html` (excluded in `_config.yml`)
- [x] RTFM unblocked: 16 new topics (runway to ~mid-March 2027); empty topic list now fails the run instead of exiting 0

---

## Phase 1: Fix what readers see (content quality)

### F1. Real headlines for Field Notes ★★★ · S
- [x] Generator (commit c26b25a) · [x] Retrofit: all 147 notes retitled · [x] First live run checked (2026-12-01: "WP Rocket CVE-2026-125812 Exploited Days After Patch", a real headline)
- **Problem:** all 147 Field Notes are titled `Field Note — <date>`. That is the title in search results, RSS readers, link previews and the archive. Nobody clicks a date.
- **Design:** `field_note.py:205` hard-codes the title. Add a `HEADLINE:` line to the prompt output (same contract `digest.py` already uses: 40 to 70 chars, lead with the single most concrete thing, no date). Parse it; fall back to the date title only if missing. The page header already shows the date and "Field Note", so nothing is lost. URLs are built from the filename (`/field-notes/:year/:month/:day/field-note/`), so **no links break**.
- **Acceptance:** a `workflow_dispatch` run produces a note whose title names the actual story; the tweet and feed entry show it.
- **Retrofit:** done. All 147 old titles rewritten from each note's own summary (no new claims). Also fixed a "SimpleHexlp" typo in the Jun 30 note.

### F2. Break the "AI agents did X" headline rut ★★★ · S
- [x] Generator (commit e6ff8ea + guard) · [x] Retrofit: 14 Issue headlines/summaries rewritten · [x] First live run checked (2026-12-06: "Chrome Gives P-256 Certificate Authorities Until March 2027", no AI-agents lead)
- **Problem:** ~15 consecutive Issue headlines lead with "AI agents…". The audit agent flags it daily. In the archive the series reads as one headline with nouns swapped.
- **Design:** in `digest.py`, read the last 4 Issue titles from `_posts/` and pass them into the prompt: "Do not open with the same subject or sentence shape as these." Add a rotation hint for the lead angle (supply chain / nation-state / the dumbest breach / a defender win / AI), and only lead with AI when it is the biggest story by impact.
- **Acceptance:** next 3 Issues use 3 different lead subjects; audit agent stops flagging repetition.
- **Retrofit:** done. AI-led headlines on #006, #007, #008, #010, #011, #012, #014, #016, #020, #022 and #023 now lead with that issue's biggest non-AI story; #013 and #017 keep their AI headlines (no longer back to back). Eleven "The week AI…" summaries rewritten. Only title/summary/description lines changed.

### F3. Retitle placeholder Issues ★ · S
- [x] Done (2026-11-30, shipped with F2)
- **Problem:** #003, #004 and #018 still carry `Issue #0xx — Week of…` titles.
- **Design:** hand-edit the three `title:` lines from each post's own verdict paragraph. Also make `digest.py` retry once if the model omits `HEADLINE:` instead of falling back to the placeholder.
- **Acceptance:** no `Issue #` placeholders on the home page.
- **Retrofit:** done. #003 and #004 retitled. **#018 was not just mistitled: its whole body was an echoed instruction line** ("HEADLINE and SUMMARY first, then the digest."). Rebuilt it as the week in Field Notes (Oct 18 to 24) with a verdict and Patch Now list drawn only from those notes. `digest.py` now refuses to publish a digest missing its Verdict / Patch Now sections or under 400 words, and retries once for a missing headline.

### F4. Cite sources in Issues and Field Notes ★★★ · M
- [x] Generator (commit d8d411d) · [x] Retrofit: 163 of 169 posts, 641 links · [x] First live Field Note checked (2026-12-01: five cited sources) · [x] First live Issue checked (2026-12-06: FAILED, Issue #024 had no Sources; the prompt said "these two lines" but listed three and the model dropped SOURCES. Fixed 2026-12-08, commit 6b59e64: says three, plus a cheap follow-up call for the numbers when SOURCES is missing. Retrofit: eight sources added to #024, one per story) · [ ] Next Issue has Sources (2026-12-13)
- **Problem:** claims like the FBI's crime database being "reportedly hacked" or "CrowdStrike buying Zscaler for $44B" have no link. Hurts trust, and is a legal exposure for an anonymous publisher.
- **Design:** keep the "never let the LLM emit a URL" rule. The prompt already numbers the source articles; ask the model to end with `SOURCES: 3, 7, 12` (indices only). Code maps indices to the DB `url`/`source`/`title` and appends a `## Sources` list via `resources.insert_before_signoff`. Drop any index out of range.
- **Acceptance:** every new Issue and Field Note ends with 3+ real source links; none appear in the model output itself.
- **Retrofit:** old posts never recorded which articles they used. Best effort: for each old post, match its CVE IDs and named vendors/actors against `articles.db` rows from the 7 days before the post date, and add a Sources list only where a match is unambiguous. Posts with no confident match get none rather than a guessed link.
- **Retrofit result:** done. Matched against the live DB (exported via the new manual `export-articles-db.yml` workflow): a CVE ID shared with the post, or 2+ distinctive names shared with the article title, within 1 day (Field Notes) or 8 days (Issues) before the post. One article per story cluster, max 4 per note / 8 per Issue. 6 notes had no confident match and got none (Jul 6, 12, 24, 27, Sep 21, Nov 8). #000 and the rebuilt #018 skipped. Only lines were added. **Incident:** the first back-fill put the Sources block inside the front matter of 19 Issues (the Issue kicker line right after `---` looked like the footer), which broke their YAML and moved every Issue URL for ~15 min (19:27 to ~19:42 UTC, 2026-11-30). Fixed in 290bafe; all 24 Issue URLs verified 200. H7 below stops this class of mistake shipping silently. Spotted on review: the Aug 2 note says Coldcard lost $70M while a source says ~$88M. Checked 2026-11-30: not an error. $70.2M was the single 41-minute sweep (reported Aug 1); $88.6M was a later estimate of total losses (published after the note). Added a dated update line to the note and Issue #007 instead of changing the figure.

### F5. Kill the repeated AI-sounding phrasing ★★ · S
- [x] Generators · [x] Retrofit (61 posts) · [x] Next 4 Field Notes clean (2026-12-01 to 04) · [x] 2 RTFM checked for zero hits (2026-12-02, 2026-12-09)
- **Problem:** "not just" appears in 39 Field Notes and 12 RTFM pieces; all 20 RTFM pieces have a "The Bottom Line" heading; one RTFM quotes a NIST "Section 3.1" that may be invented.
- **Design:** add "not just / isn't just" to the hedge/filler check in `note_quality.py` and the equivalent RTFM check; in `rtfm.py`, vary the closing heading (or drop it), and instruct: "never cite section or page numbers of a standard."
- **Acceptance:** next 4 Field Notes and 2 RTFM pieces have zero hits.
- **Retrofit:** rephrase every "not just" sentence across the archive (39 Field Notes, 12 RTFM, 2 Issues), give each of the 20 RTFM pieces its own closing heading, and check every standard section/page citation in RTFM against the real document (fix or remove).
- **Shipped:** all three prompts ban "not just / isn't just / more than just / it's not X, it's Y"; the Field Note filler check counts them (2+ triggers the existing one retry, a single one never skips a day). RTFM writes its own topic-specific closing heading and may not cite section/page numbers or quote wording it isn't sure of. Retrofit: 58 of 59 "not just" sentences rewritten across 41 Field Notes, 2 Issues and 12 RTFM pieces (the 59th is a cited article's headline and must stay verbatim); all 20 "The Bottom Line" headings replaced with topic-specific ones; the Nov 4 piece's "Section 3.1" claim removed. The Aug 5 piece's "Section 2.4" is correct for SP 800-61 **Rev. 2**, which it links, but see F9.

### F6. Tighter "Related" links ★ · S
- [x] Ranker (commit be13080) · [x] Retrofit: Related rebuilt on all 190 posts (25 early posts had none)
- **Problem:** related-post picks are loosely matched (audit agent, 2026-11-29/30).
- **Design:** in `resources._relevance`, weight shared vendor/CVE/actor names (capitalised tokens, CVE IDs) above common words; require a minimum score before recency back-fill.
- **Acceptance:** spot-check 5 recent posts; every related link shares a named entity.
- **Retrofit:** regenerate the Related block on every post in all three collections with the new ranker.
- **Shipped:** root cause was that candidates were scored on their whole file (including their own Related/Sources lists, so popular posts kept winning) by raw word counts (so long Issues won). Now: each post's own prose only; shared CVE IDs x5, shared names weighted by rarity across the archive, shared title terms; damped for long candidates; must score 12+; max 2 links per section. Result across the archive: 138 posts get 3 genuinely related links, 31 get 2, 18 get 1, 3 get none. Shortfalls fall back to the newest post per section *as of that post's date*, so old posts point at their contemporaries. Only Related blocks changed.

### F13. Related links follow topics ★ · S
- [x] Ranker and generators (2026-12-03) · [x] Retrofit: Related rebuilt on all posts that changed (179 of 194) · [x] First live Field Note checked (2026-12-04: links to the earlier TeamCity breach note and the Dec 3 exploit note; headline in title case)
- **Problem:** the 2026-12-02 WhatsApp note linked to a crypto wallet Issue and a healthcare breach. Ordinary capitalised words ("Central", "Secure", "On-Premises") counted as shared names.
- **Shipped:** words the archive also writes in lowercase are no longer names; a match needs a shared CVE, or a shared topic plus a shared name from the candidate's own title or summary; back-fill uses shared topics (rarity-weighted) that are close in date, not simply the newest. Topics come from `_data/topics.yml`; if it can't be read, Related falls back to names and dates. Links sharing a topic with their post: 378 -> 514 of 582.

### F14. Headlines always in title case ★ · S
- [x] Guard in `note_quality.headline_case`, used by the Field Note and Issue generators (2026-12-03) · [x] Retrofit: the only two sentence-case headlines (Issue #005, Field Note 2026-12-03)

### F15. Name the fixed version ★★ · S
- [x] Generator (2026-12-04) · [x] Dry run on the 2026-12-04 note accepted, applied to that note · [x] First live Field Notes checked (2026-12-05, 07, 08: revision accepted each time; exact builds for Veeam and PingIDM, and plain "no fixed build exists yet" for the Exchange zero-day and HashiCorp)
- **Built:** feed summaries almost never carry versions (1 of 191 SecurityWeek, 2 of 240 BleepingComputer), so a prompt rule alone can't fix this. After the draft, `scraper/fix_facts.py` fetches the NVD record for each CVE in it and the full text of the cited articles, and one revision pass names the fixed versions and vendor mitigations those facts state. Any version not found in the facts, a new CVE ID, a URL, an em dash or a lost section rejects the revision and keeps the draft; fetch or API failures also keep the draft. Manual workflow `Fixed-version dry run` tries it on any published note without publishing.
- **Retrofit:** only today's note. Older notes stay as written: their fixed versions may since have been superseded, and an old post naming a now-outdated build would mislead more than a vague one.
- **Problem:** the 2026-12-03 note says to upgrade Django to "the patched release named in the project's advisory": no version, no CVE.
- **Design:** Field Note prompt: give the fixed version whenever the source text has it; if it doesn't, say so plainly. Never guess a version. After F13's first live run is checked (one change at a time).
- **Evidence (2026-12-04):** the TeamCity note said "Upgrade to the fixed release" while its SecurityWeek source named 2026.1.7, 2026.2.3 and 2026.3, a no-restart patch plugin for 2021.2 and later, and a mitigation (limit /app/agents to trusted IPs). Also pass along vendor mitigations when the source gives them.

### F8. Real meta descriptions for Field Notes and RTFM ★★ · S
- [x] Done (2026-11-30): generators + layout (commit below) and retrofit on 167 posts
- **Problem:** Field Notes and RTFM have `summary:` but no `description:`, so search and link previews fall back to the first paragraph ("Today's Field Note Three things are on fire..."). Eight July notes use CRLF line endings, so Jekyll's excerpt is the **entire post** and their meta description is the whole note.
- **Design:** generators write `description:` = summary (as `digest.py` already does). Convert the 8 CRLF notes to LF.
- **Retrofit:** add `description:` to all 147 Field Notes and 20 RTFM pieces from their existing summaries.
- **Acceptance:** `<meta name="description">` on any note equals its summary.
- **Shipped:** worse than first noted: every page had **two** description tags, a hand-written one in `default.html` built from the excerpt (on Issues that was the "Issue #023 · Week of..." kicker; on CRLF notes, the whole post) plus jekyll-seo-tag's. Removed the hand-written tag; `field_note.py` and `rtfm.py` now write `description:`; all 147 Field Notes and 20 RTFM pieces got `description:` copied from their summary; the 8 CRLF notes are now LF.

### F9. RTFM grounded in a withdrawn standard ★ · S
- [x] Done (2026-11-30)
- **Problem:** "Incident Response Plans Nobody Has Run" (2026-08-05) is grounded in NIST SP 800-61 Rev. 2, which NIST withdrew in 2025 in favour of Rev. 3 (restructured around CSF 2.0). An evergreen piece shouldn't point at a superseded document.
- **Design:** confirm Rev. 3's status and structure, then update the piece's framework link and the paragraphs that describe the four-phase life cycle and Section 2.4. Add a yearly check of every `framework_url` in `rtfm_topics.yml`.
- **Retrofit:** this item is the retrofit.
- **Shipped:** verified from NIST's own pages and the Rev. 3 PDF: Rev. 2 was withdrawn 2025-04-03 and superseded by SP 800-61 Rev. 3, *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile*. Rev. 3 explicitly retires the four-phase life cycle (and says why), maps it onto the six CSF 2.0 Functions, and files exercises and lessons learned under Improvement (ID.IM-02 tests and exercises, ID.IM-04 plans maintained and improved). Rewrote the piece's "The Standard" section on that basis, dropped the Rev. 2 "Section 2.4" reference, updated one sentence in "Doing It Right", and moved the framework label/link (post and `rtfm_topics.yml`) to Rev. 3. The rest of the piece stands.

### F10. MFA RTFM grounded in a withdrawn standard ★ · S
- [x] Done (2026-11-30)
- **Problem:** "MFA Fatigue and Push-Bombing" (2026-06-30) is grounded in SP 800-63B ("Authentication and Lifecycle Management", the 800-63-3 series), which NIST withdrew on 2025-08-01, superseded by **SP 800-63B-4, *Authentication and Authenticator Management*** (final 2025-07-31).
- **Design:** read SP 800-63B-4's sections on authenticator types, phishing resistance and out-of-band/push authenticators; rewrite only the passages that describe 800-63B; move the framework label/link (post and `rtfm_topics.yml`).
- **Retrofit:** this item is the retrofit.
- **Shipped:** checked against the 800-63B-4 PDF. The update strengthens the piece: 63B-4 now calls approval-only out-of-band "no longer considered acceptable", names "authentication fatigue" attacks, requires a secret to be transferred between devices (number matching; a pick-from-a-list screen doesn't count), says push verifiers should cap notifications, keeps synced passkeys out of AAL3 (exportable keys), and forbids prompting for KBA. Rewrote "The Standard" from that text and fixed seven passages elsewhere. Removed all five old section-number citations, and a quoted definition of authentication intent that does not match 63B-4's actual wording (likely invented). Framework label/link moved in the post and `rtfm_topics.yml`.

### F11. Digest article cap ★ · S
- [ ] Done
- **Problem:** now that the digest sees the whole week (H6), the week of Nov 22 to 29 had 173 articles, but `get_weeks_articles()` takes `LIMIT 150` newest first, so the oldest day or so of a busy week is still dropped.
- **Design:** raise the limit (e.g. 250) after checking the prompt size against the model's input budget, or pre-filter low-signal categories instead of cutting by age. Validate on Sunday 2026-12-06's real run first (one change at a time).
- **Retrofit:** none (past Issues stay as published).

### F12. In-body links to RTFM for recurring concepts ★★ · M
- [x] Done (2026-11-30): `add_concept_links()` in `resources.py`, used by the Field Note and digest generators; retrofit added 38 links across 31 posts (only links added). Queued concepts (KEV, edge devices, leaked secrets, service accounts, threat modeling, DMARC, SBOM, insider risk, offboarding) switch on automatically the Wednesday their RTFM piece publishes; re-run the retrofit occasionally to link older posts to new pieces.
- **Why:** the audit agent's most repeated suggestion after headlines (10+ times): link concepts in the body (KEV, least privilege, phishing-resistant MFA, segmentation, backups, incident response plans) to the RTFM piece that explains them, instead of relying only on the Related footer.
- **Design:** a deterministic map of phrases to RTFM URLs in `resources.py`; link the first occurrence per post, never inside headings, existing links, code or the Resources/Sources/Related blocks; at most 3 per post. No model involvement, so no invented links.
- **Retrofit:** apply to every Issue and Field Note; diff must show only added Markdown links.
- **Timing:** shipped before Sunday after all: it is deterministic and touches no prompt, so it does not muddy the read of Sunday's prompt changes.

### F7. Make Issues easier to skim ★★ · S
- [x] Generator (commit 9011a8d) · [x] Retrofit: TL;DR on 22 Issues, Resources added to #001 and #018 · [x] First live Issue checked (2026-12-06: TL;DR with five labelled lines)
- **Design:** prompt adds a 5-bullet **TL;DR** under the verdict paragraph. Resources should cover every CVE in "Patch. Now." (audit agent noted mismatches).
- **Acceptance:** TL;DR present; every CVE in Patch Now has an NVD link.
- **Retrofit:** add a TL;DR to all 24 past Issues (written from each issue's own content) and complete their Resources lists.
- **Shipped:** the prompt adds a five-bullet TL;DR under the verdict (biggest breach, most urgent CVE, key actor move, trend, first action) and asks for a CVE ID next to every Patch. Now. item; a missing TL;DR only logs a warning. Audit result: every CVE already got an NVD link except in #001 (9 CVEs, no Resources) and the rebuilt #018 (4); both now have Resources. TL;DRs written for #001 to #023 except #018 (already a list of the week's notes) and #000 (launch post), each drawn only from that issue's own text, under 25 words a bullet. Patch. Now. items with no CVE (Cacti, "audit your credentials") can't get an NVD link by nature. #001 has no Patch. Now. section and keeps its original format.

---

## Phase 2: Subscriptions and reach

### G1. Email signup (RSS-to-email) ★★★ · M · 👤
- [x] Account created, RSS-to-email add-on bought (you, 2026-11-30) · [x] Form built, off until configured (me) · [x] Form switched on (me, 2026-11-30, commit 27310cd; endpoint verified against Buttondown, live on /subscribe/ and every post footer) · [x] Feed automation in Buttondown (2026-11-30: feed.xml, every new item, **create a draft**, skip old items on, all subscribers, Rich template with the full Issue; status Active) · [ ] Test signup + first emailed Issue (Sunday 2026-12-06)
- **Why:** most security readers subscribe by email, not RSS.
- **Design:** Buttondown. Signup form on `/subscribe/` and in every post footer (`_includes/newsletter-signup.html`), built 2026-11-30 and **off until `newsletter.form_action` is set in `_config.yml`**.
- **Correction (checked on Buttondown's pricing and docs pages, 2026-11-30):** the free plan covers the first 100 subscribers, but **RSS-to-email is a paid add-on (+$9/month)**; it is not on the free tier as first written here. Delivery options: (a) pay the add-on and point it at `feed.xml` (no code; can send automatically or create drafts); (b) stay free and send each new Issue from the Sunday workflow through Buttondown's API (needs an API key secret; whether the API is on the free plan is not yet confirmed); (c) stay free and send by hand. The exact form markup comes from the logged-in embedding settings page, not the public docs.
- **Acceptance:** test subscriber receives the next Issue automatically.
- **To switch to automatic sending:** after a Sunday draft or two look right, change the feed behavior from "Create a draft" to sending immediately in Buttondown, Feeds.

### G2. Cross-post to Bluesky and Mastodon ★★★ · M · 👤
- [x] Accounts created (you, 2026-11-30: @itsalreadywhen@mastodon.social + Bluesky; both sign in via social-check.yml) · [x] Posting added (me, 2026-11-30) · [x] First live posts checked (2026-12-01 Field Note went out on Bluesky, Mastodon and X)
- **Shipped:** `scraper/post_social.py field_note|rtfm|issue`, a step before "Post to X" in all three publishing workflows (`continue-on-error`, so it never blocks X). One post per network with the link in it (neither network penalises links): Bluesky gets a link card with the X thumbnail and clickable tags; Mastodon gets the URL and builds its own card. UTM source is `bluesky` / `mastodon`. Each network stays off until its secrets exist: `BLUESKY_HANDLE`, `BLUESKY_APP_PASSWORD`, `MASTODON_INSTANCE`, `MASTODON_ACCESS_TOKEN`. Dry-run with `SOCIAL_DRY_RUN=1`.
- **Why:** much of the infosec community now lives on Bluesky and infosec.exchange.
- **Design:** add `post_to_bluesky.py` / `post_to_mastodon.py` mirroring the X posters (same hook + link reply pattern, reuse `x_thumbnail.py`). Each runs as a separate, failure-tolerant workflow step so an outage on one network never blocks the others.
- **Acceptance:** one Issue, one Field Note and one RTFM land on all three networks.

### G3. Patch Now as a native X thread ★★ · S
- [x] Code (2026-11-30) · [x] First live thread checked (2026-12-06: tweet plus four thread parts posted)
- **Shipped:** `scraper/x_thread.py` turns the Issue's Patch. Now. list into 1-4 plain-text tweets ("Patch. Now. (i/n)"), posted as replies under the hook, with the link reply last. A failed part stops the thread but never blocks the link. Checked against all 23 past Issues (longest tweet 269 of 280; #001/#003 have no list and fall back to hook + link) and with a fake X client (order, reply chain, failure path).
- **Design:** for Issues, post the "Patch. Now." bullets as a 3–5 tweet thread (no links), link in the final reply. X boosts native threads over link posts.
- **Acceptance:** Sunday thread posts cleanly; compare impressions against the previous 4 weeks.

### G4. LinkedIn newsletter ★★ · S · 👤
- [x] Decided (2026-12-01): no LinkedIn newsletter. Keep the current weekly LinkedIn draft email as is.
- **Design:** you already get a LinkedIn draft by email every Sunday. Publish it as a LinkedIn *newsletter* (subscribers get notified) instead of a post.

### G5. Measure what works ★★ · S · 👤
- [x] Search Console (2026-12-01: URL-prefix property verified by meta tag via _config.yml webmaster_verifications; sitemap.xml submitted, 197 URLs; data starts appearing in 2-3 days) · [x] UTM tags (me, 2026-11-30: every X link reply now carries `utm_source=x&utm_medium=social&utm_campaign=issue|field_note|rtfm`; GA4 shows them under Traffic acquisition) · [ ] Audit agent reads it (me)
- **Retrofit:** none needed (applies to links posted from now on).
- **Design:** add `?utm_source=x&utm_medium=social&utm_campaign=<type>` to every posted link so GA4 shows X → site conversions. Verify the site in Google Search Console and submit `sitemap.xml`. Later, have Audit_User_Agent's `measure` arc pull GA4/Search Console so its reviews are scored against real clicks.

### G6. Credibility line ★ · S · 👤
- [x] Done (2026-11-30): About now reads "Written by a CISO, Developer and Operator who's been executing way too long." Bios on X / Bluesky / Mastodon updated by you.
- **Design:** one line on About and the X bio that says what kind of experience the author has (e.g. "years in IR/SOC") without revealing who.

---

### G7. Own domain and a real blog site ★★★ · M · 👤
- [x] Domain bought (you, 2026-12-01: itsalreadywhen.com + itsalreadywhen.ai at GoDaddy) · [x] Site moved to the domain (me, 2026-12-01) · [x] "Real blog site" scope decided (2026-12-01: upgrade the current Jekyll site, no Ghost)
- **Done 2026-12-01:** GoDaddy DNS: 4 GitHub Pages A records on `@`, `www` CNAME to the GitHub Pages host, the parked record removed; itsalreadywhen.ai forwards (301, HTTPS) to https://itsalreadywhen.com. GitHub Pages custom domain set, certificate issued, HTTPS enforced. Commit 32d07d2: site url/baseurl, posters, workflow live checks, `_BASEURL`, README/CLAUDE.md, Mastodon `rel="me"`; retrofit rewrote 1,192 internal links in 192 posts. Checked: all 191 posts and 172 distinct internal links return 200 on the new domain; old github.io URLs 301 to the same path; www and .ai land on the .com. Search Console: new property https://itsalreadywhen.com/ verified (token swapped in `_config.yml`, commit cc5e7c0), sitemap accepted. Buttondown: new feed https://itsalreadywhen.com/feed.xml active (draft mode, skip old items, Rich template), old github.io feed turned off, no stray drafts.
- **Repo moved, 2026-12-01:** the code now lives in `itsalreadywhen/blog`, owned by its own `itsalreadywhen` GitHub account, with a fresh history (no personal names or emails). Pages, the custom domain and HTTPS moved with it; `www` now points at `itsalreadywhen.github.io`. All publishing secrets were re-added; the manual **Account and key check** workflow tests every one without posting (all passed). The article DB was carried over through the `db-backup` release. The old repo is private with its workflows off, and its github.io address now returns 404 by design. Daily audit reviews now live outside this repo.
- **Left for you:** update the blog link in the X, Bluesky and Mastodon bios and the GA4 web stream URL; then on Mastodon add the site as a profile link to get the verified tick (the `rel="me"` link is live). GoDaddy asks for an emailed code on every DNS save.
- **Note:** feed item IDs changed with the move, so RSS reader subscribers may see the latest posts once more as new.
- **Why:** you want `itsalreadywhen` as its own home, not a github.io address. A domain you own also keeps every link, feed and subscriber if the site ever moves hosts.
- **Availability (checked 2026-12-01 via registry lookup, not a guarantee):** itsalreadywhen.com, .net and .io all showed as unregistered. Buy the .com first; optionally .net to protect it. Any registrar works (Cloudflare Registrar and Porkbun sell at cost and include free WHOIS privacy).
- **Step 1, the domain (cheap, keeps everything working):** GitHub Pages serves custom domains for free with HTTPS. Add a `CNAME` file and DNS records, set `url` to the new domain and `baseurl` to empty, and GitHub redirects the old github.io URLs automatically.
  - Code to update: `_config.yml`, `BLOG_URL` in the four posters (`post_to_x.py`, `post_field_note_to_x.py`, `post_rtfm_to_x.py`, `post_social.py`), `_BASEURL` in `resources.py`, the live-page checks in the three publishing workflows, README and CLAUDE.md.
  - **Retrofit:** in-body RTFM concept links and Related links in past posts use the `/itsalreadywhen/` path and must be rewritten for the new root (deploy check + curl every post afterwards, per the 2026-11-30 lesson).
  - Also move: Buttondown RSS feed URL and signup form, a new Search Console property (Domain type) plus a change-of-address, GA4 stream URL, X / Bluesky / Mastodon bio links, and Mastodon profile link verification (rel="me").
- **Step 2, "real blog site" (decide what it means):** options to weigh together: (a) stay on Jekyll + GitHub Pages and invest in a proper theme, search, tags and archive pages (no new cost, keeps the automation as is); (b) move to a hosted platform such as Ghost, which adds built-in newsletter and memberships but means rewiring the generators to its API and a monthly fee. Recommendation to start: do Step 1 now, then (a), and only consider (b) if paid subscriptions become a goal.
- **Acceptance:** every post, feed and the Subscribe form work on the new domain; old github.io links redirect; a full Field Note / RTFM / Issue cycle publishes and posts correctly from the new URL.

### G8. Site upgrade: look and read like a publication ★★★ · L
Decided 2026-12-01 (G7): keep Jekyll + GitHub Pages and the automation; upgrade the site itself. Shipped in phases, each previewed from a branch before it goes live (`preview.yml` builds a branch without publishing).
- [x] **U1. Design refresh.** (shipped 2026-12-01, afa15ec) Readable type (18px body, ~70ch column), AA contrast (the old grey-on-black failed), light theme for readers who prefer it, clear type badges (Issue / Field Note / RTFM), a real header with a logo mark, mobile nav, better footer.
- [x] **U2. Home page.** (shipped 2026-12-01; hero also shows the Issue's first 3 TL;DR bullets) Latest Issue up top, then latest Field Notes and RTFM side by side, an email signup band, then recent Issues. The full Issue list moves to `/issues/`.
- [x] **U3. Post pages.** (shipped 2026-12-01) Type badge, reading time, previous / next within the same series, cleaner header.
- [x] **U4. Logo and favicon.** (shipped 2026-12-01) SVG mark + favicon + Apple touch icon (the site has none).
- [~] **U8. Bring readers back and convert them (the point of G8).** Your words: "polish and good strong UX that will bring visitors back and get subs". Signup on the home page, at the end of every post and after the TL;DR of Issues (one quiet box, never a pop-up); concrete promise ("a new Issue every Sunday, Field Notes most weekdays, free, one click to leave"); a **Start here** page for first-time visitors; **Read next** on every post (next in series + best related); fast, clean mobile. Measure with GA4 (signups per visit, pages per visit) and Buttondown subscriber count.
  - **Shipped 2026-12-01:** Subscribe button pinned beside the logo on phones (it had scrolled out of view); signup in the home hero and band, after the TL;DR on every Issue, at the end of every post, on /issues/, /start/ and mid-list on /field-notes/; every form sends a GA4 `sign_up` event with `form_location`; Start here page; previous/next cards. **Left:** review signups per form and search terms in GA4 after 2-4 weeks.
- [x] **U5. Search.** (shipped 2026-12-01: /search/ + /search.json, ~386 KB, series filter, shareable ?q= links, GA4 `search` event, signup shown when nothing matches) `/search/` with a static JSON index of every post (no server, no third party).
- [x] **U6. Archive.** (shipped 2026-12-01: /archive/ by month, series filter, month jump links) `/archive/` by month across all three series.
- [x] **U7. Topics.** (shipped 2026-12-01, without touching the generators or post files: 14 topics in `_data/topics.yml`, matched at build time on each post's title + summary; topic chips on every post, /topics/ index, a page per topic, Browse by topic on the home page. Every post has at least one topic, 2.45 on average. To add or tune a topic, edit the keyword list; pages update on the next build.) Original idea: A fixed topic list (ransomware, zero-days, supply chain, identity, cloud, AI, crypto, nation-state...), assigned deterministically by keyword in the generators and retrofitted to every post; a page per topic.
- **Order:** U1-U4 together (one look), then U5 + U6, then U7. All shipped 2026-12-01.
- **Never break:** URLs, feeds, sitemap, Search Console tag, Buttondown form, the post footer and disclaimer, the generators' front matter.

## Phase 3: Publishing cadence and topics

### P1. Make the Issue a verdict, not a recap ★★ · S
- [ ] Done
- **Retrofit:** none (past Issues stay as written; F7 TL;DRs cover skimmability).
- **Design:** Field Notes already cover the daily news, so the Issue prompt should say: lead with what *changed* this week and why it matters, link the week's Field Notes instead of retelling them.

### P2. Recurring segments ★ · S
- [ ] Done
- **Design:** add one rotating box to the Issue: "Defender win of the week" or "Myth of the week". Breaks the all-doom tone and gives the X account a second post per week.

### P3. Test publish time ★ · S · 👤
- [x] Decided (2026-12-01): keep Sunday 14:00 UTC. No trial for now; revisit only if G5 data shows weak Sunday reach.
- **Design:** Issue currently ships Sunday 14:00 UTC (9 am Eastern on a weekend). Trial Monday 11:00 UTC for 4 weeks and compare with G5 data.

### P4. RTFM topic runway ★ · S
- [x] Done (2026-11-30): `weekly-rtfm.yml` counts unused topics after each publish and opens (or comments on) "RTFM topic list is running low" at 4 or fewer. Step logic dry-run in all four cases; 16 topics left today.
- **Design:** when 4 or fewer unused topics remain, the run opens a GitHub issue ("Add RTFM topics") while it still publishes. Next refill due ~Feb 2027.
- **Decision for you:** order upcoming topics to echo the week's news (e.g. run "Edge Devices" the week after a VPN zero-day). CLAUDE.md forbids *sourcing* RTFM from news; choosing the *order* by hand would not break that.

### P5. Close the audit loop ★★ · S · 👤
- [x] Habit started (2026-12-01: a Monday 9am scheduled task on your PC summarizes the week of audit notes into Projects/Blog Weekly Review.md and notifies you; you pick fixes) · [x] First pass through the backlog (me, 2026-11-30)
- **Backlog pass, 2026-11-30:** read all ~150 daily "Top improvement" notes in issue #1. Already fixed by this plan: headline formula (F2), Related links (F6), Patch Now / Resources mismatch (F7). Fixed now: **Issue #019 listed CVE-2026-98432 twice** under two names (flagged Nov 2, 5 and 6; merged into one accurate line); **Resources claimed "Verified links"** while the Sigma half is only a search that is often empty: reworded in the generator and on all 134 posts that carry it (368 link labels). Proposed as F12: in-body links to RTFM for recurring concepts. Left for P1: crypto-heavy weeks reading like the sister blog.
- **Design:** once a week, take the audit agent's "Top improvement" and turn it into one prompt change here. Right now it critiques daily and nothing changes.

---

## Phase 4: Repo hygiene

- [x] **H1** (shipped 2026-11-30, commit 9058632; also renamed the leftover `catchup_tweet.yml` "(temp)" to "Tweet latest Field Note" and kept it, since it is the only manual Field Note tweet button) Remove `scraper/__pycache__/`, `scraper/preview.txt`, `scraper/setup_scheduler.ps1`, `assets/convert.html` (one-off icon converter) (local scheduler, contradicts cloud-only); add `.gitignore`. S
- [x] **H2** (shipped 2026-11-30, commit 756f64c; also fixed the "Adding an RTFM topic" example, which used keys the generator doesn't read, and added the missing `GMAIL_APP_PASSWORD` secret) Update README "Site structure" (still describes the old issue-counter file). S
- [x] **H3** (shipped 2026-11-30, commit 546b99b; smallest Node 24 majors: checkout v5, setup-python v6, cache v5, upload-artifact v6, configure-pages v6, deploy-pages v5, upload-pages-artifact v5; deploy, scrape, export, backup and link-check runs all green with zero Node 20 warnings) Bump `actions/checkout` and `actions/setup-python` to Node 24 versions (deprecation warnings on every run). S
- [x] **H4** (migrated 2026-11-30 at your request, commit 8fca0b7; live smoke test passed) Confirm the `claude-opus-4-8` model string is still the one you want in all three generators. S 👤
  - **Checked 2026-11-30:** `claude-opus-4-8` (digest, Field Note, RTFM) and `claude-opus-5` (LinkedIn draft) are both valid, current model IDs and both ran fine this week. The current default Opus is `claude-opus-5-5`, which is cheaper per token ($4/$20 vs $5/$25 per million).
  - **Switching is not a one-line change.** Opus 5.5 always uses adaptive thinking, and thinking tokens count against `max_tokens`: the Field Note's 800 and the headline retry's 100 would likely truncate. The generators also read `response.content[0].text`, which breaks when the first block is a thinking block. A migration means raising `max_tokens`, setting `output_config.effort`, reading the text block rather than block 0, and re-validating voice on real runs one generator at a time. Your decision whether it's worth it.
  - **Shipped:** all four generators (digest, Field Note, RTFM, LinkedIn draft) now call `claude-opus-5-5` through `scraper/claude_client.py`: explicit effort (`medium` for posts, `low` for the headline retry), `max_tokens` sized for thinking plus reply, text read by block type, server-side fallback opt-in (`fallbacks: "default"`) for false cyber-classifier declines, and a loud failure (nothing published) if the whole chain refuses. SDK `anthropic` 0.40.0 -> 1.17.0. `model-smoke-test.yml` (manual, publishes nothing) passed live: both effort levels answered a cybersecurity prompt with `blocks=['thinking','text']`, which confirms the old `content[0]` read would have broken.
  - **Watch:** first real runs (Field Note 2026-12-01, RTFM 2026-12-02, Issue + LinkedIn draft 2026-12-06): voice, length, any `(served by fallback)` in the logs, and cost per run.
- [x] **H5** (shipped 2026-11-30, commit 257fd30; a gate job lets a Monday 14:00 UTC run proceed only if `_posts/<Sunday>-issue-*.md` is missing; gate logic checked against real dates, Monday branch not exercised live) Weekly digest failed on 2026-10-18 and no Issue shipped that week. Add a Monday retry job when Sunday failed. S
- [x] **H7** Deploy guard (shipped 2026-11-30, commit e0dd18d; first run passed 191/191): before the Jekyll step, validate every post's front matter (parses as YAML, has `title`/`date`) and fail the deploy if not. `jekyll-build-pages` only logs YAML errors and publishes anyway, which is how the 2026-11-30 Issue URL outage went live. S
- [x] **H8** Framework link check (shipped 2026-11-30, commit 6f9ad61; `scraper/check_framework_links.py` + `check-framework-links.yml`, 1st of each month 15:00 UTC; first real run 23 links, 0 stale, 1 unverified (iso.org blocks bots); self-test opened and closed issue #6): a small monthly workflow that fetches every `framework_url` in `rtfm_topics.yml` (and in `_rtfm/` front matter) and opens an issue if a NIST page shows a "Withdrawn" banner or a link 404s. Two of 20 RTFM pieces had quietly gone stale (F9, F10). S
- [x] **H6** (shipped 2026-11-30, commit dcd896d) The live `articles.db` (4,800+ articles, the only record of what each post was based on) exists only in the Actions cache; the committed copy stops at 2026-06-29. Caches are evicted after 7 days unused, so a week of failed scrapes would lose it. Add a weekly job that uploads it as a release asset or commits it. S
  - **Shipped:** `backup-articles-db.yml` (Sundays 18:00 UTC) copies the cached DB to the `db-backup` release (`articles.db` + dated `.db.gz`, newest 8 kept) only after `scraper/ensure_db.py` confirms integrity, 1,000+ rows and a fetch within 3 days. Scrape, Field Note and digest workflows now fall back to that release, with a warning, if the cache is missing or stale. First backup: 4,822 articles; restore from the release tested.
  - **Found on the way:** `weekly-digest.yml` never restored the DB. It scraped onto the stale copy committed in June, so each Issue only saw what the feeds still listed on Sunday (last week: 113 of the week's 173 articles). It now restores the cached DB and saves it back. Next Sunday's Issue is the first built from the full week.

- [x] **H9** Deploy speed and the page-live wait (shipped 2026-12-08, commit d7f2d9a). Every deploy apt-installed ImageMagick to draw `og-image.png`, which no page uses (all point at `og-card.png`). On 2026-12-08 that took 17 minutes, the Field Note's 5-minute page-live wait gave up, and the note was never posted to Bluesky, Mastodon or X (the 15:00 backup run skipped because the note existed). Step removed (deploys now under 75 s), last image kept as a static file, page-live wait raised to 20 minutes in the Field Note, Issue and RTFM workflows. Manual recovery added (commit 0b9f1fb): the "Post latest Field Note (manual)" workflow now posts to Bluesky, Mastodon and X (choice input: all, x, bluesky_mastodon); used on 2026-12-08 at 21:01 UTC to post the missed note to all three. Still open: no automatic retry when a published note fails to post.
  - **Open:** a run that publishes but fails to post is still never retried. Make the backup run post when today's note exists but was not posted.
- [ ] **H10** Headline case misses hyphenated words: 2026-12-07 and 08 titles kept "zero-day" lowercase ("Exchange OWA zero-day CVE-2026-145693 ..."). `headline_case` only acts on 3+ ordinary lowercase words; capitalise lowercase hyphenated compounds too, and retrofit both titles.
- [x] **H11** Field Note story window (shipped 2026-12-09, commit 5d76d12). `get_todays_articles` took stories *published* in the 24 hours before the note (~14:40 UTC), but the scrape runs ~12:00, so anything published between scrape and note was outside both that day's data and the next day's window: about a third of all stories, including the busiest hour (12:00 UTC, 7 am US Eastern). Now windows on `fetched_at` (last 24 h, published within 72 h). 14-day replay on the Dec 6 backup: stories never offered fell from 123 of 389 to 2, every day saw as many or more, no repeats. Also found: `used_in_fieldnote` is set but the Field Note job never saves the DB, so the flag is always 0; harmless with the new window. Live check: Dec 9 note is the first on the new window.
- [x] **H12** Dead feeds were silent (shipped 2026-12-09, commit e96fc93). "NVD CVEs" (nvd-rss.xml) has returned 404 since before launch and never delivered an article; removed. The scraper now raises a run warning when a feed returns an HTTP error or nothing readable, instead of printing "+0". US-CERT alerts feed is still live but rarely updated (last item 2026-10-19); kept. Note: CISA feeds return 403 from home IPs but work from GitHub runners.
- [x] **H13** RTFM catch-up runs (shipped 2026-12-09, commit d7baf78). On 2026-12-09 GitHub started the 14:00 UTC scheduled runs about 95 minutes late (Field Note published 15:27, RTFM 15:37, both posted to all three networks). The Field Note has a 15:00 backup and an idempotency gate; RTFM had neither, so a dropped Wednesday run would have meant no piece that week. Added Wed 16:00 and Thu 14:00 UTC runs; the generate step skips if any piece is dated within the last 6 days (tested against the archive). Dec 9 Field Note was the first on the H11 window: 562 words, F15 revision accepted, 9 sources, clean. Live check 2026-12-10: the Thursday catch-up run skipped ("An RTFM piece dated 2026-12-09 already exists"); the Field Note ran ~90 min late again and published and posted normally (584 words, 11 sources, F15 accepted), and its KEV mention auto-linked to the new Dec 9 RTFM (F12). No feed warnings in the scrape (H12).
- [x] **H15** Backup timer (shipped 2027-01-02). From 2026-12-31 GitHub dropped most scheduled runs: the Wire went from 18 to 36 timed runs a day to 3, and on Jan 2 the scrape and Field Note had not started 2.5 hours after they were due. `.github/workflows/clock.yml` and `scraper/clock.py` now start any overdue job. Each tick waits 30 minutes on the `clock` environment's wait timer, which uses no runner, then starts the next tick. A tick that never waited stops the timer, so it cannot spin. Field Note, RTFM and Issue runs are now one at a time and read main as it is, so a late scheduled run sees what already went out and skips. Tests: `scraper/tests/clock_offline.py`.
- [x] **H14** Content review of 2026-09-27 to 2026-12-12 (shipped 2026-12-12, commit 3c64361). All 91 posts read against their cited sources. 83 posts got text changes: 279 text edits and 17 new titles (URLs unchanged), plus 15 dated correction lines where the advice or a key fact was wrong (worst: cPGuard versions reversed on Nov 4, wrong Adobe Commerce CVE on Oct 28, RTFM built on the revoked BOD 22-01). Social posts already sent keep their old wording.
- [x] **F16** Full fact check before publishing (shipped 2026-12-12). `fix_facts.py` now checks the whole draft (headline, summary, claims, advice, sign-off) against the full articles and NVD/KEV records. Notes use up to 8 cited articles; Issues ask which of the week's articles each story came from and read up to 22. RTFMs go through `check_standards()`, a web search limited to the standards bodies' sites. Code rejects a revision that adds an unsourced CVE, version or figure, loses a section or runs long; it retries once, then keeps the draft and leaves a warning on the run. `HOUSE_STYLE` and `habits()` in `note_quality.py` cover the repeated phrases. Tested on the original wording of 8 of the notes, 2 of the Issues and the RTFM corrected in H14: the known error was caught in 10 of 11. Missed: the December 9 Exchange mitigation month, where the cited article is ambiguous. Known limits: Dark Reading and cisa.gov block the fetch, so those stories fall back to the teaser; an Issue check can take about 13 minutes. Test any change with the `f15-dry-run.yml` workflow (inputs: post paths and the commit to read them from).
- [x] **F17** Fact check length rule (shipped 2026-12-18, commit a7080ee). F16 rejected corrections a few words over the limit, so the Dec 13, 17 and 18 Field Notes were published unchecked. A slightly long correction is now accepted after one retry. The three notes were rechecked and corrected with dated lines (commit a3d5f0c).
- [x] **W1** The Wire, short briefs around the clock. LIVE on the site since 2026-12-19 (`.github/workflows/wire.yml`); set the repo variable `WIRE_ENABLED` to anything but true to stop it. Every story is posted to X, Bluesky and Mastodon since 2026-12-19 (`WIRE_SOCIAL`; three a pass, the first 8 a day on X with a link). The boss reviews the team on the first pass after 6am Mountain and the summary email goes out on the first pass after 7am, so it covers the night; the email lists only orders and rules still in force, and "Needs you" holds a yes or no question or nothing. The newsroom checks and corrects itself, and emails a summary each morning after 7am Mountain (`scraper/wire_summary.py`). Roles: desk, researcher, reporter, checker, engineer (countermeasures) and an editor who approves every brief and rules on challenges. Full test of 2026-12-18 (14 hours): 12 briefs, $8.79. Since then: 2 searches a story instead of 3, only urgent stories after 70% of the day's money, and the editor can detach a misfiled update. Not retested since.
- [x] **W2** Light cards for X (shipped 2026-12-18, commit 0a3ded1). The old near-black card repeated the post text and said "ISSUE #?". Now `scraper/art_director.py` picks a short headline and at most one number, both checked against the post in code; `scraper/x_card.py` draws the card; any failure falls back to a plain card with the post's title. Baseline for Sept 19 to Dec 18: best post 104 impressions, most under 50. Compare on or after 2027-01-18. Bluesky uses the same card since c55aee7.
- [x] **W3** One look and one platform check (shipped 2026-12-18, commits c55aee7 and 8a93a94). Red for news and blue for RTFM on the site and the cards; new link preview, favicon and app icon. `scraper/platform_team.py` runs daily at 17:30 UTC: compares each X, Bluesky and Mastodon post with its page, finds missing posts and dead pages, and reviews the cards on Mondays. It never posts. Its notes live in the Actions cache, not the repo. Posts are trimmed at whole words.
- [x] **W5** Field Note from the Wire (shipped 2026-12-19, commit e541dbf). `scraper/field_note.py` now writes a morning action list from the last 24 hours of Wire briefs, links each item to its full story, and adds the next three days of CISA deadlines. If the Wire ran nothing, it falls back to the scraped articles. Tests: `scraper/tests/field_note_offline.py`.
- [x] **W6** Nothing runs without the editor in chief (shipped 2026-12-20). `scraper/sign_off.py`: the Issue, Field Note and RTFM are read beside the Wire's record and the sources, then run, sent back (twice at most) or held; a held piece fails its run. The Issue is now written from the Wire's finished stories, and scraped articles fill in only when the week has fewer than 25. Writers read the reporter's checklist and the lessons in `scraper/sign_offs.json`. The standards desk rereads the same day with the Wire's record in hand; a piece that ran without a sign-off is read by the editor too, and a refused correction goes back once with the reason. See how it would rule on a published piece: `f15-dry-run.yml` with `boss` ticked and a full commit SHA.
- [x] **W4** Corrections and retractions (shipped 2026-12-18). `scraper/standards_desk.py` runs inside the daily platform check: rereads Issues and Field Notes 1 to 4 days old against their sources, and fixes posts that contradict the site. An editor approves each case, a second reader judges retractions, and the official CVE record outranks any article. At most 2 a day. Record in `_data/corrections.yml`, shown at `/corrections/`. Off switch: repo variable `STANDARDS_DESK_LIVE` (anything but `true`).

---

## Why F1 first, then F2

- **F1 has the most reach for the least risk.** Field Notes are 7 of the ~9 posts a week, and the title is what shows up in every tweet card, RSS item, Google result and archive row. It is one prompt line and one parse, it does not change any URL, and it is validated with a single `workflow_dispatch`.
- **F2 is the next highest return:** same size of change, and it fixes the one problem your own audit agent flags every single day.
- **F4 (sources) matters most for trust**, but it is a bigger change to two generators. Do it third, once F1/F2 have shown the prompt-change loop works.
- **G1 and G2 are the biggest growth levers** but need accounts from you. Create them whenever convenient and they can run in parallel with Phase 1.
