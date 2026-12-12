---
layout: field_note
title: "Armory Castle Exploited a vCenter Zero-Day Since September"
date: 2026-11-20
summary: "China-linked Armory Castle exploited VMware vCenter CVE-2026-123890 as a zero-day since September, F5 shipped emergency BIG-IP RCE patches, and researchers chained critical NGINX 'nginx2root' bugs to root."
description: "China-linked Armory Castle exploited VMware vCenter CVE-2026-123890 as a zero-day since September, F5 shipped emergency BIG-IP RCE patches, and researchers chained critical NGINX 'nginx2root' bugs to root."
---

## Today's Field Note
The big one is VMware vCenter. CVE-2026-123890 (CVSS 9.8) is an auth bypass in the Directory Service that Google attributes to Armory Castle (formerly UNC5221), who have been quietly riding it as a zero-day since early September 2026. vCenter is the keys to the whole virtual estate, so "unauthorized admin access" means ESXi hosts, snapshots, and every VM you run. Broadcom has patches out and lists no workaround, which means patching is the plan. Alongside it, F5 pushed emergency fixes for five critical BIG-IP RCE/DoS flaws, and researchers demonstrated a chained "nginx2root" exploit (two critical NGINX bugs plus a Linux kernel bug) that lands unauthenticated remote code execution and escalates to root.

## Today's Action
- Patch VMware vCenter to Broadcom's fixed branch today. There is no workaround, so treat internet-facing or broadly reachable vCenter as compromised until proven otherwise.
- Hunt vCenter for signs of exploitation back to early September: anomalous admin logins, new accounts, and unexpected vpxd/Directory Service activity tied to Armory Castle (UNC5221) TTPs.
- Apply F5's emergency BIG-IP updates for the five critical flaws and restrict management interface access to a trusted network only.
- Inventory NGINX builds and patch against the nginx2root pair; PoC code for the NGINX bug is public and a chain to root has been demonstrated, so prioritize external-facing servers.
- Isolate management planes (vCenter, BIG-IP, NGINX admin) from general network reachability and confirm MFA on all admin paths.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-123890**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123890) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123890)

## Sources

The reporting this post draws on:

- [China-Linked Hackers Exploit Critical VMware vCenter Zero-Day to Gain Admin Access and Steal Data](https://thehackernews.com/2026/11/china-linked-hackers-exploit-critical.html) (The Hacker News)
- [China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day) (Dark Reading)
- [VMware patches vCenter zero-day exploited in attacks since September](https://www.bleepingcomputer.com/news/security/vmware-patches-vcenter-zero-day-exploited-in-attacks-since-september/) (Bleeping Computer)
- [CISA Adds Four Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/20/cisa-adds-four-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*Armory Castle had this one since September. You get it today.*

## Related

- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)
- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)
- [Armory Castle Exploited a BeyondTrust Zero-Day Since August](/field-notes/2026/10/16/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*