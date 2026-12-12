---
layout: field_note
title: "Cisco SD-WAN Manager Zero-Day Lands in KEV in a Rough Day for Edge Gear"
date: 2026-10-01
summary: "Cisco Catalyst SD-WAN Manager zero-day (CVE-2026-76504) is under active exploitation and now in CISA KEV, while Citrix NetScaler post-exploitation activity and a MikroTik RouterOS pre-auth RCE round out a rough day for edge gear."
description: "Cisco Catalyst SD-WAN Manager zero-day (CVE-2026-76504) is under active exploitation and now in CISA KEV, while Citrix NetScaler post-exploitation activity and a MikroTik RouterOS pre-auth RCE round out a rough day for edge gear."
---

## Today's Field Note
Your network edge is the problem again. Cisco confirmed active exploitation of CVE-2026-76504, a CVSS 9.8 auth bypass in Catalyst SD-WAN Manager that hands an unauthenticated remote attacker the admin API, and CISA has already dropped it into KEV. No workaround exists, so patch, and keep the Manager off the internet until you have. Meanwhile LevelBlue's THOR team is tracking Citrix NetScaler post-exploitation (web shells creating superusers and hiding behind CSS-like URLs), and CISA is warning on a critical pre-auth RCE in MikroTik RouterOS. Three separate pieces of internet-facing infrastructure, all reachable, all being poked at right now.

## Today's Action
- Patch Cisco Catalyst SD-WAN Manager immediately for CVE-2026-76504. There is no workaround, so treat this as an emergency change.
- Audit SD-WAN Manager admin accounts and API logs for unauthorized access predating the patch. Assume compromise if it was exposed.
- Hunt your NetScaler boxes for new superuser accounts and web shells mapped to CSS-like URL paths, per LevelBlue's THOR findings.
- Apply the MikroTik RouterOS fix and pull management interfaces off the public internet.
- Rotate credentials and session tokens on any of these appliances that faced the internet unpatched.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-76504**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-76504) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-76504)

## Sources

The reporting this post draws on:

- [CISA Adds Exploited Cisco Catalyst SD-WAN Manager Auth Bypass to KEV](https://thehackernews.com/2026/10/cisa-adds-exploited-cisco-catalyst-sd.html) (The Hacker News)
- [Cisco Warns of Attackers Exploiting Critical Authentication Bypass in SD-WAN Manager](https://thehackernews.com/2026/09/cisco-warns-of-attackers-exploiting.html) (The Hacker News)
- [Citrix NetScaler Post-Exploitation Payload Creates Superuser, Maps Web Shell to CSS-Like URLs](https://thehackernews.com/2026/10/citrix-netscaler-post-exploitation.html) (The Hacker News)
- [Cisco warns of new SD-WAN zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/cisco-warns-of-new-sd-wan-authentication-bypass-zero-day-exploited-in-attacks/) (Bleeping Computer)

*Patch the edge or someone else administers it for you.*

## Related

- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)
- [MikroTrick Chain and Check Point VPN Flaw Under Active Exploitation](/field-notes/2026/09/24/field-note/)
- [Second Cisco ASA/FTD VPN Zero-Day Under Active Exploitation](/field-notes/2026/10/29/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*