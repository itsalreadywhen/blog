---
layout: field_note
title: "Check Point Gateways Exploited to Wipe ESXi Hosts"
date: 2026-11-14
summary: "Check Point gateways are being exploited via PHP2Shell to wipe ESXi hosts, and PostgreSQL patched a 22-year-old RCE bug with a public CVE."
description: "Check Point gateways are being exploited via PHP2Shell to wipe ESXi hosts, and PostgreSQL patched a 22-year-old RCE bug with a public CVE."
---

## Today's Field Note
Two items worth your attention before you clock out. Attackers are hitting vulnerable Check Point Security Gateways with PHP2Shell, landing on the appliance, then pivoting to VMware ESXi hosts to deploy a wiper. This is not ransomware with a payment path, it is destruction, so there is no negotiation and no decryptor waiting at the end. Separately, PostgreSQL shipped fixes for 52 flaws including CVE-2026-6460 (CVSS 8.8), a type-confusion bug that lets any user who can create objects run code with the OS rights of the database process, a latent problem sitting quietly for 22 years. The Check Point activity is the one that ends your week badly if you ignore it.

## Today's Action
- Confirm your Check Point Security Gateways are patched to current and audit for PHP2Shell indicators and unexpected web shells on gateway appliances.
- Treat ESXi as a blast radius: verify management interfaces are isolated, lockdown mode is on, and you have tested, offline backups of VM datastores.
- Patch PostgreSQL to the fixed release now, and remember CVE-2026-6460 is not fully closed until you rebuild any C-language extensions on the server.
- Revoke unnecessary CREATE privileges on PostgreSQL instances to shrink the set of users who can trigger the flaw.
- Review gateway-to-hypervisor network paths and kill any route that lets a compromised perimeter device reach ESXi directly.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-6460**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-6460) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-6460)

## Sources

The reporting this post draws on:

- [Hackers Exploit PHP2Shell Flaws in Check Point Gateways to Deploy TSGA Backdoor and Wipe ESXi Files](https://thehackernews.com/2026/11/hackers-exploit-php2shell-flaws-in.html) (The Hacker News)
- [Check Point gateways hacked via PHP2Shell to deploy VMware ESXi wiper](https://www.bleepingcomputer.com/news/security/check-point-gateways-hacked-via-php2shell-to-deploy-vmware-esxi-wiper/) (Bleeping Computer)
- [PostgreSQL Patches 52 Flaws, Including 22-Year-Old Bug Enabling Authenticated RCE](https://thehackernews.com/2026/11/postgresql-patches-52-flaws-including.html) (The Hacker News)
- [PHP2Shell Exploited in Destructive Check Point Gateway Attacks](https://www.securityweek.com/php2shell-exploited-in-destructive-check-point-gateway-attacks/) (SecurityWeek)

*Wipers do not send invoices. Patch like you believe that.*

## Related

- [4EverAble2Shell Exploited Within Hours of Its PoC Release](/field-notes/2026/11/13/field-note/)
- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [Tabletop Exercises That Aren't Checkbox Drills](/rtfm/2026/11/04/tabletop-exercises-that-aren-t-checkbox-drills/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*