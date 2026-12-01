---
layout: field_note
title: "NFS2ROOT Gives Remote Root on Linux as Drupal and Cacti Burn"
date: 2026-11-27
summary: "Drupal and Cacti RCE flaws are under active exploitation or have public PoCs, and NFS2ROOT (CVE-2026-99362) gives remote root on Linux."
description: "Drupal and Cacti RCE flaws are under active exploitation or have public PoCs, and NFS2ROOT (CVE-2026-99362) gives remote root on Linux."
---

## Today's Field Note
Three stack-level problems landed at once. Drupal's security team confirms a second critical access-bypass flaw is being exploited in the wild to hijack unpatched sites, so this is not theoretical and your public CMS footprint is the target. Cacti has an unauthenticated zero-day (tracked publicly as 4HTTP2SHELL / 4HTTP2ROOT, no CVE yet) that goes from a fresh HTTP session to RCE in four requests via guest access, with a working PoC already circulating. And CVE-2026-99362, dubbed NFS2ROOT, is a 12-year-old Linux kernel NFS server bug that lets remote attackers gain root, meaning any exposed NFS export is now a privilege-escalation path. None of these need credentials. All of them hit infrastructure you probably forgot you were running.

## Today's Action
- Patch Drupal core to the latest release now across every site, and audit for new admin accounts, unexpected files, and modified nodes as compromise indicators.
- For Cacti, disable guest/anonymous access immediately (set the Guest user to disabled), block external access to the Cacti web UI, and watch for unexpected child processes from the web server pending a vendor fix.
- Inventory Linux hosts running kernel NFS (nfsd) and apply the CVE-2026-99362 (NFS2ROOT) kernel patch from your distro; if no patch yet, restrict NFS exports to trusted hosts and firewall ports 111/2049 from untrusted networks.
- Check SAP exposure: rotate any SAP-related GitHub tokens and review repo access given the confirmed token-theft and source-code tampering incident.
- Hunt for the GoodGuys phishing kit (fake paid-interview lures spoofing Google, Nvidia, Okta) by alerting on new OAuth grants and credential-harvest domains impersonating those brands.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-99362**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-99362) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-99362)

## Sources

The reporting this post draws on:

- [Unpatched Cacti Zero-Day Enables RCE in Just Four HTTP Requests via Guest Access](https://thehackernews.com/2026/11/unpatched-cacti-zero-day-enables-rce-in.html) (The Hacker News)
- [New NFS2ROOT Linux flaw can let attackers gain root privileges](https://www.bleepingcomputer.com/news/security/new-nfs2root-linux-flaw-can-let-attackers-gain-root-privileges/) (Bleeping Computer)
- [SAP confirms security incident after suspicious GitHub activity](https://www.bleepingcomputer.com/news/security/sap-confirms-security-incident-after-suspicious-github-activity/) (Bleeping Computer)
- [Unpatched Cacti zero-day with public PoC gives remote code execution](https://www.bleepingcomputer.com/news/security/unpatched-cacti-zero-day-with-public-poc-gives-remote-code-execution/) (Bleeping Computer)

*Three unauthenticated paths to root before lunch. Patch like you mean it.*

## Related

- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)
- [Cisco Email Gateway Zero-Day Gives Unauthenticated Root RCE](/field-notes/2026/09/15/field-note/)
- [Tabletop Exercises That Aren't Checkbox Drills](/rtfm/2026/11/04/tabletop-exercises-that-aren-t-checkbox-drills/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*