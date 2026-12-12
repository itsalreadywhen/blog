---
layout: field_note
title: "MikroTrick Chain and Check Point VPN Flaw Under Active Exploitation"
date: 2026-09-24
summary: "WordPress CVE-2026-87902, Check Point VPN CVE-2026-85102, and MikroTik's MikroTrick chain are all under active exploitation with unauthenticated RCE."
description: "WordPress CVE-2026-87902, Check Point VPN CVE-2026-85102, and MikroTik's MikroTrick chain are all under active exploitation with unauthenticated RCE."
---

## Today's Field Note
Three unauthenticated RCE stories collided today, and all three are already being worked. WordPress CVE-2026-87902 (CVSS 9.2, path traversal to RCE) went from disclosure to mass exploitation in hours, with attackers now writing shell-execution files to disk. Check Point confirmed active exploitation of CVE-2026-85102, a pre-auth RCE in the Security Gateway VPN certificate handler, which means the box guarding your perimeter is the way in. And CERT Polska's MikroTrick chain (CVE-2026-67279 plus CVE-2026-86060) gives full admin over internet-exposed RouterOS boxes with no password, no key, and logs going back weeks, so assume the routers were owned before you read this. Edge and web infrastructure is the target set right now, not the endpoint.

## Today's Action
- Patch WordPress against CVE-2026-87902 immediately, then hunt for newly written .php files in template and upload paths and check web logs for path-traversal include attempts.
- Apply Check Point's fix for CVE-2026-85102 on Security Gateway; if you cannot patch now, restrict VPN certificate-handling exposure and review authentication logs for anomalies.
- Update MikroTik RouterOS to close CVE-2026-67279 and CVE-2026-86060, disable internet-facing SSH, and treat any exposed router as compromised: rotate credentials and inspect scripts, scheduler, and firewall rules.
- Cross-check all three against CISA KEV and prioritize any internet-exposed instances over internal ones today.
- Pull external attack-surface data and confirm you actually know every WordPress site, VPN gateway, and MikroTik device facing the internet.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-67279**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-67279) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-67279)
- **CVE-2026-85102**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85102) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85102)
- **CVE-2026-86060**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-86060) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-86060)
- **CVE-2026-87902**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-87902) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-87902)

## Sources

The reporting this post draws on:

- [MikroTrick Chain Let Attackers Take Over MikroTik Routers Without a Password or SSH Key](https://thehackernews.com/2026/09/mikrotrick-chain-let-attackers-take.html) (The Hacker News)
- [Check Point warns of hackers exploiting Security Gateway VPN RCE flaw](https://www.bleepingcomputer.com/news/security/check-point-warns-of-hackers-exploiting-security-gateway-vpn-rce-flaw/) (Bleeping Computer)
- [Attackers Exploit WordPress CVE-2026-87902 Within Hours of Disclosure](https://thehackernews.com/2026/09/attackers-exploit-wordpress-cve-2026.html) (The Hacker News)
- [Critical WordPress Vulnerability Exploited Immediately After Disclosure](https://www.securityweek.com/critical-wordpress-vulnerability-exploited-immediately-after-disclosure/) (SecurityWeek)

*The perimeter was never a wall. It was a door with your name on the lock.*

## Related

- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)
- [Dutch NCSC Warns of Imminent Attacks on Check Point VPN Bugs](/field-notes/2026/09/13/field-note/)
- [Cisco SD-WAN Manager Zero-Day Lands in KEV in a Rough Day for Edge Gear](/field-notes/2026/10/01/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*