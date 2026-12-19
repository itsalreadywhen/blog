---
layout: field_note
title: "Microsoft's Agent Framework PyPI Package Poisoned to Steal Cloud Creds"
date: 2026-11-18
summary: "The Perforce Puppet RCE (CVE-2026-115731) is under active exploitation and Java4Shell (CVE-2026-114938) needs patching before it follows, while a supply-chain poisoning of Microsoft's agent-framework PyPI package steals cloud creds on every Python start."
description: "The Perforce Puppet RCE (CVE-2026-115731) is under active exploitation and Java4Shell (CVE-2026-114938) needs patching before it follows, while a supply-chain poisoning of Microsoft's agent-framework PyPI package steals cloud creds on every Python start."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first said Java4Shell was being exploited and listed in KEV. Neither was true when it ran.*

## Today's Field Note

One RCE is already being exploited, a second has a public demonstration, and they hit things you almost certainly run. CVE-2026-114938 (Java4Shell, CVSS 8.1) is an OpenJDK out-of-bounds write that Calif demonstrated against Jira, Jenkins, Confluence, and Keycloak on AVX-512 VBMI capable x86-64 chips. VulnCheck notes real-world RCE takes per-target work, and it is not in KEV. CISA did add CVE-2026-115731, the Perforce Puppet flaw (CVSS 9.4) where any CA-signed agent cert yields code execution on the server. Separately, Microsoft's agent-framework PyPI package was trojanized (versions 1.26.1 and 1.26.2, pushed 33 minutes apart on Nov 17) to run a credential stealer on every Python start. Patch the two, purge the third.

## Today's Action

- Patch Java4Shell per vendor: update Jira, Confluence, Jenkins, and Keycloak now, and inventory any JDK 17.0.6+ on AVX-512 VBMI hardware. OpenJDK fixes are out.
- Apply the Perforce Puppet update for CVE-2026-115731 and rotate/revoke agent certificates issued by your CA; treat any CA-signed cert as a potential foothold.
- Pin agent-framework below 1.26.1, rip out 1.26.1/1.26.2 from any environment, and rotate every cloud credential reachable from hosts that installed them.
- Hunt for outbound beacons from CI/build boxes and Python runtime starts post-Nov 17; the stealer fires on every Python start, imported or not.
- Puppet is in KEV with a December 1 federal deadline. Java4Shell is not listed. Patch it anyway.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-114938**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-114938) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-114938)
- **CVE-2026-115731**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-115731) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-115731)

## Sources

The reporting this post draws on:

- [Java4Shell Flaw (CVE-2026-114938) Enables Pre-Auth RCE in Jira, Jenkins, Keycloak and More](https://thehackernews.com/2026/11/java4shell-cve-2026-114938-enables-pre.html) (The Hacker News)
- [Critical Perforce Puppet RCE Exploited in Attacks](https://www.securityweek.com/critical-perforce-puppet-rce-exploited-in-attacks/) (SecurityWeek)
- [Oracle to Patch 11 Java Flaws Today as Critical OpenJDK RCE (CVE-2026-114938) Report Emerges](https://thehackernews.com/2026/11/oracle-to-patch-11-java-flaws-today-as.html) (The Hacker News)
- [Hackers Exploiting Critical Puppet RCE Flaw Affecting Enterprise Management Servers](https://thehackernews.com/2026/11/hackers-exploiting-critical-puppet-rce.html) (The Hacker News)

*The cert was trusted. That was the problem.*

## Related

- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)
- [nginx2root and Apache Roller Open Unauthenticated RCE Paths](/field-notes/2026/11/19/field-note/)
- [Atlassian's CVE-2026-21589 Hits Jira, Confluence and Bitbucket](/field-notes/2026/10/07/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*