---
layout: field_note
title: "CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver"
date: 2026-11-21
summary: "CISA confirms active exploitation of VMware vCenter, Cisco Expressway, Apache Roller, and SAP NetWeaver flaws, with a China-nexus group tied to the vCenter zero-day."
description: "CISA confirms active exploitation of VMware vCenter, Cisco Expressway, Apache Roller, and SAP NetWeaver flaws, with a China-nexus group tied to the vCenter zero-day."
---

## Today's Field Note
CISA added four bugs to KEV on evidence of active exploitation: CVE-2026-129448 (Apache Roller deserialization, CVSS 9.8) plus flaws in Cisco Expressway, SAP NetWeaver, and Broadcom VMware vCenter. Dark Reading ties the vCenter zero-day to a China-nexus group tracked as "Armory Castle," which reportedly had its next exploit staged before the last patch cycle even closed. This is the familiar vCenter pattern: compromise the hypervisor management plane, and the attacker owns everything hosted beneath it, quietly. If your vCenter is internet-reachable or sitting on a flat management network, assume you are already in scope. The espionage angle means dwell time matters more than smash-and-grab noise, so absence of alerts is not reassurance.

## Today's Action
- Patch vCenter, Cisco Expressway, SAP NetWeaver, and Apache Roller now against the four KEV CVEs; prioritize vCenter and the 9.8 Roller deserialization bug.
- Pull vCenter off any internet-facing path and restrict management access to a jump host or dedicated admin VLAN.
- Hunt vCenter for unexpected SSO accounts, new SSH sessions, modified vpxd logs, and rogue scheduled tasks dating back to early September.
- Rotate vCenter and ESXi credentials and SSO service account secrets after confirming no active intrusion.
- Treat Armory Castle as a persistence-focused actor: review backups and snapshots for integrity before relying on them for recovery.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-129448**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-129448) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-129448)

## Sources

The reporting this post draws on:

- [Hackers Exploit Critical VMware, Cisco, and Apache Flaws as Espionage Attacks Emerge](https://thehackernews.com/2026/11/hackers-exploit-critical-vmware-cisco.html) (The Hacker News)
- [China's 'Armory Castle' Lays Siege to VMware vCenter Zero-Day](https://www.darkreading.com/cyberattacks-data-breaches/china-armory-castle-vmware-vcenter-zero-day) (Dark Reading)
- [China-Linked Hackers Exploit Critical VMware vCenter Zero-Day to Gain Admin Access and Steal Data](https://thehackernews.com/2026/11/china-linked-hackers-exploit-critical.html) (The Hacker News)
- [CISA Adds Four Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/20/cisa-adds-four-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*Patch the hypervisor or hand someone the keys to every VM you own.*

## Related

- [Armory Castle Exploited a vCenter Zero-Day Since September](/field-notes/2026/11/20/field-note/)
- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)
- [China-Nexus APT Drops Babuk-Derived Ransomware via vCenter](/field-notes/2026/08/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*