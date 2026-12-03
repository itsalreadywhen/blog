---
layout: field_note
title: "Cisco ISE Zero-Day Scores a Perfect 10 as Orkes Conductor Is Exploited"
date: 2026-09-19
summary: "Cisco ISE hits a perfect 10 auth bypass zero-day, Orkes Conductor has a pre-auth RCE under active exploitation, and CISA adds three Linux kernel flaws to KEV with public exploits floating around."
description: "Cisco ISE hits a perfect 10 auth bypass zero-day, Orkes Conductor has a pre-auth RCE under active exploitation, and CISA adds three Linux kernel flaws to KEV with public exploits floating around."
---

## Today's Field Note
Three things demand attention before you close the laptop today. Cisco ISE is carrying CVE-2026-76460, an authentication bypass that scored a full 10.0, which means anyone reaching the API endpoint can walk in without credentials. Orkes Conductor (versions 3.21.21 before 3.30.2) has CVE-2026-58138, an unauthenticated RCE that Fortinet confirms is already being exploited in the wild. And CISA added three Linux kernel flaws to KEV, including CVE-2025-39682 in the TLS receive path, right as a researcher dropped working local-root exploit code for four kernel bugs. None of these is theoretical, and ISE plus Conductor are exactly the kind of infrastructure that quietly holds the keys to everything else.

## Today's Action
- Patch Cisco ISE immediately for CVE-2026-76460 and confirm its API endpoints are not exposed to untrusted networks.
- Upgrade Orkes Conductor to 3.30.2 or later, and hunt for signs of exploitation given confirmed in-the-wild activity.
- Cross-check your Linux fleet against the three KEV kernel CVEs (starting with CVE-2025-39682) and prioritize internet-facing and multi-user hosts.
- Treat the public local-root exploit code as live: patch kernels now, do not assume "local only" buys you time.
- Review ISE and Conductor access logs for anomalous authentication or job activity over the past week.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2025-39682**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2025-39682) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2025-39682)
- **CVE-2026-58138**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-58138) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-58138)
- **CVE-2026-76460**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-76460) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-76460)

## Sources

The reporting this post draws on:

- [Critical Pre-Auth RCE in Orkes Conductor Workflow Platform Exploited in the Wild](https://thehackernews.com/2026/09/critical-pre-auth-rce-in-orkes.html) (The Hacker News)
- [Critical Orkes Conductor Vulnerability Exploited in Attacks](https://www.securityweek.com/critical-orkes-conductor-vulnerability-exploited-in-attacks/) (SecurityWeek)
- [Cisco Zero-Day Highlights API Endpoint Authentication Issues](https://www.darkreading.com/vulnerabilities-threats/cisco-zero-day-api-endpoint-authentication-issues) (Dark Reading)
- [CISA Flags Three Linux Kernel Vulnerabilities Exploited in the Wild](https://thehackernews.com/2026/09/cisa-flags-three-linux-kernel.html) (The Hacker News)

*File it under "already happened," because it probably has.*

## Related

- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)
- [Brevo Supply-Chain Compromise Pushes ClickFix to 100,000 Sites](/field-notes/2026/09/18/field-note/)
- [Cisco Patches an Exploited Max-Severity ISE Auth-Bypass Zero-Day](/field-notes/2026/09/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*