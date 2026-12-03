---
layout: field_note
title: "Four Spy Groups Are Burning the Same BlueMoon Exploit Chain"
date: 2026-09-10
summary: "Cisco FMC CVE-2026-20079 and WatchGuard Firebox are under active exploitation, and four spy groups are burning the same Chrome/Windows BlueMoon exploit chain."
description: "Cisco FMC CVE-2026-20079 and WatchGuard Firebox are under active exploitation, and four spy groups are burning the same Chrome/Windows BlueMoon exploit chain."
---

## Today's Field Note
Two firewall management planes are on fire at once. Cisco confirmed CVE-2026-20079, a max-severity (CVSS 10.0) authentication bypass in Secure Firewall Management Center, is being actively exploited, while CISA reports ransomware crews have now folded the critical WatchGuard Firebox RCE into their operations. Both are the box that manages your other boxes, so a bypass here is a bypass everywhere downstream. Separately, THN documents BlueMoon, an undocumented Chrome and Windows exploit chain that four separate espionage clusters (starting with China-aligned APT31) were running within a single week, which tells you this kit leaked or was shared, not built four times over. Patch the perimeter management planes first, then get Chrome and Windows current.

## Today's Action
- Patch Cisco Secure FMC for CVE-2026-20079 now, and pull management interfaces off any internet-facing path.
- Apply the WatchGuard Firebox fix and hunt for ransomware precursors (new admin accounts, config exports) on any box that was exposed.
- Force current Chrome and September Windows updates across the fleet to close the BlueMoon chain, prioritizing internet-facing and high-value users.
- Review FMC and Firebox authentication logs for anomalous admin sessions and config changes going back several weeks.
- Treat both firewall admin planes as potentially already touched: rotate credentials and validate rule sets against a known-good baseline.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-20079**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-20079) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-20079)

## Sources

The reporting this post draws on:

- [Cisco confirms CVE-2026-20079 Secure FMC flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/cisco-confirms-cve-2026-20079-secure-fmc-flaw-exploited-in-attacks/) (Bleeping Computer)
- [Organizations Warned of Cisco Secure FMC Exploitation](https://www.securityweek.com/organizations-warned-of-cisco-secure-fmc-exploitation/) (SecurityWeek)
- [Cisco FMC Flaws Exploited to Steal Credentials and Deploy Qilin Ransomware](https://thehackernews.com/2026/09/cisco-fmc-flaws-exploited-to-steal.html) (The Hacker News)
- [CISA Flags Exploited Cisco, Citrix, Fortinet Flaws, Sets Sept. 12 Federal Patch Deadline](https://thehackernews.com/2026/09/cisa-flags-exploited-cisco-citrix.html) (The Hacker News)

*Your firewall guards the door. Who's guarding the firewall.*

## Related

- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [Russian Actor Used AI Agents to Compromise 395 Organizations](/field-notes/2026/09/11/field-note/)
- [Cisco FMC Static-Credential Zero-Day Lands in CISA KEV](/field-notes/2026/07/30/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*