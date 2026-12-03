---
layout: field_note
title: "Four Live Supply-Chain Compromises Turn Updaters Into Attack Surface"
date: 2026-10-20
summary: "Four live supply-chain compromises (OVHcloud CLI, Rank Math PRO, AOMEI, Plex2Shell) plus active ClickFix exploitation of a Siemens DLL flaw mean trusted updaters are the attack surface today."
description: "Four live supply-chain compromises (OVHcloud CLI, Rank Math PRO, AOMEI, Plex2Shell) plus active ClickFix exploitation of a Siemens DLL flaw mean trusted updaters are the attack surface today."
---

## Today's Field Note
The theme today is the update channel turning hostile. Attackers hijacked a contributor's GitHub account to poison five OVHcloud CLI releases (live 94 minutes, long enough), backdoored the Rank Math PRO WordPress plugin with a self-restoring implant between Oct 15-16, and tampered with AOMEI Backupper's update servers to push a RAT. Separately, CVE-2026-110936 (CVSS 8.4) in Siemens Software Center is under active exploitation via ClickFix lures pairing a signed binary with a malicious DLL, and Plex2Shell exploitation began one day after the PoC dropped. The common thread: the signed, trusted thing you auto-update is the delivery vehicle. Assume anything pulled through these channels in the affected windows is tainted until proven otherwise.

## Today's Action
- Audit any machine that ran the OVHcloud CLI pulled Oct 19 (12:47-14:21 UTC); rotate every secret on that disk, those downloads were secret-stealers.
- Treat any WordPress site that installed Rank Math PRO 3.0.123 (Oct 15 20:02 to Oct 16 07:12 UTC) as compromised: pull it, hunt for the backdoor, rotate admin and DB creds.
- Reimage hosts that updated AOMEI Backupper in the tampering window; the RAT grants remote access, cleanup is not enough.
- Patch Siemens Software Center for CVE-2026-110936 now and hunt for rogue DLLs sideloaded next to the signed binary; brief staff on ClickFix "paste this command" lures.
- Patch Plex Media Server against the Plex2Shell chain today; PoC is public and exploitation is live.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-110936**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-110936) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-110936)

## Sources

The reporting this post draws on:

- [ClickFix Attackers Exploit Siemens Software Center Flaw to Deploy Remote Access Trojan](https://thehackernews.com/2026/10/clickfix-attackers-exploit-siemens.html) (The Hacker News)
- [Popular WordPress SEO Plugin Rank Math PRO Hijacked to Deliver Self-Restoring Backdoor](https://thehackernews.com/2026/10/popular-wordpress-seo-plugin-rank-math.html) (The Hacker News)
- [Siemens Software Center Vulnerability Exploited in ClickFix Malware Attacks](https://www.securityweek.com/siemens-software-center-vulnerability-exploited-in-clickfix-malware-attacks/) (SecurityWeek)
- [OVHcloud CLI releases backdoored on GitHub to steal developer secrets](https://www.bleepingcomputer.com/news/security/ovhcloud-cli-releases-backdoored-on-github-to-steal-developer-secrets/) (Bleeping Computer)

*Your updater has a login. Someone else used it.*

## Related

- [ConnectWise Cloud Backup Credential Abuse Hits 173 M365 Tenants](/field-notes/2026/10/17/field-note/)
- [Ransomware Hits Unpatched Synology NAS as Siemens IoT2050 Is Exploited](/field-notes/2026/11/03/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*