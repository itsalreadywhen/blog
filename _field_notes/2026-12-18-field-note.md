---
layout: field_note
title: "Barracuda ESG Bug Exploited for Root Access, Third Since November"
date: 2026-12-18
summary: "Barracuda ESG's third exploited bug since November gives attackers root access, a Drupal JSON:API flaw is under attack, and SonicWall SMA 1000 faces suspected exploitation attempts."
description: "Barracuda ESG's third exploited bug since November gives attackers root access, a Drupal JSON:API flaw is under attack, and SonicWall SMA 1000 faces suspected exploitation attempts."
last_modified_at: 2026-12-18 20:00:00 +00:00
---

*Correction, December 18: This note first overstated the SonicWall flaw. Exploitation of customer systems is unconfirmed, and taking over the device needs SSH to be reachable.*

## Today's Field Note
Barracuda's Email Security Gateway has its third exploited vulnerability since November. Attackers used CVE-2026-151754, an OS command injection, to get root, delete logs and plant persistent files. CISA added it to [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) alongside Drupal Core CVE-2026-154269, an unauthenticated read of restricted data through the JSON:API module, and Ping Identity PingAM CVE-2026-133146. The Drupal bug is the second Anthropic-found Drupal flaw to come under attack. SonicWall also patched CVE-2026-152654 (CVSS 9.8) on Thursday. It is an authentication bypass in the SMA 1000 management REST API that lets unauthenticated attackers read the appliance configuration and, where SSH is reachable, possibly take over the OS. SonicWall reports suspected exploitation attempts, none confirmed on customer systems.

## Today's Action
- **Barracuda ESG:** Confirm 9.4.0.033 or later. Auto-patching misses appliances without it enabled; 9.1.x or older must upgrade first. Can't patch? Restrict the web interface to trusted networks. Patching won't undo attacker changes: hunt for unexpected files, scheduled tasks and log gaps via off-box syslog and mail flow records, and call Barracuda Support if compromised.
- **Drupal:** Update core: 10.6.24 for Drupal 10, otherwise the fix in Drupal's CVE-2026-154269 advisory. Drupal Steward blocks only some vectors. Can't patch and don't use JSON:API? Disable the module.
- **SonicWall SMA 1000:** Upgrade to 12.4.3-04052 (platform-hotfix) or later; 12.5.x is unaffected. Limit management (TCP 8443) and SSH (TCP 22) to admin addresses only.
- **Exposed SMA 1000 management?** Check for unfamiliar API requests, config exports, unknown SSH authorized keys, new accounts or tasks, then rotate credentials and secrets stored in the config.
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