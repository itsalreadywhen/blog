---
layout: field_note
title: "Ivanti Patches Two More Exploited Connect Secure Zero-Days"
date: 2026-11-02
summary: "Ivanti patched two more actively exploited Connect Secure zero-days now in CISA's KEV catalog, while a new VOLTA infostealer uses LLMs to triage stolen data."
description: "Ivanti patched two more actively exploited Connect Secure zero-days now in CISA's KEV catalog, while a new VOLTA infostealer uses LLMs to triage stolen data."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first told you to rely on Ivanti's Integrity Checker Tool. This attacker evaded it.*

## Today's Field Note
Ivanti is back on the board, and not in a good way. Two more Connect Secure zero-days, CVE-2026-111357 and CVE-2026-118527, have been chained in attacks running since at least October 1, and CISA has already dropped both into the KEV catalog. If you run ICS gateways, assume the window of quiet exploitation predates the patch by a month, which means patching alone does not close the book. Separately, the VOLTA infostealer (aka VOLTA-AUTODOXER) is leaning on Claude, Gemini, and Kimi to rank victims by financial value, which is less a novelty and more a sign that commodity stealers now triage their own loot. The usual Chromium credentials, Outlook, and Slack data are all in scope.

## Today's Action
- Patch Ivanti Connect Secure to the fixed builds now and treat CVE-2026-111357 and CVE-2026-118527 as KEV-mandated emergencies, not routine updates.
- Hunt for compromise predating the patch: review ICS logs back to October 1 for anomalous sessions, new admin accounts, and config changes.
- Do not trust a clean Integrity Checker result; this attacker evaded it and tampered with logs. Rotate all secrets, certificates, and admin credentials tied to the gateway.
- For VOLTA: rotate browser-stored credentials and session cookies for high-value accounts, and alert on mass Chromium credential store and Slack/Outlook token access.
- Enforce MFA and short session lifetimes on anything a stealer could harvest, so lifted cookies expire fast.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-111357**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111357) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111357)
- **CVE-2026-118527**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-118527) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-118527)

## Sources

The reporting this post draws on:

- [Ivanti Patches Two More Zero-Days Exploited in Connect Secure Attack Chain](https://www.securityweek.com/ivanti-patches-two-more-zero-days-exploited-in-connect-secure-attack-chain/) (SecurityWeek)
- [New VOLTA Infostealer Uses Claude, Gemini, and Kimi AI to Rank Victims by Financial Value](https://thehackernews.com/2026/11/new-volta-infostealer-uses-claude.html) (The Hacker News)
- [Ivanti patches two more Connect Secure zero-days chained in attacks](https://www.bleepingcomputer.com/news/security/ivanti-patches-two-more-connect-secure-zero-days-chained-in-attacks/) (Bleeping Computer)

*Patched does not mean clean. Go look.*

## Related

- [Ivanti Zero-Days Chained for Root on Fully Patched Appliances](/field-notes/2026/10/14/field-note/)
- [PHP2Shell Attacks Are Rooting Palo Alto Firewalls](/field-notes/2026/10/31/field-note/)
- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*