---
layout: field_note
title: "ShinyHunters Retools Its Oracle PeopleSoft Exploit"
date: 2026-09-28
summary: "Citrix confirms two actively exploited NetScaler RCE zero-days now in CISA's KEV, while ShinyHunters retools its Oracle PeopleSoft exploit."
description: "Citrix confirms two actively exploited NetScaler RCE zero-days now in CISA's KEV, while ShinyHunters retools its Oracle PeopleSoft exploit."
---

## Today's Field Note
Citrix has confirmed two NetScaler ADC and Gateway zero-days, CVE-2026-88771 (CVSS 9.5, unauthenticated) and CVE-2026-88772, both under active exploitation and now sitting in CISA's KEV with a Wednesday deadline for federal agencies. Admins were pulling appliances offline before patches even landed, which tells you how this is trending. Internet-facing NetScaler remains the perennial soft target, and RCE plus unauthenticated is the combination that turns a slow weekend into an incident bridge. Separately, ShinyHunters has retooled its exploit for the Oracle PeopleSoft flaw CVE-2026-35273, so if you run PeopleSoft, you are already in scope for an extortion crew that follows through. Capture evidence, patch the edge, then go look for what already walked in.

## Today's Action
- Apply Citrix's NetScaler updates for CVE-2026-88771 and CVE-2026-88772 now; if you cannot patch immediately, take affected appliances offline, as several CERTs and security providers advised.
- Assume compromise on any NetScaler that was internet-facing and unpatched: kill and rotate all sessions, terminate active tokens, and hunt for webshells and unexpected admin activity.
- Patch Oracle PeopleSoft against CVE-2026-35273 and review logs for ShinyHunters-style data staging and exfiltration.
- Rotate NetScaler and PeopleSoft service credentials, secrets, and certificates that may have been exposed during the exposure window.
- Confirm your KEV tracking flags both Citrix CVEs and validate patch status against the CISA Wednesday deadline, whether or not you are a federal agency.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-35273**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-35273) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-35273)
- **CVE-2026-88771**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-88771) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-88771)
- **CVE-2026-88772**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-88772) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-88772)

## Sources

The reporting this post draws on:

- [Google Warns of ShinyHunters’ Fresh Oracle PeopleSoft Campaign](https://www.securityweek.com/google-warns-of-shinyhunters-fresh-oracle-peoplesoft-campaign/) (SecurityWeek)
- [Citrix Confirms 2 NetScaler Zero-Days After Admins Pulled the Plug](https://www.securityweek.com/citrix-confirms-2-netscaler-zero-days-after-admins-pulled-the-plug/) (SecurityWeek)
- [Hackers exploit Citrix NetScaler zero-day to deploy web shells](https://www.bleepingcomputer.com/news/security/hackers-exploit-citrix-netscaler-zero-day-to-deploy-web-shells/) (Bleeping Computer)
- [CISA Says Attackers Are Exploiting Two Critical Citrix NetScaler Flaws Globally](https://thehackernews.com/2026/09/cisa-says-attackers-are-exploiting-two.html) (The Hacker News)

*Snapshot it, then patch it. Logs on a compromised box do not keep.*

## Related

- [Two Unpatched NetScaler RCE Zero-Days Under Active Exploitation](/field-notes/2026/09/27/field-note/)
- [NetScaler CVE-2026-88772 Exploited With Public Exploit Details](/field-notes/2026/09/30/field-note/)
- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*