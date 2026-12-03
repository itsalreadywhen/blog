---
layout: field_note
title: "Coordinated OT Intrusions Hit Minnesota Water Utilities"
date: 2026-07-29
summary: "Active exploitation of a Check Point SmartConsole auth bypass (CVE-2026-16232) now has a public PoC, while coordinated OT intrusions hit Minnesota water utilities and Gitea/vBulletin ship critical RCE fixes."
description: "Active exploitation of a Check Point SmartConsole auth bypass (CVE-2026-16232) now has a public PoC, while coordinated OT intrusions hit Minnesota water utilities and Gitea/vBulletin ship critical RCE fixes."
---

## Today's Field Note
The Check Point SmartConsole authentication bypass (CVE-2026-16232, CVSS 9.3) was already under active exploitation, and now Rapid7 has published a working PoC, so the window between "aware" and "compromised" just closed for anyone still running unpatched Security Management or MDS servers. Separately, dozens of Minnesota water and wastewater utilities were hit in coordinated OT intrusions that disrupted automated controls, which is the kind of thing the fresh CISA/ACSC isolation guidance exists to survive. Two more critical pre-auth RCEs landed with public exploits: Gitea (CVE-2026-60004, 9.8) lets any repo writer plant a Git hook, and vBulletin allows unauthenticated PHP execution via template rendering. None of these are theoretical. Pick your patch order and move.

## Today's Action
- Patch Check Point Security Management and MDS to a fixed build for CVE-2026-16232 now, then hunt SmartConsole login logs for anomalous auth events predating the fix.
- Upgrade Gitea to 1.27.1 to close CVE-2026-60004, and audit which accounts hold repository write access.
- Patch internet-facing vBulletin instances and review web server logs for suspicious template rendering requests.
- If you run OT, pull the CISA/ACSC isolation guidance and confirm you can actually operate segments in manual/isolated mode. A plan on paper does not count.
- Assume PoC availability means mass scanning within hours; prioritize any of the above that are internet-exposed.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-16232**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-16232) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-16232)
- **CVE-2026-60004**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-60004) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-60004)

## Sources

The reporting this post draws on:

- [Public PoC Released for Exploited Check Point SmartConsole Authentication Bypass](https://thehackernews.com/2026/07/rapid7-releases-poc-for-exploited-check.html) (The Hacker News)
- [New Gitea RCE Lets Repository Writers Plant a Git Hook to Run Shell Commands](https://thehackernews.com/2026/07/new-gitea-rce-lets-repository-writers.html) (The Hacker News)

*Patch the exploited ones first. The theoretical ones can wait for coffee.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [Check Point SmartConsole Auth Bypass Exploited in the Wild](/field-notes/2026/07/23/field-note/)
- [SLEEPWALKER Backdoor Waits Silently for a Single Crafted Packet](/field-notes/2026/08/26/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*