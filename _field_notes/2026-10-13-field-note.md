---
layout: field_note
title: "Real-World Attack Hits Danfoss Refrigeration Controllers"
date: 2026-10-13
summary: "GitLab's CVSS 10.0 unauth RCE, an actively exploited SonicWall SMA 1000 SSRF, and a real-world Danfoss refrigeration controller attack lead today's signal."
description: "GitLab's CVSS 10.0 unauth RCE, an actively exploited SonicWall SMA 1000 SSRF, and a real-world Danfoss refrigeration controller attack lead today's signal."
---

## Today's Field Note

Two patch-now items and one reminder that OT is not hypothetical. GitLab shipped fixes for a CVSS 10.0 flaw in CE and EE allowing an unauthenticated user to run arbitrary code via a crafted regex in CI/CD processing, which is as bad as it reads for anyone self-hosting. Meanwhile a maximum-severity SSRF in SonicWall SMA 1000 appliances is under active attack, putting internet-facing SonicWall edge gear back in the familiar crosshairs. And attackers reached into Danfoss refrigeration controllers at hundreds of French supermarkets (nobody has said how they got in) and warmed the units, and some stores had to dump the stock. The through-line: your attack surface includes the vendor's remote management path and your source-control server as much as the firewall.

## Today's Action

- Patch self-hosted GitLab immediately to the fixed CE/EE releases; if you cannot, restrict CI/CD exposure and audit pipeline logs for anomalous regex-triggered jobs.
- Treat SonicWall SMA 1000 as compromised until proven otherwise: apply SonicWall's fix, review access logs for SSRF-style internal requests, and rotate credentials behind the appliance.
- Disconnect Danfoss AK-SM and AK-SC controllers or filter access to them, as CERT-FR advises. Then inventory every device reachable through third-party remote maintenance (BMS, HVAC) and confirm who holds that access, with MFA and IP allowlisting on those paths.
- Verify Progress MarkLogic Server is on 11.3.7 or 12.1.0 and review delegated management role assignments for privilege-escalation paths (five of the 31 flaws are critical, and two let a delegated manager take admin control).
- Pull edge-appliance and source-control systems into your "assume active exploitation" monitoring tier for the week, not the monthly review.

## Sources

The reporting this post draws on:

- [Maximum-Severity SSRF Flaw in SonicWall SMA Devices Under Attack](https://www.darkreading.com/vulnerabilities-threats/max-severity-ssrf-flaw-sonicwall-sma-devices-under-attack) (Dark Reading)
- [Attackers Heat French Supermarket Fridges Up to 50°C by Hijacking Danfoss Controllers](https://thehackernews.com/2026/10/attackers-heat-french-supermarket.html) (The Hacker News)
- [GitLab Patches CVSS 10.0 Flaw That Could Let Unauthenticated Users Run Server Code](https://thehackernews.com/2026/10/gitlab-patches-cvss-100-flaw-that-could.html) (The Hacker News)
- [Critical SonicWall SMA 1000 Flaw Targeted in 135 Exploitation Attempts After Patch](https://thehackernews.com/2026/10/critical-sonicwall-sma-1000-flaw.html) (The Hacker News)

*It was already when you read the changelog.*

## Related

- [CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day](/field-notes/2026/09/03/field-note/)
- [Bricksforge and SonicWall Max-Severity Flaws Exploited Within Days](/field-notes/2026/10/12/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*