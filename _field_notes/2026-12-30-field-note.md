---
layout: field_note
title: "Update iPhones to iOS 27.3.1 as P7 Stealer Hides Servers in Logos"
date: 2026-12-30
summary: "Update iPhones against the P7 stealer, remove exploited UI-TARS MCP packages, patch CISA-listed GLPI and Nu Html Checker flaws, lock down CAREL boss supervisors, and fix Apache Syncope."
description: "Update iPhones against the P7 stealer, remove exploited UI-TARS MCP packages, patch CISA-listed GLPI and Nu Html Checker flaws, lock down CAREL boss supervisors, and fix Apache Syncope."
---

## Today's Field Note
P7, an iPhone stealer delivered by an exploit kit, takes passwords, wallet data and WeChat messages; iVerify says it now reads its server list from brand logos in cloud buckets. iVerify sees thousands of iPhones in over 90 countries and territories sending data to those servers. Alibaba's and Tencent's buckets were still online on December 28, so update and block on your side. VulnCheck also says attackers are exploiting UI-TARS MCP servers, and no fixed npm package exists.

## Today's Action
- **iPhones:** Update to iOS 27.3.1, or iOS 18.7.13 where iOS 27 won't run; the oldest models need iOS 16.7.16 or 15.8.8. Block iVerify's listed C2 servers and exact bucket hostnames, then search DNS logs for them back to June 19. ([full story](/wire/2026/12/30/0857-iphone-stealer-p7-hides-its-c2-server-list-inside-stolen-bra/))
- **ByteDance UI-TARS-desktop MCP servers:** Remove @agent-infra/mcp-server-commands and @agent-infra/mcp-server-filesystem (CVE-2026-81735). Pluto Security says npm 1.2.29 lacks the fix, and binding to 127.0.0.1 still leaves them open to DNS rebinding from malicious pages. Check exposed hosts for unexpected server child processes. ([full story](/wire/2026/12/29/1552-bytedance-ui-tars-mcp-servers-under-attack-vulncheck-says/))
- **GLPI:** CISA lists two exploited flaws (deadline January 1). Update GLPI (no-login session-file bug) and its GenericObject plugin (PHP injection needing object-type edit rights, though chained to skip them); fixed versions are in the vendor advisories. Then check for compromise. ([full story](/wire/2026/12/29/1855-cisa-flags-exploited-flaws-in-nu-html-checker-glpi-and-carel/))
- **Nu Html Checker:** Update to 26.12.22 to fix an exploited no-login command execution flaw (CISA deadline January 1); meanwhile, block untrusted clients. Rotate credentials the checker could read; check for compromise. ([full story](/wire/2026/12/29/1855-cisa-flags-exploited-flaws-in-nu-html-checker-glpi-and-carel/))
- **CAREL boss supervisors:** CISA says attackers exploited predictable built-in credentials on the web interface. Keep those interfaces off untrusted networks and check for compromise. ([full story](/wire/2026/12/29/1855-cisa-flags-exploited-flaws-in-nu-html-checker-glpi-and-carel/))
- **Apache Syncope:** Upgrade to 4.1.5 or 4.2.0 (CVE-2026-149407). On any version, remove the ConnId CMD connector JAR from the bundles directory if present, then restart all Core instances. A public Syncope demo handing out admin logins let an intruder into some ASF systems and backups. Check your instances for compromise. ([full story](/wire/2026/12/30/0355-apache-software-foundation-says-intruder-reached-backups-via/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 30:** Adobe Experience Manager (CVE-2025-54249), Grafana (CVE-2025-4123), Liferay Portal and DXP (CVE-2024-25608), Google Chromium (CVE-2024-3157)
- **Thursday, December 31:** Rocket Software Rocket Terminal Emulator (CVE-2026-155261), SonicWall SMA1000 Appliances (CVE-2026-152654), Six Apart Movable Type (CVE-2026-139968)
- **Friday, January 1:** Validator Nu.Validator (CVE-2026-161211), Acronis Backup (2 flaws), CAREL boss Supervisors (CVE-2026-149358), pluginsGLPI GenericObject (CVE-2026-52728), GLPI Project / Teclib GLPI (CVE-2020-15175)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-149407**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-149407) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-149407)
- **CVE-2026-81735**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-81735) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-81735)

## Sources

The reporting this post draws on:

- [Thousands of iPhones Infected With Malware That Reads C2 Addresses Hidden in Brand Logos](https://thehackernews.com/2026/12/thousands-of-iphones-infected-with.html) (The Hacker News)
- [Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages](https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html) (The Hacker News)
- [Remote code execution in the checker service through request-supplied schemas · Advisory · validator/validator · GitHubmavennpm](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr) (github.com)
- [Apache Software Foundation Security Notice - Apache Infrastructure Website](https://infra.apache.org/blog/security-notice-2026.html) (infra.apache.org)
- [iPhone Stealer Hides Its Server List in Nike and Facebook Logos](https://www.iverify.com/blog/iphone-stealer-hides-server-list-nike-facebook-telegram-logos) (iverify.com)
- [Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials](https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html) (The Hacker News)

*Patch first, admire the logos later.*

## Related

- [Halo Says Attackers Are Exploiting self-hosted HaloPSA Servers](/field-notes/2026/12/29/field-note/)
- [Warn Staff About FaceStealer's Fake audio-fix Video Call Lure](/field-notes/2026/12/27/field-note/)
- [Cisco ASA's Perfect-10 VPN Bug Is Already Being Exploited](/2026/12/20/issue-026/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*