"""Two real stories through the whole team, to see what sharing one reading of the sources saves."""
import json
from datetime import datetime, timezone
import wire
from claude_client import make_client
STORIES = [("Cisco Secure Firewall ASA and FTD Software SSL VPN Vulnerabilities", "Cisco", "advisory", "2026-12-17T19:43:00+00:00",
            "https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-authbypass-h79qD82x"),
           ("TA393: hackers-for-hire cultivate Gulf targets for credential phishing", "Proofpoint", "news", "2026-12-16T16:00:00+00:00",
            "https://www.proofpoint.com/us/blog/threat-insight/killing-me-softly-ta393-hackers-hire-cultivate-gulf-targets-credential-phishing")]
now = datetime(2026, 12, 18, 2, 0, tzinfo=timezone.utc)
state = {"spend": {}, "pending": [], "orders": {"checker_effort": "high"}}
team = wire.Team(make_client(), state, now)
for n, (title, source, kind, at, url) in enumerate(STORIES):
    before = team.spent
    story = dict(articles=[dict(id=f"t{n}", title=title, source=source, category=kind, published_at=at, url=url, summary=title)], urgent=False,
                 importance=4, tries=0, update_of="", why="Widely used or aimed at named sectors.", to_reporter="", since=at)
    wire.research(team, story, now)
    facts, sources = wire.gather(story)
    print(f"[trial] facts {len(facts)} characters from {len(sources)} sources, dated {wire.page_date(url)}")
    outcome, b = wire.report(team, story, None, [], (facts, sources), now)
    print(f"[trial] {outcome}, ${team.spent - before:.2f}")
    print(json.dumps({k: b[k] for k in wire.BRIEF} if b else None, indent=1))
print("[trial] costs", json.dumps(state["costs"]))
