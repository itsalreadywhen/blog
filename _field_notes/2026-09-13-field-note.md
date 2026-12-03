---
layout: field_note
title: "Dutch NCSC Warns of Imminent Attacks on Check Point VPN Bugs"
date: 2026-09-13
summary: "CISA flags five actively exploited flaws in Artifactory, ScreenConnect, and RouterOS, while the Dutch NCSC warns of imminent exploitation against two critical Check Point VPN bugs."
description: "CISA flags five actively exploited flaws in Artifactory, ScreenConnect, and RouterOS, while the Dutch NCSC warns of imminent exploitation against two critical Check Point VPN bugs."
---

## Today's Field Note
Two things demand attention before the coffee cools. CISA added five bugs to KEV under confirmed active exploitation, spanning JFrog Artifactory, ConnectWise ScreenConnect, and MikroTik RouterOS (starting with CVE-2026-42016, an authorization bypass). ScreenConnect and RouterOS are perennial favorites for initial access and persistence, so treat those as live intrusions in progress until proven otherwise. Separately, the Dutch NCSC says exploitation of two critical Check Point VPN flaws, CVE-2026-85102 and CVE-2026-85103, is imminent, which in NCSC-speak means someone already has working exploit code and the clock is public. Internet-facing gateways and remote-access tooling are the theme today, and none of these wait for your change-management window.

## Today's Action
- Patch Check Point VPN gateways for CVE-2026-85102 and CVE-2026-85103 now, or restrict management and VPN portals to known IPs if you cannot patch immediately.
- Update ConnectWise ScreenConnect and MikroTik RouterOS to fixed versions; both appear in the new KEV additions with active exploitation.
- Patch JFrog Artifactory for CVE-2026-42016 and audit for unauthorized package pulls or pushes that predate the fix.
- Hunt for compromise on all four products: review ScreenConnect access logs, RouterOS scheduler and user accounts, and VPN auth logs for anomalous sessions before you patched.
- Pull any exposed management interfaces for these devices off the public internet as a standing rule, not a one-off.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-42016**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-42016) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-42016)
- **CVE-2026-85102**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85102) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85102)
- **CVE-2026-85103**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85103) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85103)

## Sources

The reporting this post draws on:

- [Dutch NCSC: Critical Check Point VPN flaws exploitation is imminent](https://www.bleepingcomputer.com/news/security/dutch-ncsc-critical-check-point-vpn-flaws-exploitation-is-imminent/) (Bleeping Computer)
- [CISA Adds 5 Actively Exploited Artifactory, ScreenConnect, and RouterOS Flaws to KEV](https://thehackernews.com/2026/09/cisa-adds-5-actively-exploited.html) (The Hacker News)
- [Three JFrog Artifactory Flaws Exploited for Backdoor Deployment](https://www.securityweek.com/three-jfrog-artifactory-flaws-exploited-for-backdoor-deployment/) (SecurityWeek)
- [ConnectWise Patches ScreenConnect Vulnerability Exploited in Worm-Like Attacks](https://www.securityweek.com/connectwise-patches-screenconnect-vulnerability-exploited-in-worm-like-attacks/) (SecurityWeek)

*The exploits shipped before your ticket did.*

## Related

- [N-central, RouterOS and ScreenConnect All Under Active Attack](/field-notes/2026/09/07/field-note/)
- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [MikroTrick Chain and Check Point VPN Flaw Under Active Exploitation](/field-notes/2026/09/24/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*