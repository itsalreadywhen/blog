---
layout: field_note
title: "vBulletin and Django RCE Flaws Now Have Public Exploit Details"
date: 2026-12-03
summary: "Exploit details are now public for a vBulletin RCE (CVE-2026-137330) and Django's 'Django4Shell,' and JetBrains disclosed a critical TeamCity auth bypass (CVE-2026-136858)."
description: "Exploit details are now public for a vBulletin RCE (CVE-2026-137330) and Django's 'Django4Shell,' and JetBrains disclosed a critical TeamCity auth bypass (CVE-2026-136858)."
---

## Today's Field Note
Two web-facing remote code execution bugs now have public exploit details, and a critical CI server bug sits right behind them. vBulletin's CVE-2026-137330 ("vBulletin2Shell") lets anyone without an account run OS commands on a self-hosted forum. The fix shipped November 19, and researcher Duarte Santos published a full analysis Tuesday. There are no confirmed attacks yet, though a full public writeup tends to change that. Django also patched "Django4Shell" (CVE-2026-124827, CVSS 8.8), with PoC details already public. It needs a logged-in attacker and an app that uses GeoDjango's RasterField. JetBrains disclosed CVE-2026-136858 (CVSS 9.1) in on-premises TeamCity, which lets an unauthenticated attacker who can reach the server bypass authentication and take over authorized build agents. Build agents hold your secrets and touch your artifacts, so a compromised agent is a supply chain problem.

## Today's Action
- Apply vBulletin's November 19 update on every self-hosted instance. If you can't patch today, put the forum behind authentication or take it offline, then check for unexpected child processes under the web server user.
- Upgrade Django to 6.1.4, 6.0.11 or 5.2.20, GeoDjango apps first. Inventory the rest, including internal tools, admin panels and anything a vendor bundled.
- Patch on-prem TeamCity for CVE-2026-136858 and confirm the server is not reachable from the internet. Review the authorized agents list for any agent you don't recognize.
- If a TeamCity server was exposed before patching, rotate the credentials, tokens and signing keys available to its build agents.
- Hunt for webshells and new files in the web roots of exposed vBulletin and Django hosts.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-124827**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-124827) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-124827)
- **CVE-2026-136858**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136858) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136858)
- **CVE-2026-137330**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-137330) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-137330)

## Sources

The reporting this post draws on:

- [Django Patches ‘Django4Shell’ Flaw Leading to RCE](https://www.securityweek.com/django-patches-django4shell-flaw-leading-to-rce/) (SecurityWeek)
- [Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution](https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html) (The Hacker News)
- [Critical JetBrains TeamCity Flaw Lets Attackers Hijack Build Agents Without Authentication](https://thehackernews.com/2026/12/critical-jetbrains-teamcity-flaw-lets.html) (The Hacker News)

*The patch shipped weeks ago. The exploit shipped Tuesday. Guess which one people read.*

## Related

- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)
- [Arista VeloCloud and Fastjson Max-Severity Flaws Under Attack](/field-notes/2026/07/28/field-note/)
- [JetBrains Got Breached Through Its Own Unpatched TeamCity](/field-notes/2026/09/06/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*