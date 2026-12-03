---
layout: field_note
title: "vBulletin and Django RCE flaws now have public exploit code"
date: 2026-12-03
summary: "Public exploits now exist for a vBulletin RCE (CVE-2026-137330) and Django's 'Django4Shell,' and JetBrains disclosed a critical TeamCity auth bypass (CVE-2026-136858)."
description: "Public exploits now exist for a vBulletin RCE (CVE-2026-137330) and Django's 'Django4Shell,' and JetBrains disclosed a critical TeamCity auth bypass (CVE-2026-136858)."
---

## Today's Field Note
Two web-facing remote code execution bugs now have public exploit code, and a critical CI server bug sits right behind them. vBulletin's CVE-2026-137330 ("vBulletin2Shell") lets anyone without an account run OS commands on a self-hosted forum. The fix shipped November 19, and researcher Duarte Santos published a full analysis Tuesday. There are no confirmed attacks yet, though a full public writeup tends to change that. Django also patched "Django4Shell," an RCE with PoC details already public. JetBrains disclosed CVE-2026-136858 (CVSS 9.1) in on-premises TeamCity, which lets an unauthenticated attacker who can reach the server bypass authentication and take over authorized build agents. Build agents hold your secrets and touch your artifacts, so a compromised agent is a supply chain problem.

## Today's Action
- Apply vBulletin's November 19 update on every self-hosted instance. If you can't patch today, put the forum behind authentication or take it offline, then check for unexpected child processes under the web server user.
- Upgrade Django to the patched release named in the project's advisory. Inventory the apps first, including internal tools, admin panels and anything a vendor bundled.
- Patch on-prem TeamCity for CVE-2026-136858 and confirm the server is not reachable from the internet. Review the authorized agents list for any agent you don't recognize.
- If a TeamCity server was exposed before patching, rotate the credentials, tokens and signing keys available to its build agents.
- Hunt for webshells and new files in the web roots of exposed vBulletin and Django hosts.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-136858**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136858) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136858)
- **CVE-2026-137330**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-137330) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-137330)

## Sources

The reporting this post draws on:

- [Django Patches ‘Django4Shell’ Flaw Leading to RCE](https://www.securityweek.com/django-patches-django4shell-flaw-leading-to-rce/) (SecurityWeek)
- [Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution](https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html) (The Hacker News)
- [Critical JetBrains TeamCity Flaw Lets Attackers Hijack Build Agents Without Authentication](https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html) (The Hacker News)

*The patch shipped weeks ago. The exploit shipped Tuesday. Guess which one people read.*

## Related

- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)
- [WhatsApp Forces iPhone Updates as Web-Based iOS Malware Spreads](/field-notes/2026/12/02/field-note/)
- [Edge Devices Are the New Front Door](/rtfm/2026/12/02/edge-devices-are-the-new-front-door/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*