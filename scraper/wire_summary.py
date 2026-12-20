"""The editor in chief's morning summary, emailed to the publisher once a day after 7am Mountain.

    python scraper/wire_summary.py          sends it if today's hasn't gone (SUMMARY_DRY_RUN=1 prints it)

Built by code from the newsroom's own records, so it costs nothing and can't flatter.
The day it was last sent is kept in wire_state.json.
"""
import os
import smtplib
from datetime import datetime, timedelta, timezone
from email.mime.text import MIMEText

import wire
from post_social import one

HOME, HOUR = wire.HOME, 7
NAMES = {"desk": "News desk", "researcher": "Researcher", "reporter": "Reporter", "checker": "Fact checker",
         "engineer": "Countermeasures engineer", "boss": "Editor in chief", "standards": "Standards editor"}


def lines(rows, none):
    return "\n".join(f"- {r}" for r in rows) or none


def platform_lines(state, review, now):
    """What the daily check of the site and the social accounts found, and what the editor in chief says about it."""
    found = wire.platform_report(now)
    if not found:
        return "The check did not run in the last day."
    rows = found["problems"] + found["posts_at_odds_with_their_page"]
    said = (review or {}).get("platform", "").strip()
    more = [f"and {len(rows) - 5} more"] if len(rows) > 5 else []
    return lines(rows[:5] + more, "Everything matches.") + (f"\n{said}" if rows and said else "")


def trouble(state, of, since, now):
    """What broke and what it means for readers. Empty on a normal day."""
    out = []
    hours = {e["at"] for e in of("outage")}
    if hours:
        out.append(f"The AI service failed in {len(hours)} run{'s' if len(hours) > 1 else ''}. The stories were kept and tried again.")
    ran_out = state.get("money_out")
    if ran_out and since < datetime.fromisoformat(ran_out) <= now:
        out.append(f"The day's ${wire.MAX_DOLLARS_PER_DAY:.0f} ran out at {datetime.fromisoformat(ran_out).astimezone(HOME):%H:%M} Mountain. Paid work stopped until the next day.")
    out += [f"The daily review failed twice and stopped for the day ({e['detail']})." for e in of("review_stuck")]
    out += [f"Not settled when read again: {e['title']}. {e['detail']}" for e in of("recheck_stuck")]
    out += [f"The correction to \"{e['title']}\" could not be posted on {e['detail']} after three tries." for e in of("correction_unsent")]
    quiet = [(n, now - datetime.fromisoformat(t)) for n, t in state.get("silent", {}).items()]
    out += [f"Nothing from {n} for {d.days} day{'s' if d.days > 1 else ''}. The team reads its other sources meanwhile." for n, d in quiet if d >= timedelta(days=1)]
    unposted = {}
    for k, r in state.get("posted", {}).items():
        if since < datetime.fromisoformat(r["at"]) <= now:
            for c, n in r.get("tries", {}).items():
                if n >= 3 and c not in r["ids"]:
                    unposted.setdefault(c, []).append(k)
    return out + [f"{c} refused {len(k)} post{'s' if len(k) > 1 else ''} after three tries." for c, k in unposted.items()]


