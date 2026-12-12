---
layout: field_note
title: "PAN-OS and Cisco Email Gateway Flaws Both Confirmed Exploited"
date: 2026-10-15
summary: "Two actively exploited edge-device flaws are confirmed the same day: PAN-OS management interface RCE (CVE-2026-0322) and a Cisco Secure Email Gateway root-RCE, both with vendor-confirmed in-the-wild abuse."
description: "Two actively exploited edge-device flaws are confirmed the same day: PAN-OS management interface RCE (CVE-2026-0322) and a Cisco Secure Email Gateway root-RCE, both with vendor-confirmed in-the-wild abuse."
---

## Today's Field Note
Two internet-facing appliances, two exploited flaws, one bad Wednesday. Palo Alto Networks confirmed limited exploitation of CVE-2026-0322 (CVSS 8.6), an RCE in the PAN-OS management interface that needs a valid login and then gives root, and has published IoCs. In parallel, Cisco warns that attackers are hitting its Secure Email Gateway with an unauthenticated flaw that writes files to the OS and runs commands as root, no login required, just a crafted attachment through the mail pipe. These are the devices sitting at your perimeter deciding what gets in, which is exactly why they get hit first and why "patch next cycle" is the wrong answer. If your firewall management plane or your SEG is reachable, assume someone is already knocking.

## Today's Action
- Patch PAN-OS for CVE-2026-0322 now; until then, restrict the management interface to a jump host or internal-only and pull it off the internet entirely.
- Apply Cisco's Secure Email Gateway fix for CVE-2026-76519 immediately (15.5.5-014 or 16.5.0-780, available since September 14) and hunt for unexpected files, cron jobs, or processes running as root on the appliance.
- Run Palo Alto's published IoCs against firewall logs and check for anomalous admin sessions or config changes on the management plane.
- On the SEG, inspect recent inbound mail with crafted attachments and review web/app logs for write activity preceding the patch.
- Confirm no management or admin interfaces (PAN-OS, Cisco SEG, or otherwise) are exposed externally; close what is.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-76519**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-76519) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-76519)
- **CVE-2026-0322**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-0322) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-0322)

## Sources

The reporting this post draws on:

- [Palo Alto Networks Patches PAN-OS Authenticated RCE Flaw Amid Active Exploitation](https://thehackernews.com/2026/10/palo-alto-networks-patches-pan-os.html) (The Hacker News)
- [Palo Alto Networks warns of PAN-OS RCE flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/palo-alto-networks-warns-of-pan-os-rce-flaw-exploited-in-attacks/) (Bleeping Computer)
- [Palo Alto Networks Patches PAN-OS Zero-Day Exploited for Remote Code Execution](https://www.securityweek.com/palo-alto-networks-patches-pan-os-zero-day-exploited-for-remote-code-execution/) (SecurityWeek)
- [Cisco Warns of Exploited Secure Email Gateway Vulnerability](https://www.securityweek.com/cisco-warns-of-exploited-secure-email-gateway-vulnerability/) (SecurityWeek)

*Your perimeter box is someone else's entry point. Patch like you believe that.*

## Related

- [Drupal RCE Lands in KEV With a Three-Day Patch Deadline](/field-notes/2026/11/25/field-note/)
- [Second Cisco ASA/FTD VPN Zero-Day Under Active Exploitation](/field-notes/2026/10/29/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*