---
layout: field_note
title: "Cisco Patches an Exploited Max-Severity ISE Auth-Bypass Zero-Day"
date: 2026-09-17
summary: "Cisco patches an actively exploited max-severity ISE auth-bypass zero-day while a hard-coded credential flaw in Issabel PBX (CVE-2026-89026) is under attack."
description: "Cisco patches an actively exploited max-severity ISE auth-bypass zero-day while a hard-coded credential flaw in Issabel PBX (CVE-2026-89026) is under attack."
---

## Today's Field Note

Two unauthenticated remote flaws are live in the wild today, and neither waits for your change window. Cisco shipped an emergency patch for a maximum-severity Identity Services Engine zero-day that lets remote attackers bypass authentication with crafted requests. ISE sits at the center of network access control, so a bypass there is a foothold into everything downstream. Separately, The Hacker News reports active exploitation of CVE-2026-89026 (CVSS 9.8), a hard-coded credential in the Issabel PBX framework that hands attackers unauthenticated OS command execution. VoIP boxes rarely get patched on time, which is exactly why they get owned.

## Today's Action

- Patch Cisco ISE immediately using the emergency fixed release. Do not wait for a maintenance window on an auth-bypass with confirmed exploitation.
- Pull ISE admin and API logs and hunt for anomalous or unauthenticated requests, then rotate any credentials or certs that touched the box.
- Inventory Issabel and any exposed PBX or unified comms frameworks. Get them off the public internet or behind a VPN today.
- Patch or isolate Issabel against CVE-2026-89026, and review outbound connections and shell activity from those hosts for signs of command execution.
- Confirm ISE and PBX management interfaces are not internet-facing, and restrict them to a management VLAN.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-89026**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-89026) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-89026)

## Sources

The reporting this post draws on:

- [Attackers Exploit Issabel Framework Flaw Enabling Unauthenticated OS Command Execution](https://thehackernews.com/2026/09/attackers-exploit-issabel-framework.html) (The Hacker News)
- [Cisco Zero-Day Highlights API Endpoint Authentication Issues](https://www.darkreading.com/vulnerabilities-threats/cisco-zero-day-api-endpoint-authentication-issues) (Dark Reading)
- [Cisco warns of max severity ISE zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/cisco-warns-of-identity-service-engine-zero-day-exploited-in-attacks/) (Bleeping Computer)

*Two RCEs before lunch. It's already when.*

## Related

- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)
- [Cisco ISE Zero-Day Scores a Perfect 10 as Orkes Conductor Is Exploited](/field-notes/2026/09/19/field-note/)
- [Privileged Access Management Beyond the Vault](/rtfm/2026/10/28/privileged-access-management-beyond-the-vault/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*