---
layout: field_note
title: "TeamCity, Acronis and Veeam Flaws All Under Active Exploitation"
date: 2026-12-04
summary: "Attackers exploited JetBrains TeamCity CVE-2026-136858 a day after disclosure, while CISA flagged an exploited Acronis Backup plugin flaw and two critical Veeam bugs from August came under active attack."
description: "Attackers exploited JetBrains TeamCity CVE-2026-136858 a day after disclosure, while CISA flagged an exploited Acronis Backup plugin flaw and two critical Veeam bugs from August came under active attack."
---

## Today's Field Note
Attackers spent the day on the plumbing. JetBrains TeamCity CVE-2026-136858 lets an attacker impersonate a build agent and intercept its builds, and it was exploited one day after disclosure. CISA added CVE-2026-87887 (CVSS 7.5) to KEV. That is an improper authorization flaw in the Acronis Backup plugin for cPanel/WHM and the Acronis Backup extension for Plesk, exposing sensitive information. The Canadian Centre for Cyber Security reports that two critical Veeam Service Provider Console flaws patched in August are now actively exploited, so deferral has meant four months of borrowed time. Build servers hold your secrets and backup systems hold your recovery, which makes a compromise in either place much harder to walk back.

## Today's Action
- **TeamCity:** Upgrade On-Premises servers to 2026.1.7, 2026.2.3 or 2026.3. If you can't, install the JetBrains security patch plugin (2021.2 and later, no restart) and restrict /app/agents and its subpaths to trusted IPs. Remove any build agents you can't account for and rotate secrets exposed to builds since disclosure.
- **Acronis:** Update the cPanel/WHM plugin to build 1.9.3.1031 and the Plesk extension to build 1.8.12.659, installing manually if the Plesk Extension Catalog lacks it. Version 1.9.4 has no fix yet, so downgrade to 1.9.3 and apply 1.9.3.1031. Check for unexpected protection plan changes and unknown pre/post commands in Backup Options. Federal agencies must remediate by December 17, 2026.
- **Veeam:** Confirm every Service Provider Console runs 9.3.0.35057. Upgrade any on 9.2.1.33875 or earlier version 9 builds, then review that server for signs of access before trusting its backups.
- **Exposure:** Restrict CI and backup management interfaces to an admin network or VPN, off the public internet.
- **Recovery:** Verify an immutable or offline backup copy exists and run a test restore this week.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-136858**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136858) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136858)
- **CVE-2026-87887**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-87887) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-87887)

## Sources

The reporting this post draws on:

- [JetBrains TeamCity Vulnerability Exploited One Day After Disclosure](https://www.securityweek.com/jetbrains-teamcity-vulnerability-exploited-one-day-after-disclosure/) (SecurityWeek)
- [Hackers now exploiting critical Veeam flaws patched in August](https://www.bleepingcomputer.com/news/security/hackers-now-exploiting-critical-veeam-flaws-patched-in-august/) (Bleeping Computer)
- [Another Acronis Backup Plugin Zero-Day Exploited in Attacks](https://www.securityweek.com/another-acronis-backup-plugin-zero-day-exploited-in-attacks/) (SecurityWeek)
- [Hackers exploit new Acronis Backup vulnerability in the wild](https://www.bleepingcomputer.com/news/security/acronis-warns-of-new-backup-plugin-flaw-exploited-in-attacks/) (Bleeping Computer)
- [Hackers Target Acronis Backup Plugin for cPanel and WHM in Active Exploitation Campaign](https://thehackernews.com/2026/12/hackers-target-acronis-backup-plugin.html) (The Hacker News)

*The backups were the plan. Attackers read the plan too.*

## Related

- [vBulletin and Django RCE Flaws Now Have Public Exploit Details](/field-notes/2026/12/03/field-note/)
- [JetBrains Got Breached Through Its Own Unpatched TeamCity](/field-notes/2026/09/06/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*