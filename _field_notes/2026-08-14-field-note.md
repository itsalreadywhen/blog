---
layout: field_note
title: "vCenter CVE-2026-59310 Used for Reverse SSH Persistence"
date: 2026-08-14
summary: "Two active exploitation campaigns dominate today: VMware vCenter CVE-2026-59310 is being used for reverse SSH persistence, while an unpatched GeoServer SQLi zero-day is under attack."
description: "Two active exploitation campaigns dominate today: VMware vCenter CVE-2026-59310 is being used for reverse SSH persistence, while an unpatched GeoServer SQLi zero-day is under attack."
---

## Today's Field Note
Two things are being exploited in the wild right now, and both reward speed. CVE-2026-59310, a critical RCE in the VMware vCenter Syslog Server, is being hit in a global campaign that drops a reverse SSH tool for persistence, which means patching alone will not evict an attacker who already landed. Separately, an unpatched GeoServer zero-day (SQL injection leading to RCE) is under active exploitation with no fix yet, so anything internet-facing running it is a live target. Add the Akira affiliate trick of rebooting into Safe Mode with Networking to kill EDR before they act, and the theme of the day is simple: assume the patch is late and the persistence is already in place.

## Today's Action
- Patch VMware vCenter for CVE-2026-59310 now, then hunt for reverse SSH connections, new SSH keys, and unexpected outbound sessions from vCenter hosts. Patching is not enough if they are already in.
- Inventory internet-facing GeoServer instances, restrict access, and monitor for SQLi and RCE indicators until a vendor fix ships. Consider taking exposed instances offline.
- Configure EDR with tamper protection and Safe Mode monitoring, and alert on unexpected reboots into Safe Mode with Networking to counter the Akira technique.
- For orgs touched by RingCentral or ShipMonk/Trezor breaches: force credential resets where relevant and warn users to expect targeted phishing using leaked names, addresses, and phone numbers.
- Review third-party logistics and CRM vendors (Beacon's leaked AWS key came from public JS build artifacts) and scan your own build outputs for exposed secrets.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-59310**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-59310) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-59310)

## Sources

The reporting this post draws on:

- [Critical VMware vCenter RCE flaw exploited for reverse SSH access](https://www.bleepingcomputer.com/news/security/critical-vmware-vcenter-rce-flaw-exploited-for-reverse-ssh-access/) (Bleeping Computer)
- [Akira hackers disable EDR with Safe Mode, steal data but fail to encrypt](https://www.bleepingcomputer.com/news/security/akira-hackers-disable-edr-with-safe-mode-steal-data-but-fail-to-encrypt/) (Bleeping Computer)
- [Over 1,000 Charities Hit by Beacon CRM Data Breach](https://www.securityweek.com/over-1000-charities-hit-by-beacon-crm-data-breach/) (SecurityWeek)
- [14,000 Trezor Customers Impacted by Data Breach at ShipMonk](https://www.securityweek.com/14000-trezor-customers-impacted-by-data-breach-at-shipmonk/) (SecurityWeek)

*The patch is the start of the investigation, not the end of it.*

## Related

- [SIM Cards, Gym Bots, and a Polish Turbine That Stopped Turning](/2026/08/16/issue-009/)
- [vCenter and Cisco ASA Exploited as Patch Tuesday Fixes a Windows Zero-Day](/field-notes/2026/08/12/field-note/)
- [China-Nexus APT Drops Babuk-Derived Ransomware via vCenter](/field-notes/2026/08/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*