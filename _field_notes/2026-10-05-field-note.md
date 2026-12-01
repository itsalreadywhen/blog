---
layout: field_note
title: "NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited"
date: 2026-10-05
summary: "Two actively exploited bugs today: Citrix NetScaler zero-day CVE-2026-88779 and Rejetto HFS session-forgery flaw CVE-2026-61500, both with real-world attacks underway."
description: "Two actively exploited bugs today: Citrix NetScaler zero-day CVE-2026-88779 and Rejetto HFS session-forgery flaw CVE-2026-61500, both with real-world attacks underway."
---

## Today's Field Note
Two internet-facing problems are live right now. Citrix is patching CVE-2026-88779, a memory overflow in NetScaler ADC and Gateway exploited as a zero-day, and SecurityWeek confirms attacks hitting appliances that were patched only days earlier for the previous round. That means NetScaler operators who thought they were current may not be. Separately, VulnCheck reports active exploitation of CVE-2026-61500 (CVSS 9.3) in Rejetto HFS, where a weak PRNG makes the session-cookie signing key predictable, handing attackers admin access and RCE. If you run HFS exposed to the internet, assume it is a target, not a maybe.

## Today's Action
- Apply Citrix emergency updates for CVE-2026-88779 on all NetScaler ADC and Gateway instances, including boxes you patched last week.
- Review NetScaler and SAML authentication logs for crashes, restarts, or anomalous sessions; terminate and rotate active sessions after patching.
- Patch or pull Rejetto HFS from internet exposure immediately; if public-facing HFS is non-essential, take it offline until fixed.
- Rotate HFS session-signing keys and invalidate existing admin sessions, since CVE-2026-61500 lets attackers forge them.
- Add both CVEs to your emergency-patch tracking and confirm closure; an open ticket is not a fix.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-61500**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-61500) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-61500)
- **CVE-2026-88779**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-88779) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-88779)

## Sources

The reporting this post draws on:

- [Citrix patches NetScaler SAML zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/citrix-patches-netscaler-saml-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [Attackers Target Rejetto HFS Flaw That Enables Admin Session Forgery and RCE](https://thehackernews.com/2026/10/attackers-target-rejetto-hfs-flaw-that.html) (The Hacker News)
- [New NetScaler Zero-Day Exploited in Targeted Attacks Can Knock SAML Deployments Offline](https://thehackernews.com/2026/10/new-netscaler-zero-day-exploited-in.html) (The Hacker News)
- [Exploitation Hits Rejetto HFS Vulnerability Discovered by AI](https://www.securityweek.com/exploitation-hits-rejetto-hfs-vulnerability-discovered-by-ai/) (SecurityWeek)

*Patched days ago is not the same as patched today.*

## Related

- [AhsayCBS Backup Servers Exploited as NetScaler Patches Another Flaw](/field-notes/2026/10/09/field-note/)
- [Atlassian Ships a 9.3 Pre-Auth File Read Bug Across 8 Products](/field-notes/2026/10/06/field-note/)
- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*