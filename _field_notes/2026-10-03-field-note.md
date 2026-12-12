---
layout: field_note
title: "Warlock Ransomware Hits Critical Infrastructure via SharePoint"
date: 2026-10-03
summary: "Warlock ransomware is actively exploiting SharePoint flaws against critical infrastructure while GitLab and Dell ship fixes for critical RCE and authentication bypass bugs."
description: "Warlock ransomware is actively exploiting SharePoint flaws against critical infrastructure while GitLab and Dell ship fixes for critical RCE and authentication bypass bugs."
---

## Today's Field Note
The China-linked Warlock crew is turning SharePoint into a doorway, hitting a water utility, a telecom, a regional government, and a university through on-prem SharePoint flaws (the ToolShell chain). If your SharePoint server is internet-facing and unpatched, you are already on the list, not waiting to be added. Meanwhile GitLab shipped fixes for a 9.9 AI Gateway RCE (patched in 19.2.4, 19.3.2, 19.4.1) affecting self-hosted gateways, and Dell dropped patches for Container Storage Modules including CVE-2026-63688, a CVSS 10.0 missing-authentication bug that hands attackers admin credentials for the storage arrays. A separate 9.9 flaw, CVE-2026-67269, compromises every node in the Kubernetes cluster. Three different paths to the same outcome: someone else running code where you thought only you could.

## Today's Action
- Patch on-prem SharePoint against the ToolShell chain now, then hunt for webshells and rotate machine keys (an existing patch does not evict an attacker who already dropped a shell).
- If you host your own GitLab AI Gateway, upgrade to 19.2.4, 19.3.2, or 19.4.1 and audit Duo Agent Platform access while you are in there.
- Inventory Dell CSM deployments and apply the CSM updates; CVE-2026-63688 is unauthenticated and rated 10.0, so treat it as pre-patch compromise until proven otherwise.
- Review Warlock IOCs against your SharePoint and lateral-movement logs, with extra scrutiny if you run OT or critical infrastructure.
- Confirm SharePoint, GitLab, and storage control planes are not reachable from the open internet without need.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-67269**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-67269) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-67269)
- **CVE-2026-63688**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63688) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63688)

## Sources

The reporting this post draws on:

- [Dell CSM Flaws Enable Unauthenticated Admin Access and Root on Kubernetes Nodes](https://thehackernews.com/2026/10/dell-csm-flaws-enable-unauthenticated.html) (The Hacker News)
- [Warlock Exploits SharePoint Flaws to Disable Security Tools and Deploy Ransomware](https://thehackernews.com/2026/10/warlock-exploits-sharepoint-flaws-to.html) (The Hacker News)
- [GitLab Patches Critical 9.9 AI Gateway Flaw Allowing Command Execution on Self-Hosted Servers](https://thehackernews.com/2026/10/gitlab-patches-critical-self-hosted-ai.html) (The Hacker News)
- [Dell asks admins to patch max severity CSM flaws as soon as possible](https://www.bleepingcomputer.com/news/security/new-max-severity-dell-csm-flaws-give-hackers-admin-privileges/) (Bleeping Computer)

*The patch is a year old. So is the excuse.*

## Related

- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)
- [FortiMail Zero-Day CVE-2026-104286 Exploited and Added to KEV](/field-notes/2026/10/02/field-note/)
- [SharePoint RCE CVE-2026-58644 Under Attack With a July 19 Deadline](/field-notes/2026/07/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*