def summary(state, briefs, now):
    since = datetime.fromisoformat(state["summary_sent"]) if state.get("summary_sent") else now - timedelta(days=1)
    new = [b for b in briefs if since < b["date"] <= now]
    log = [e for e in state.get("log", []) if since < datetime.fromisoformat(e["at"]) <= now]
    of = lambda *what: [e for e in log if e["what"] in what]
    flaws = sum(b.get("beat") == "flaw" for b in new)
    days = sorted(state.get("spend", {}))[-2:]
    review = next((r for r in reversed(state.get("reviews", [])) if datetime.fromisoformat(r["at"]) > since), None)
    changed = [b for b in briefs if b.get("corrected") and any(b["id"] == e["brief"] if "brief" in e else e["title"] == b["title"]
                                                               for e in of("recheck_material_error", "recheck_minor_error"))]
    missed, put_back = of("missed_urgent", "missed_big_story", "dropped_big"), of("desk_missed", "slipped_past")
    broke = trouble(state, of, since, now)
    rules = wire.load_notes()  # only what is still on somebody's checklist
    learned = [f"{NAMES.get(e['title'], e['title'])}{' (sharpened an earlier rule)' if e['what'] == 'repeated' else ''}: {e['detail']}"
               for e in of("learned", "repeated") if any(e["detail"].startswith(n["note"] + " Because:") for n in rules.get(e["title"], []))][:8]
    orders = [f"{d['order'].replace('_', ' ')}: {d['value']}, until {d['due']}. {d['why']}" for d in state.get("decisions", []) if d["status"] == "open"]
    first, total = len(of("published_first_time")), len(of("published_first_time", "published_after_revision"))
    ask = (review or {}).get("ask_publisher", "").strip()
    needs = [ask] if "?" in ask else []  # a question to answer, not a remark
    reviewed = f" (review at {datetime.fromisoformat(review['at']).astimezone(HOME):%H:%M} Mountain)" if review else ""
    if not new:
        needs.insert(0, "No stories ran in this stretch. If that was not a quiet news day, something is stuck.")
    social = "on" if os.environ.get("WIRE_SOCIAL") == "true" else "off"
    body = f"""NEEDS YOU
{lines(needs, 'Nothing today.')}
{chr(10) + "WHAT BROKE" + chr(10) + lines(broke, "") + chr(10) if broke else ""}
STORIES: {len(new)}, of which {len(new) - flaws} are not about software flaws
{lines([b['title'] + (' [Act today]' if b.get('urgent') else '') + chr(10) + '  ' + one('wire', wire.WIRE_DIR / (b['id'] + '.md'))['url'] for b in new], 'None.')}

FROM THE EDITOR IN CHIEF{reviewed}
{review['summary'] if review else 'No review since the last summary.'}
{('Own mistakes: ' + review['own_mistakes']) if review else ''}

ACCURACY
{first} of {total} stories were approved the first time. The fact checker made {len(of('checker_fix'))} corrections before anything ran.
Corrected after running: {len(changed)}
{lines([b['title'] + ': ' + b['corrected'] for b in changed], '')}

THE ISSUE, FIELD NOTE AND RTFM (the editor in chief reads each one before it runs)
{chr(10).join(wire.longer_pieces(since.isoformat())) or 'None ran in this stretch.'}

BIG NEWS WE MISSED
{lines([e['title'] for e in missed], 'None the team knows of.')}
{"Caught late by the editor in chief and sent to the team:" + chr(10) + lines([e['title'] for e in put_back], '') if put_back else ''}

SITE AND SOCIAL CHECK
{platform_lines(state, review, now)}

WHAT THE TEAM LEARNED
{lines(learned, 'No new rules.')}

ORDERS IN FORCE
{lines(orders, 'None.')}

MONEY (days run on UTC, ending at 5pm Mountain in winter)
{lines([f"{d}: ${state['spend'][d]:.2f} of ${wire.MAX_DOLLARS_PER_DAY:.0f}" for d in days], 'Nothing spent.')}

SOCIAL POSTS: {social}{f"{chr(10)}X links, trial to {wire.LINK_TRIAL['until']}: {list(state['x_followers'].values())[-1]} followers, goal {wire.LINK_TRIAL['goal']}" if state.get("x_followers") else ""}
"""
    return f"The Wire, {now.astimezone(HOME):%A %B} {now.astimezone(HOME).day}: {len(new)} stories", body


def due(state, now):
    here = now.astimezone(HOME)
    last = state.get("summary_sent")
    return here.hour >= HOUR and (not last or datetime.fromisoformat(last).astimezone(HOME).date() < here.date())


def send(subject, body):
    user = os.environ["GMAIL_USER"].strip()
    msg = MIMEText(body, "plain", "utf-8")
    msg["Subject"], msg["From"], msg["To"] = subject, user, user
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=30) as s:
        s.login(user, os.environ["GMAIL_APP_PASSWORD"].strip().lstrip("\ufeff"))
        s.sendmail(user, user, msg.as_string())


def main():
    now, state = datetime.now(timezone.utc), wire.load_state()
    dry = os.environ.get("SUMMARY_DRY_RUN") == "1"
    if not dry and not due(state, now):
        print("[summary] not due")
        return
    subject, body = summary(state, wire.published(), now)
    if dry:
        print(subject + "\n\n" + body)
        return
    send(subject, body)
    state["summary_sent"] = now.isoformat()
    wire.save_state(state, now)
    print("[summary] sent")


if __name__ == "__main__":
    main()
