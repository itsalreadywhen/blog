---
layout: field_note
title: "NemesIIS Worm Hunts Unpatched Microsoft IIS Servers on Its Own"
date: 2026-12-15
summary: "A self-spreading worm and an AI-driven campaign are exploiting the critical ASP.NET flaw NemesIIS (CVE-2026-142748) against IIS servers, including US government agencies, while a critical Vite RCE was exploited before its CVE was published."
description: "A self-spreading worm and an AI-driven campaign are exploiting the critical ASP.NET flaw NemesIIS (CVE-2026-142748) against IIS servers, including US government agencies, while a critical Vite RCE was exploited before its CVE was published."
---

## Today's Field Note
Microsoft's newly patched ASP.NET flaw CVE-2026-142748 (NemesIIS, CVSS 9.8, unauthenticated RCE) now has a worm attached. ESET reports that "NemesIIS Autohunt" discovers vulnerable IIS servers, exploits them and moves on to the next target. At least one other campaign has hit US government agencies using the Artex penetration-testing framework, one of several groups working this bug in recent days. Elsewhere, Vite's CVE-2026-140097, an unauthenticated RCE in network-exposed dev servers, was exploited before the CVE was even published, though patches had shipped November 9. If you run IIS or ship frontend tooling, start your remediation work today.

## Today's Action
- Install the December 8 .NET Framework and December 10 emergency IIS updates on every IIS/ASP.NET host, internet-facing first, then reboot. Builds are in Microsoft's Security Update Guide. Can't patch yet? Restrict external access and add WAF rules.
- Treat any IIS server that sat exposed and unpatched as possibly compromised. Hunt for new web shells in web roots, unexpected child processes of `w3wp.exe`, and new local accounts such as `nmsadm` or scheduled tasks. Rotate ASP.NET machine keys; patching won't evict an attacker holding them.
- Alert on IIS servers that start scanning or connecting to other hosts on 80/443. A web server suddenly sweeping whole /16 blocks is how this worm looks on the wire.
- Inventory every Vite dev server exposed to the network, including via `0.0.0.0`, reverse proxies or port forwards. Upgrade to the fixed release in Vite's advisory for CVE-2026-140097, and vite-plus to 1.5.1.
- Review those hosts' logs back to November 9, since exploitation followed within weeks. Rotate API keys and cloud credentials stored there.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-140097**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-140097) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-140097)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)

## Sources

The reporting this post draws on:

- [Self-Spreading Worm Exploits Critical ASP.NET RCE Flaw to Infect Microsoft IIS Servers](https://thehackernews.com/2026/12/self-spreading-worm-exploits-critical.html) (The Hacker News)
- [Hackers automate NemesIIS exploitation with self-spreading malware](https://www.bleepingcomputer.com/news/security/hackers-automate-nemesiis-exploitation-with-self-spreading-malware/) (Bleeping Computer)
- [US Government Agencies Hit by AI-Driven NemesIIS Attacks](https://www.darkreading.com/cyberattacks-data-breaches/us-government-agencies-hit-nemesiis-attacks) (Dark Reading)
- [Critical Vite Vulnerability Exploited Before CVE Publication](https://www.securityweek.com/critical-vite-vulnerability-exploited-before-cve-publication/) (SecurityWeek)

*The worm does not wait for your change window.*

## Related

- [NemesIIS Attacks Pass 3,200 Servers as Attackers Hunt ASP.NET Keys](/field-notes/2026/12/12/field-note/)
- [NemesIIS Flaw Exploited Against US Government Servers and Etherscan](/field-notes/2026/12/14/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*