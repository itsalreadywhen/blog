---
layout: field_note
title: "Arista VeloCloud and Fastjson Max-Severity Flaws Under Attack"
date: 2026-07-28
summary: "Two maximum-severity flaws under active exploitation (Arista VeloCloud CVE-2026-16812 and an unpatched Fastjson RCE), plus a critical unauthenticated TeamCity bug with a fix already out."
description: "Two maximum-severity flaws under active exploitation (Arista VeloCloud CVE-2026-16812 and an unpatched Fastjson RCE), plus a critical unauthenticated TeamCity bug with a fix already out."
---

## Today's Field Note
Three things are on fire and only one has a full patch. Arista VeloCloud Orchestrator on-prem is being hit as a zero-day via CVE-2026-16812, a CVSS 10.0 OS command injection that hands attackers privileged internal functions. Separately, attackers are landing unauthenticated RCE against US firms through a Fastjson flaw that fires under the library's stock default config, and there is no patch yet. JetBrains also shipped fixes for CVE-2026-63077 (CVSS 9.8) in TeamCity On-Premises, an unauthenticated command execution path that will draw exploit attempts fast now that it is public. VeloCloud and TeamCity are classic pivot points into build pipelines and internal networks, so treat both as time-sensitive.

## Today's Action
- Patch Arista VeloCloud Orchestrator on-prem now; if you cannot, pull it off the internet and audit for command-injection artifacts and unexpected privileged calls.
- Update TeamCity On-Premises to 2025.11.7 or 2026.1.3 today, and check exposed instances for signs of pre-patch access.
- Inventory apps using Fastjson, disable autotype and any non-default deserialization, and restrict outbound connections from affected services until a fix lands.
- Hunt VeloCloud and TeamCity hosts for new accounts, webshells, and anomalous outbound traffic; a present patch proves nothing about earlier access.
- Assume internet-facing TeamCity has already been probed; rotate any credentials, tokens, and CI secrets those instances could reach.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-16812**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-16812) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-16812)
- **CVE-2026-63077**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63077) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63077)

## Sources

The reporting this post draws on:

- [Attackers Exploit Arista VeloCloud Orchestrator Command Injection Flaw](https://thehackernews.com/2026/07/attackers-exploit-arista-velocloud.html) (The Hacker News)
- [Critical TeamCity Flaw Could Let Attackers Run OS Commands Without Logging In](https://thehackernews.com/2026/07/critical-teamcity-flaw-could-let.html) (The Hacker News)
- [Critical Arista VeloCloud Orchestrator Vulnerability Exploited as Zero-Day](https://www.securityweek.com/critical-arista-velocloud-orchestrator-vulnerability-exploited-as-zero-day/) (SecurityWeek)

*Two zero-days and a fresh CVSS 9.8. Patch the one you can, cage the two you can't.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [TeamCity Exploited and CISA Gives a 3-Day Deadline on Three KEV Flaws](/field-notes/2026/08/06/field-note/)
- [Iran-Linked Actors Hit 30-Plus Minnesota Water Systems](/field-notes/2026/07/31/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*