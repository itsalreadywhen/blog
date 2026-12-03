---
layout: field_note
title: "vCenter and Cisco ASA Exploited as Patch Tuesday Fixes a Windows Zero-Day"
date: 2026-08-12
summary: "Active exploitation of VMware vCenter (CVE-2026-59310) and Cisco ASA/FTD (CVE-2026-20349), plus a Windows afd.sys zero-day (CVE-2026-68820) in this month's Patch Tuesday."
description: "Active exploitation of VMware vCenter (CVE-2026-59310) and Cisco ASA/FTD (CVE-2026-20349), plus a Windows afd.sys zero-day (CVE-2026-68820) in this month's Patch Tuesday."
---

## Today's Field Note
Two edge-facing bugs are already being turned against people, and both sit in the boxes you use to keep others out. QUIRSO reports active exploitation of CVE-2026-59310, the 9.8 directory-traversal RCE in Broadcom VMware vCenter, giving attackers persistent remote access to the thing that controls your entire virtual estate. Cisco confirms CVE-2026-20349 in ASA and FTD is being used in the wild to crash firewalls remotely without authentication, so treat it as a live availability threat, not a theoretical one. Meanwhile Microsoft's August load buries one that matters: CVE-2026-68820, a use-after-free in afd.sys already exploited for SYSTEM. Ignore the 400-CVE headline and patch the three things attackers are actually touching.

## Today's Action
- Patch VMware vCenter for CVE-2026-59310 now, then hunt for traversal-based access and unexpected persistence, since exploitation predates your patch window.
- Apply Cisco's ASA and FTD fix for CVE-2026-20349; if you cannot patch immediately, watch for repeated device crashes and restrict HTTP-facing management exposure.
- Deploy August's Windows updates prioritizing CVE-2026-68820 (afd.sys) on internet-adjacent and high-value hosts first.
- Segregate and monitor vCenter and firewall management interfaces so they are not reachable from general network space or the internet.
- Note the ShieldBreak PoC (CVE-2026-50656 bypass) and SharePoint CVE-2026-55040; confirm your Defender and SharePoint builds are current before those move from PoC to payload.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-20349**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-20349) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-20349)
- **CVE-2026-50656**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-50656) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-50656)
- **CVE-2026-55040**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-55040) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-55040)
- **CVE-2026-59310**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-59310) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-59310)
- **CVE-2026-68820**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-68820) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-68820)

## Sources

The reporting this post draws on:

- [ShieldBreak Zero-Day PoC Claims Microsoft Defender Patch Bypass With SYSTEM Access](https://thehackernews.com/2026/08/shieldbreak-zero-day-poc-claims.html) (The Hacker News)
- [Cisco ASA and FTD Flaw Exploited in the Wild Can Trigger Remote DoS](https://thehackernews.com/2026/08/cisco-asa-and-ftd-flaw-exploited-in.html) (The Hacker News)
- [Attackers Exploit SharePoint Authentication Bypass After Public PoC Release](https://thehackernews.com/2026/08/attackers-exploit-sharepoint.html) (The Hacker News)
- [Critical VMware vCenter RCE flaw exploited for reverse SSH access](https://www.bleepingcomputer.com/news/security/critical-vmware-vcenter-rce-flaw-exploited-for-reverse-ssh-access/) (Bleeping Computer)

*Patch the three they're touching, not the four hundred they're not.*

## Related

- [SIM Cards, Gym Bots, and a Polish Turbine That Stopped Turning](/2026/08/16/issue-009/)
- [Lazarus Burns a Windows Zero-Day Against Defense Firms](/field-notes/2026/08/13/field-note/)
- [Second Cisco ASA/FTD VPN Zero-Day Under Active Exploitation](/field-notes/2026/10/29/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*