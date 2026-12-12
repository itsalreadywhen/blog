---
layout: field_note
title: "North Korea Drained $351.6M From Bitget"
date: 2026-09-25
summary: "Roundcube CVE-2026-48842 and CISA KEV additions for WSO2 and Adobe Commerce are all under active exploitation, and North Korea drained $351.6M from Bitget."
description: "Roundcube CVE-2026-48842 and CISA KEV additions for WSO2 and Adobe Commerce are all under active exploitation, and North Korea drained $351.6M from Bitget."
---

## Today's Field Note

Three separate confirmed-exploitation events landed at once, so triage accordingly. The Canadian Centre for Cyber Security flagged CVE-2026-48842, a pre-auth SQL injection in the Roundcube virtuser_query plugin (1.6.x before 1.6.16, 1.7.x before 1.7.1), being hit in the wild. CISA added two more to KEV on evidence of active attacks: CVE-2026-5430, a 9.8 path traversal in WSO2 API Control Plane, and an Adobe Commerce/Magento flaw. Meanwhile suspected North Korean actors drained $351.6M from Bitget hot and warm wallets after a backend compromise, a reminder that DPRK crews are still funding the regime through exchange infrastructure as well as phishing. None of this is theoretical today.

## Today's Action

- Patch Roundcube to 1.6.16 or 1.7.1 immediately; if you cannot, disable the virtuser_query plugin and check webmail logs for anomalous SQL error patterns and auth bypass attempts.
- Apply the WSO2 API Control Plane fix for CVE-2026-5430 and audit for path-traversal file reads; treat any internet-exposed WSO2 instance as a priority.
- Patch Adobe Commerce/Magento per the KEV entry and hunt for webshells and unexpected admin accounts on storefronts.
- Confirm both KEV items are logged against your BOD 26-04 remediation clock and report status.
- If you touch exchange or custody infrastructure, review backend service accounts and hot-wallet signing paths for the Bitget compromise pattern.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-48842**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48842) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48842)
- **CVE-2026-5430**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-5430) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-5430)

## Sources

The reporting this post draws on:

- [WSO2 and Adobe Commerce Flaws Exploited in Attacks, Added to CISA KEV](https://thehackernews.com/2026/09/wso2-and-adobe-commerce-flaws-exploited.html) (The Hacker News)
- [CISA warns of Sharepoint, WSO2, Adobe Commerce flaws exploited in attacks](https://www.bleepingcomputer.com/news/security/cisa-warns-of-sharepoint-wso2-adobe-commerce-flaws-exploited-in-attacks/) (Bleeping Computer)
- [Roundcube Pre-Auth SQL Injection Flaw Actively Exploited in the Wild](https://thehackernews.com/2026/09/roundcube-pre-auth-sql-injection-flaw.html) (The Hacker News)
- [Bitget Says Suspected North Korean Hackers Stole $351.6M After Backend Compromise](https://thehackernews.com/2026/09/bitget-says-suspected-north-korean.html) (The Hacker News)

*Patch the three that are already being used against you; admire the rest later.*

## Related

- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)
- [Kiteworks Tells Customers to Physically Shut Down Servers](/field-notes/2026/09/26/field-note/)
- [China-Linked Crew Hijacks University Mail Through Roundcube](/field-notes/2026/07/09/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*