---
layout: field_note
title: "Ray RCE and a Windows Task Host Flaw Join CISA KEV"
date: 2026-08-18
summary: "Actively exploited Ray RCE and Windows Task Host flaw hit CISA KEV, while two critical unauthenticated bugs (Forminator RCE and GitLab GraphQL) land with mass exposure."
description: "Actively exploited Ray RCE and Windows Task Host flaw hit CISA KEV, while two critical unauthenticated bugs (Forminator RCE and GitLab GraphQL) land with mass exposure."
---

## Today's Field Note
Three things worth your attention, all of them either being exploited now or trivial to weaponize. CISA added a critical Ray flaw to KEV with confirmed active exploitation, which matters because Ray clusters usually sit on juicy ML infrastructure with GPUs and data, and browser-based RCE means an operator's workstation is enough to get in. CISA also confirmed ransomware crews are now working the Windows Task Host bug flagged back in April, so if you deferred that patch, that window is closed. Meanwhile CVE-2026-15748 in Forminator (600,000+ installs, CVSS 9.8, unauthenticated file upload to RCE) and CVE-2026-19478 in GitLab (CVSS 9.4, unauthenticated GraphQL abuse to delete or modify public projects and user data) are both public and both the kind of thing that gets mass-scanned within days. None of these require a sophisticated adversary. They require you to be slow.

## Today's Action
- Patch the KEV Ray flaw immediately and confirm Ray dashboards and clients are not reachable from untrusted networks or workstations that browse the web.
- Apply the April Windows Task Host update on any host that missed it; treat it as active ransomware tooling, not a theoretical.
- Update Forminator across every WordPress instance now and hunt for unexpected PHP files in upload directories on sites that ran the vulnerable version.
- Upgrade GitLab CE/EE to the patched release and audit public project and user data changes for tampering.
- Cross-check all four against your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/) rather than trusting that "we don't run that."

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-15748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-15748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-15748)
- **CVE-2026-19478**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19478) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19478)

## Sources

The reporting this post draws on:

- [Forminator WordPress Flaw Can Enable Unauthenticated RCE via Malicious PHP Uploads](https://thehackernews.com/2026/08/forminator-wordpress-flaw-can-enable.html) (The Hacker News)
- [Critical GitLab GraphQL Flaw Could Let Unauthenticated Attackers Delete Public Projects](https://thehackernews.com/2026/08/critical-gitlab-graphql-flaw-could-let.html) (The Hacker News)
- [300,000 WordPress Sites Potentially Exposed to Hacking Due to Form Plugin Flaw](https://www.securityweek.com/300000-wordpress-sites-potentially-exposed-to-hacking-due-to-form-plugin-flaw/) (SecurityWeek)
- [Critical GitLab Zero-Click Flaw Poses Mitigation Challenges](https://www.darkreading.com/application-security/critical-gitlab-zero-click-flaw-mitigation-challenges) (Dark Reading)

*Nothing here is novel. That is the point.*

## Related

- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)
- [ScreenConnect Flaw Spreads Worm-Like Under Active Exploitation](/field-notes/2026/09/14/field-note/)
- [Public Exploits Go Live for WordPress Core wp2shell RCE](/field-notes/2026/07/19/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*