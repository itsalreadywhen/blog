---
layout: field_note
title: "ConnectWise Cloud Backup Credential Abuse Hits 173 M365 Tenants"
date: 2026-10-17
summary: "ConnectWise Cloud Backup credential abuse hits 173 M365 tenants, a maxed-out Magento RCE (CVE-2026-103849) awaits exploitation, and an AOMEI Backupper supply-chain poisoning shows your backups can be the payload."
description: "ConnectWise Cloud Backup credential abuse hits 173 M365 tenants, a maxed-out Magento RCE (CVE-2026-103849) awaits exploitation, and an AOMEI Backupper supply-chain poisoning shows your backups can be the payload."
---

## Today's Field Note
The pattern this week is trust turned into a delivery mechanism. Attackers used a single compromised Microsoft 365 credential tied to ConnectWise Cloud Backup (formerly SkyKick) to sign into 173 downstream customer tenants, the classic one-to-many MSP blast radius we keep warning about. Separately, CVE-2026-103849, a maximum-severity BlockStrap flaw in Magento and Adobe Commerce, allows arbitrary PHP execution on store servers, and the writeups are public enough that exploitation is a question of when, not if. And AOMEI Backupper's own update servers were tampered with in five-to-ten minute windows between May and July 2026 to serve a backdoor, flagged by Mandiant and GTIG, a reminder that your backup tooling is a supply-chain asset with root-level reach. None of these need a new attacker trick. They just need you to trust the vendor channel you already trust.

## Today's Action
- Audit all M365 sign-ins tied to ConnectWise Cloud Backup / SkyKick service principals and delegated admin; revoke and rotate any credentials, then review consent grants and recent OAuth app activity.
- Hunt for anomalous logins across tenants from MSP-linked accounts; alert on new inbox rules, mailbox exports, and admin role changes in the last 30 days.
- Patch Magento and Adobe Commerce for CVE-2026-103849 now; if you cannot, WAF-block the vulnerable path and review PHP execution and file writes in web directories.
- Inventory AOMEI Backupper deployments and hunt every host that updated in that period for a scheduled task that runs every three hours and a Radmin folder nobody installed. The malware put the genuine update files back, so a clean hash proves nothing.
- Treat backup and RMM agents as privileged supply-chain software: restrict their outbound update paths and monitor their process trees.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-103849**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-103849) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-103849)

## Sources

The reporting this post draws on:

- [Critical BlockStrap flaw lets hackers run code on Magento servers](https://www.bleepingcomputer.com/news/security/critical-blockstrap-flaw-lets-hackers-run-code-on-magento-servers/) (Bleeping Computer)
- [ConnectWise Suspends Cloud Backup After Attackers Compromise Microsoft 365 Tenants](https://thehackernews.com/2026/10/connectwise-suspends-cloud-backup-after.html) (The Hacker News)
- [Attackers Tampered with AOMEI Backupper's Update Servers for Minutes to Deliver a Backdoor](https://thehackernews.com/2026/10/attackers-tampered-with-aomei.html) (The Hacker News)

*Someone else's trusted channel is still your incident.*

## Related

- [ConnectWise Disables Seven App Identities After M365 Compromises](/field-notes/2026/10/18/field-note/)
- [Adobe's StyleSmuggler Magento Zero-Day Is Under Active Exploitation](/field-notes/2026/09/08/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*