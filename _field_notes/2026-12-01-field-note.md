---
layout: field_note
title: "WP Rocket CVE-2026-125812 Exploited Days After Patch"
date: 2026-12-01
summary: "WP Rocket's critical CVE-2026-125812 is under active exploitation, easyDNS customers' stored AWS keys are being misused after a breach, and CISA added Rejetto HFS CVE-2026-61500 to KEV."
description: "WP Rocket's critical CVE-2026-125812 is under active exploitation, easyDNS customers' stored AWS keys are being misused after a breach, and CISA added Rejetto HFS CVE-2026-61500 to KEV."
---

## Today's Field Note
Attackers are actively exploiting CVE-2026-125812 (CVSS 9.8) in the WP Rocket caching plugin, which was patched on November 19. Insufficient validation lets an unauthenticated attacker make a WordPress site download a malicious payload and execute arbitrary PHP. Versions before 3.24.2 are exploitable if LazyLoad for CSS background images or locally hosted fonts is turned on. Both are off by default. Separately, easyDNS found an unauthorized login to its own AWS account on the same morning customers reported misuse of the AWS keys they had stored with the registrar. Customer contact data and easyMail password hashes were also exposed. CISA added Rejetto HFS CVE-2026-61500 to its KEV catalog on Monday, citing active exploitation.

## Today's Action
- **WP Rocket.** Update to 3.24.2 or later on every WordPress site you own or manage. Then hunt for compromise:
  - Unfamiliar PHP files under `wp-content`
  - New administrator accounts
  - Unexpected outbound requests from the web server
- **easyDNS AWS keys.** If you stored AWS keys with easyDNS, deactivate and rotate them now. Then review CloudTrail for activity tied to those keys since last Wednesday. Treat any IAM changes or new resources as hostile until proven otherwise.
- **easyMail passwords.** easyMail users should reset their passwords, along with any other account that reused them.
- **Rejetto HFS.** Inventory for Rejetto HFS and take it off the internet if it is exposed. Patch any instance you cannot justify removing.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-125812**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-125812) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-125812)
- **CVE-2026-61500**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-61500) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-61500)

## Sources

The reporting this post draws on:

- [Critical WordPress WP Rocket Vulnerability Exploited Days After Patching](https://www.securityweek.com/critical-wordpress-wp-rocket-vulnerability-exploited-days-after-patching/) (SecurityWeek)
- [Hackers Target Critical WP Rocket Flaw Allowing Unauthenticated Remote Code Execution](https://thehackernews.com/2026/12/hackers-target-critical-wp-rocket-flaw.html) (The Hacker News)
- [Hackers exploit critical WordPress WP Rocket flaw to breach sites](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-wordpress-wp-rocket-flaw-to-breach-sites/) (Bleeping Computer)
- [easyDNS Breach Exposes Customer AWS Keys and Mail Password Hashes, with Key Misuse Reported](https://thehackernews.com/2026/11/easydns-breach-exposes-customer-aws.html) (The Hacker News)
- [Hackers Exploit Rejetto HFS to Target Check Point Servers as CISA Flags Two Flaws](https://thehackernews.com/2026/12/hackers-exploit-rejetto-hfs-to-target.html) (The Hacker News)

*The patch date is when attackers start reading the changelog.*

## Related

- [NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited](/field-notes/2026/10/05/field-note/)
- [Atlassian Ships a 9.3 Pre-Auth File Read Bug Across 8 Products](/field-notes/2026/10/06/field-note/)
- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*