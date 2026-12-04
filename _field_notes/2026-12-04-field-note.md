---
layout: field_note
title: "TeamCity, Acronis and Veeam Flaws All Under Active Exploitation"
date: 2026-12-04
summary: "Attackers exploited JetBrains TeamCity CVE-2026-136858 a day after disclosure, while CISA flagged an exploited Acronis Backup plugin flaw and two critical Veeam bugs from August came under active attack."
description: "Attackers exploited JetBrains TeamCity CVE-2026-136858 a day after disclosure, while CISA flagged an exploited Acronis Backup plugin flaw and two critical Veeam bugs from August came under active attack."
---

## Today's Field Note
Attackers spent the day on the plumbing. JetBrains TeamCity CVE-2026-136858 lets an attacker impersonate a build agent and intercept the builds assigned to it, and it was exploited one day after disclosure. CISA added CVE-2026-87887 (CVSS 7.5) to KEV. That is an improper authorization flaw in the Acronis Backup plugin for cPanel/WHM and the Acronis Backup extension for Plesk, and it can expose sensitive information. Acronis has shipped hotfixes. The Canadian Centre for Cyber Security also reports that two critical Veeam vulnerabilities patched in August are now being actively exploited, so anyone who deferred that update has been running on borrowed time for four months. Build servers hold your secrets and backup systems hold your recovery, which makes a compromise in either place much harder to walk back.

## Today's Action
- **TeamCity:** Upgrade to the fixed release. Audit registered build agents and remove any you can't account for. Rotate any secrets exposed to builds since disclosure.
- **Acronis:** Apply the Acronis hotfixes on every cPanel/WHM and Plesk host running the backup plugin or extension. Federal agencies should note the KEV remediation deadline.
- **Veeam:** Confirm every Veeam deployment carries the August patches. If one doesn't, patch it and review that server for signs of access before trusting its backups.
- **Exposure:** Take CI and backup management interfaces off the public internet and restrict them to an admin network or VPN.
- **Recovery:** Verify you have an immutable or offline backup copy, and run a test restore this week.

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

- [vBulletin and Django RCE Flaws Now Have Public Exploit Code](/field-notes/2026/12/03/field-note/)
- [JetBrains Got Breached Through Its Own Unpatched TeamCity](/field-notes/2026/09/06/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*