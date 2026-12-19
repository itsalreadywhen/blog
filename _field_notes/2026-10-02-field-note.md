---
layout: field_note
title: "FortiMail Zero-Day CVE-2026-104286 Exploited and Added to KEV"
date: 2026-10-02
summary: "Fortinet FortiMail zero-day CVE-2026-104286 is under active exploitation and in CISA KEV, while Warlock continues hitting critical infrastructure through SharePoint flaws."
description: "Fortinet FortiMail zero-day CVE-2026-104286 is under active exploitation and in CISA KEV, while Warlock continues hitting critical infrastructure through SharePoint flaws."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first told you to install a FortiMail fix. None existed yet for 7.4, 7.6 or 8.0, so it now gives Fortinet's workaround.*

## Today's Field Note
CVE-2026-104286, a CVSS 9.8 path traversal in Fortinet FortiMail, is being exploited in the wild to write arbitrary files as an unauthenticated attacker, which is a short hop to code execution. CISA added it to KEV on Thursday, so the federal deadline clock is already running and you should treat it the same way regardless of sector. FortiMail sits at the edge, handles mail, and tends to be internet-facing, which is exactly the profile attackers prefer. Meanwhile China-based Warlock keeps grinding away at SharePoint vulnerabilities (the ToolShell lineage) against critical infrastructure since July 2025, so if you run on-prem SharePoint you are still in scope. Separately, Sucuri documented a self-healing WordPress backdoor (SC) that rebuilds from files, database, and shared memory, meaning a partial cleanup just buys the attacker time.

## Today's Action
- There is no fixed build yet for FortiMail 7.4, 7.6 or 8.0. Apply Fortinet's workaround today: disable IBE, or take the management interface off the internet and limit it to trusted sources. Install 7.4.9, 7.6.7 or 8.0.2 when they ship.
- Hunt FortiMail for unexpected files, new admin accounts, and config changes, and assume compromise on any exposed instance that was unpatched this week.
- Confirm your on-prem SharePoint carries the full ToolShell patch set and check IIS and web root for webshells tied to Warlock activity.
- For WordPress, do not trust a single-pass cleanup of SC: rotate all secrets, inspect the database and shared memory, and rebuild from known-good where feasible.
- Verify your KEV remediation workflow actually flagged CVE-2026-104286 and that edge appliances are inside that workflow, not outside it.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-104286**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-104286) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-104286)

## Sources

The reporting this post draws on:

- [Exploited Fortinet FortiMail Zero-Day Calls for Urgent Action](https://www.securityweek.com/exploited-fortinet-fortimail-zero-day-calls-for-urgent-action/) (SecurityWeek)
- [Fortinet warns of critical FortiMail flaw exploited in zero-day attacks](https://www.bleepingcomputer.com/news/security/fortinet-warns-of-critical-fortimail-flaw-exploited-in-zero-day-attacks/) (Bleeping Computer)
- [Critical FortiMail Zero-Day Flaw Exploited in Attacks Allows Unauthenticated Arbitrary File Writes](https://thehackernews.com/2026/10/critical-fortimail-zero-day-flaw.html) (The Hacker News)
- [Warlock Exploits SharePoint Flaws to Disable Security Tools and Deploy Ransomware](https://thehackernews.com/2026/10/warlock-exploits-sharepoint-flaws-to.html) (The Hacker News)

*An edge appliance is a foothold with your logo on it.*

## Related

- [Warlock Ransomware Hits Critical Infrastructure via SharePoint](/field-notes/2026/10/03/field-note/)
- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)
- [SharePoint RCE CVE-2026-58644 Under Attack With a July 19 Deadline](/field-notes/2026/07/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*