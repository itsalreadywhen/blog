---
layout: field_note
title: "Barracuda ESG Bug Exploited for Root Access, Third Since November"
date: 2026-12-18
summary: "Barracuda ESG's third exploited bug since November gives attackers root access, a Drupal JSON:API flaw is under attack, and SonicWall SMA 1000 faces suspected exploitation attempts."
description: "Barracuda ESG's third exploited bug since November gives attackers root access, a Drupal JSON:API flaw is under attack, and SonicWall SMA 1000 faces suspected exploitation attempts."
---

## Today's Field Note
Barracuda's Email Security Gateway has its third exploited vulnerability since November. Attackers used CVE-2026-151754, an OS command injection, to get root, delete logs and plant persistent files. CISA added it to [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) alongside Drupal Core CVE-2026-154269, an unauthenticated read of restricted data through the JSON:API module, and Ping Identity PingAM CVE-2026-133146. The Drupal bug is the second Anthropic-found Drupal flaw to come under attack. SonicWall also patched CVE-2026-152654 (CVSS 9.8) on Thursday. It is an authentication bypass in the SMA 1000 management REST API that lets unauthenticated attackers read the appliance configuration and take over the OS, and SonicWall suspects exploitation attempts are already underway.

## Today's Action
- **Barracuda ESG:** Confirm your appliances carry the fix for CVE-2026-151754 per Barracuda's advisory. Then hunt for persistence. Attackers wiped local logs, so check off-box syslog and mail flow records rather than trusting the box.
- **Drupal:** Update core using the fixed release in the Drupal security advisory for CVE-2026-154269. If you can't patch today and don't use JSON:API, disable the module.
- **SonicWall SMA 1000:** Apply the fix for CVE-2026-152654 using the build listed in SonicWall's advisory. Restrict the management console REST API to admin networks only.
- **Assume SMA 1000 configs were read:** If your management API was internet-reachable, rotate the credentials, keys and secrets stored in the appliance configuration.
- **PingAM:** Check Ping Identity's advisory for CVE-2026-133146 and patch. KEV listing means it has been exploited.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-133146**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-133146) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-133146)
- **CVE-2026-151754**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-151754) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-151754)
- **CVE-2026-152654**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-152654) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-152654)
- **CVE-2026-154269**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-154269) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-154269)

## Sources

The reporting this post draws on:

- [New Barracuda ESG vulnerability exploited in zero-day attacks](https://www.bleepingcomputer.com/news/security/barracuda-patches-security-gateway-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [Barracuda Warns of Third Exploited ESG Vulnerability Since November](https://www.securityweek.com/barracuda-warns-of-third-exploited-esg-vulnerability-since-november/) (SecurityWeek)
- [Second Anthropic-Found Drupal Flaw Comes Under Attack](https://www.securityweek.com/second-anthropic-found-drupal-flaw-comes-under-attack/) (SecurityWeek)
- [CISA Flags 21 Flaws Under Active Attack, Including PingAM, Barracuda ESG, and Drupal](https://thehackernews.com/2026/12/cisa-flags-21-flaws-under-active-attack.html) (The Hacker News)
- [CISA Adds Three Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/17/cisa-adds-three-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [SonicWall warns of critical SMA1000 flaw targeted in attacks](https://www.bleepingcomputer.com/news/security/sonicwall-warns-of-critical-sma1000-flaw-targeted-in-attacks/) (Bleeping Computer)
- [SonicWall Fixes SMA 1000 Flaw After Suspected Attacks](https://www.securityweek.com/sonicwall-fixes-sma-1000-flaw-after-suspected-attacks/) (SecurityWeek)
- [SonicWall Warns of Suspected Exploitation Attempts Targeting Critical SMA 1000 Vulnerability](https://thehackernews.com/2026/12/sonicwall-warns-of-suspected.html) (The Hacker News)

*Patch the appliance, then go looking for what the logs no longer say.*

## Related

- [CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day](/field-notes/2026/09/03/field-note/)
- [Real-World Attack Hits Danfoss Refrigeration Controllers](/field-notes/2026/10/13/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*