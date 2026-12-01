---
layout: field_note
title: "Adobe's StyleSmuggler Magento Zero-Day Is Under Active Exploitation"
date: 2026-09-08
summary: "Adobe's max-severity Magento zero-day (CVE-2026-75650, StyleSmuggler) is under active exploitation, MikroTik RouterOS is being taken over via exposed SSH, and N-able N-central patched an exploited zero-day."
description: "Adobe's max-severity Magento zero-day (CVE-2026-75650, StyleSmuggler) is under active exploitation, MikroTik RouterOS is being taken over via exposed SSH, and N-able N-central patched an exploited zero-day."
---

## Today's Field Note
The queue is thick with active exploitation today, so triage accordingly. Adobe's CVE-2026-75650 ("StyleSmuggler," CVSS 10.0) hits every version of Magento and Adobe Commerce, and Sansec traced in-the-wild abuse back to September 4, with attackers dropping a Rust backdoor, PHP web shells, and a Linux implant. In parallel, MikroTik RouterOS boxes with SSH exposed to the internet are being taken over without a password, and N-able quietly patched a critical N-central zero-day, telling admins to hunt for unfamiliar user accounts. Two of these three are your edge and your management plane, which is exactly where you do not want a foothold you missed.

## Today's Action
- Patch Adobe Commerce/Magento for CVE-2026-75650 now; if you cannot, apply Adobe's mitigation and treat any instance internet-facing since September 4 as potentially compromised.
- Hunt Magento hosts for the StyleSmuggler indicators: unexpected Rust binaries, new PHP files in web roots, and outbound connections consistent with the reported backdoor.
- Pull MikroTik RouterOS off the internet-facing SSH port, update to fixed firmware, and rotate credentials; assume compromise on any box that had SSH exposed.
- Apply N-able's N-central patch and audit for newly created or unrecognized admin accounts, then review recent job/task history for tampering.
- Given the shared theme, sweep all remote-management tooling (RMM, network gear, e-commerce admin) for anomalous accounts and sessions.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-75650**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-75650) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-75650)

## Sources

The reporting this post draws on:

- [Adobe Patches Magento Zero-Day Exploited to Deploy Rust Backdoor and PHP Web Shell](https://thehackernews.com/2026/09/adobe-patches-magento-zero-day.html) (The Hacker News)
- [Adobe Patches Over 170 Vulnerabilities, Including Commerce Zero-Day](https://www.securityweek.com/adobe-patches-over-170-vulnerabilities-including-commerce-zero-day/) (SecurityWeek)
- [Hackers exploit new MikroTik RouterOS flaws to hijack routers](https://www.bleepingcomputer.com/news/security/hackers-exploit-new-mikrotik-routeros-flaws-to-hijack-routers/) (Bleeping Computer)
- [Magento StyleSmuggler zero-day exploited to deploy Linux backdoor](https://www.bleepingcomputer.com/news/security/magento-stylesmuggler-zero-day-exploited-to-deploy-linux-backdoor/) (Bleeping Computer)

*Your edge is somebody's foothold. Check it before they do.*

## Related

- [JetBrains Got Breached Through Its Own Unpatched TeamCity](/field-notes/2026/09/06/field-note/)
- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [ConnectWise Cloud Backup Credential Abuse Hits 173 M365 Tenants](/field-notes/2026/10/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*