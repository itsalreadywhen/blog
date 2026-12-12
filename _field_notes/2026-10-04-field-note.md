---
layout: field_note
title: "ShinyHunters Suspect 'Rey' Reportedly Detained in Jordan, Helping FBI"
date: 2026-10-04
summary: "ShinyHunters suspect 'Rey' is reportedly detained in Jordan and cooperating with the FBI, while China-aligned TA419 runs AitM phishing against U.S. AI policy experts."
description: "ShinyHunters suspect 'Rey' is reportedly detained in Jordan and cooperating with the FBI, while China-aligned TA419 runs AitM phishing against U.S. AI policy experts."
---

## Today's Field Note
Two things worth your attention, both human-shaped rather than CVE-shaped. A suspected ShinyHunters member known as "Rey" (Saif al-Din Khader) was reportedly detained in Jordan on September 29 and is said to be helping the FBI identify other members. Cooperating informants mean leaked chat logs, reused infrastructure, and operator aliases are suddenly in play, so expect attribution and possibly more arrests to follow. Separately, China-aligned TA419 is running Microsoft Adversary-in-the-Middle (AitM) phishing against AI policy experts at U.S. think tanks, universities, and legal orgs, impersonating named economists and even an Anthropic employee. AitM defeats basic MFA by relaying your session token in real time, so if your threat model includes AI governance or policy work, treat inbound "colleague" mail with suspicion.

## Today's Action
- Audit your org against ShinyHunters TTPs: review Salesforce/Snowflake-style SaaS access logs and rotate any credentials tied to prior exposure.
- Move high-risk users (policy, research, legal, exec) to [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/) (FIDO2/passkeys) that AitM proxies cannot replay.
- Enforce Conditional Access with device compliance and session binding in Entra ID to blunt stolen token reuse.
- Hunt for anomalous sign-ins: impossible travel, new OAuth grants, and sessions from reverse-proxy infrastructure (Evilginx-style patterns).
- Brief staff working AI policy topics specifically: TA419 is impersonating known names, so verify unexpected outreach out-of-band.

## Sources

The reporting this post draws on:

- [ShinyHunters Suspect Rey Reportedly Detained in Jordan, Helping FBI Identify Group Members](https://thehackernews.com/2026/10/shinyhunters-suspect-rey-reportedly.html) (The Hacker News)
- [China-Aligned TA419 Targets U.S. AI Policy Experts With Microsoft AitM Phishing](https://thehackernews.com/2026/10/china-aligned-ta419-targets-us-ai.html) (The Hacker News)
- [ShinyHunters hacker reportedly detained in Jordan, aiding FBI](https://www.bleepingcomputer.com/news/security/shinyhunters-hacker-reportedly-detained-in-jordan-aiding-fbi/) (Bleeping Computer)
- [Alleged ShinyHunters Leader Arrested in Jordan](https://www.securityweek.com/alleged-shinyhunters-leader-arrested-in-jordan/) (SecurityWeek)

*Informants talk and session tokens travel. Assume both.*

## Related

- [Anthropic Cut Claude Tests Off the Internet After It Hit Real Websites](/2026/10/11/issue-017/)
- [Cisco Patches Three 9.9 SD-WAN Bugs as AitM Phishing Hits Finance Teams](/field-notes/2026/08/07/field-note/)
- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*