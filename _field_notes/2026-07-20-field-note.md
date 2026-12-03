---
layout: field_note
title: "ServiceNow and WordPress Exploited as an NGINX RCE Lands"
date: 2026-07-20
summary: "ServiceNow CVE-2026-6875 and WordPress WP2Shell flaws are under active exploitation, while a critical unauthenticated NGINX RCE (CVE-2026-42533) sits one crafted request away from your edge."
description: "ServiceNow CVE-2026-6875 and WordPress WP2Shell flaws are under active exploitation, while a critical unauthenticated NGINX RCE (CVE-2026-42533) sits one crafted request away from your edge."
---

## Today's Field Note
Three items cleared the bar today, and two of them are already being fired at live targets. Attackers are exploiting CVE-2026-6875 in the ServiceNow AI Platform for code execution (per Defused), so if you run ServiceNow, assume it is on someone's list. The WP2Shell pair, CVE-2026-60137 and CVE-2026-63030, went from disclosure to in-the-wild exploitation with the usual WordPress speed. And F5's NGINX flaw, CVE-2026-42533, is an unauthenticated heap overflow reachable with crafted HTTP requests: crash today, likely RCE tomorrow, and it sits on the exact boxes facing the internet. None of these wait for your change window.

## Today's Action
- Patch ServiceNow AI Platform for CVE-2026-6875 now and review logs for unexpected code execution or new integration/script activity.
- Update NGINX to 1.30.4 (stable) or 1.31.3 (mainline), and NGINX Plus to 37.0.3.1, prioritizing internet-facing instances.
- Audit WordPress installs for the plugin/theme tied to WP2Shell (CVE-2026-60137, CVE-2026-63030), patch, and hunt for dropped web shells.
- Pull WAF and access logs for anomalous POSTs and malformed HTTP requests against these three surfaces from the last two weeks.
- Confirm your NGINX worker processes are not silently crash-looping, an early signal someone is testing the overflow.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-42533**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-42533) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-42533)
- **CVE-2026-60137**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-60137) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-60137)
- **CVE-2026-63030**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63030) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63030)
- **CVE-2026-6875**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-6875) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-6875)

## Sources

The reporting this post draws on:

- [Critical ServiceNow AI Platform Flaw Exploited for Unauthenticated Code Execution](https://thehackernews.com/2026/07/critical-servicenow-ai-platform-flaw.html) (The Hacker News)
- [WP2Shell WordPress Vulnerabilities Exploited in the Wild](https://www.securityweek.com/wp2shell-wordpress-vulnerabilities-exploited-in-the-wild/) (SecurityWeek)
- ['WP2Shell' Opens Millions of WordPress Sites to Remote Takeover](https://www.darkreading.com/cyberattacks-data-breaches/wp2shell-millions-wordpress-sites-remote-takeover) (Dark Reading)
- [WordPress wp2shell Exploitation Grows as Public Exploit Fuels Mass Scanning](https://thehackernews.com/2026/07/wordpress-wp2shell-exploitation-grows.html) (The Hacker News)

*You do not get to schedule the exploit, so stop scheduling the patch.*

## Related

- [Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware](/field-notes/2026/07/21/field-note/)
- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)
- [Chrome V8 Zero-Day Exploited as WordPress RCEs Draw 440,000 Attempts](/field-notes/2026/09/04/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*