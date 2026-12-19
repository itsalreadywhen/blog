---
layout: field_note
title: "Tailscale Patches Wormable Root-Access SSH Flaws"
date: 2026-10-28
summary: "CISA confirms active exploitation of the Node2Shell Brotli flaw and Adobe Commerce PolyShell bugs, while Tailscale patches wormable root-access SSH flaws disclosed before a fix existed."
description: "CISA confirms active exploitation of the Node2Shell Brotli flaw and Adobe Commerce PolyShell bugs, while Tailscale patches wormable root-access SSH flaws disclosed before a fix existed."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first gave the wrong CVE for the Adobe Commerce flaw. It is CVE-2026-48356.*

## Today's Field Note
Three things are live and worth your afternoon. CISA added the Brotli "Node2Shell" flaw (CVE-2026-111497, also tracked as Broccoli2Shell and HTTP2Shell) to KEV, and honeypots are already logging hits, including one actor fumbling a broken exploit. Alongside it, CVE-2026-48356 in Adobe Commerce/Magento is behind the "PolyShell" campaign that has already breached hundreds of stores, so this is confirmed impact, not probing. Separately, Tailscale shipped 1.104.4 after someone dropped the "Tailworm" SSH flaws over the weekend before any patch existed; a compromised node can abuse the root-privileged Tailscale daemon to reach files and services on other machines. The uncoordinated disclosure means attackers and defenders got the details at the same moment, which is never the fair fight you want.

## Today's Action
- Patch Tailscale to 1.104.4 now on every node running Tailscale SSH, and audit SSH ACLs for over-broad node access.
- Inventory anything decoding Brotli (reverse proxies, Node services, HTTP/2 stacks) and apply vendor fixes for the Node2Shell flaw; treat KEV timelines as the deadline.
- Patch Adobe Commerce/Magento for CVE-2026-48356 immediately, then hunt for PolyShell web shells and unexpected admin accounts given hundreds of confirmed breaches.
- Pull honeypot and WAF logs for Brotli and Magento exploit patterns over the last week; assume probing predates the KEV listing.
- Patch Oracle EBS (CVE-2026-101767) this week, while it is still at the "probing" stage. PeopleSoft (CVE-2026-35273) is past that: ShinyHunters has exploited it since May, so if you missed the June fix, patch and assume compromise.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-48356**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48356) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48356)
- **CVE-2026-101767**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-101767) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-101767)
- **CVE-2026-111497**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111497) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111497)
- **CVE-2026-35273**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-35273) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-35273)

## Sources

The reporting this post draws on:

- [Adobe Commerce PolyShell Attacks Breach Hundreds of Stores as Brotli Exploit Traffic Emerges](https://thehackernews.com/2026/10/adobe-commerce-polyshell-attacks-breach.html) (The Hacker News)
- [ShinyHunters-Exploited Oracle PeopleSoft Zero-Day Turns Out to Be Three Chained Flaws](https://thehackernews.com/2026/10/shinyhunters-exploited-oracle.html) (The Hacker News)
- [Hackers Start Probing Fresh Oracle EBS Vulnerability](https://www.securityweek.com/hackers-start-probing-fresh-oracle-ebs-vulnerability/) (SecurityWeek)
- [Hackers Target Critical Oracle E-Business Suite RCE Flaw Days After Security Patch](https://thehackernews.com/2026/10/hackers-target-critical-oracle-e.html) (The Hacker News)

*You didn't get a head start on this one. Move like it.*

## Related

- [Brotli Bug Forces Emergency Patches Across PHP, Node.js and .NET](/field-notes/2026/10/27/field-note/)
- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)
- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*