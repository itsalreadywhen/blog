---
layout: field_note
title: "4EverAble2Shell Exploited Within Hours of Its PoC Release"
date: 2026-11-13
summary: "N-able N-central zero-day 4EverAble2Shell is under active exploitation within hours of PoC release, while Check Point gateways face destructive root-level attacks via PHP2Shell and CVE-2026-123039."
description: "N-able N-central zero-day 4EverAble2Shell is under active exploitation within hours of PoC release, while Check Point gateways face destructive root-level attacks via PHP2Shell and CVE-2026-123039."
---

## Today's Field Note
Two edge-device stories are converging into the same bad week. A researcher dropped another pair of N-central exploits (4EverAble2Shell, Agent2Shell), and attackers were exploiting 4EverAble2Shell within hours of the PoC, hitting at least 21 servers, 19 of them already running Hotfix 2. That last detail matters: patching did not save them, and N-able is now restricting features and integrations as a stopgap, which tells you how confident they are in the fix. Separately, Check Point confirmed a zero-day, CVE-2026-123039, chained with PHP2Shell for root on Gaia OS, used in destructive attacks against Israeli organizations that wiped ESXi files. These are internet-facing boxes that run your remote management and your perimeter. Treat both as assume-breach until you have eyes on them.

## Today's Action
- Inventory every N-central server now, confirm Hotfix 2 status and that the Legacy API is turned off and off the internet, and hunt for cryptominer activity and unexpected root processes even on patched systems.
- Honor N-able's feature and integration restrictions rather than re-enabling them for convenience; they exist because the fix is not fully trusted.
- Apply Check Point's emergency hotfixes for the Gaia OS root flaw and PHP2Shell, then review gateways for TSGA backdoor artifacts and signs of ESXi file tampering.
- Pull and preserve logs from both platforms before rotating any credentials or tokens tied to the management plane.
- Given MSP targeting (see also SCKit in ScreenConnect), isolate management consoles from general network access and enforce MFA on all technician accounts.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-123039**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123039) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123039)

## Sources

The reporting this post draws on:

- [Hackers Exploit PHP2Shell Flaws in Check Point Gateways to Deploy TSGA Backdoor and Wipe ESXi Files](https://thehackernews.com/2026/11/hackers-exploit-php2shell-flaws-in.html) (The Hacker News)
- [PHP2Shell Exploited in Destructive Check Point Gateway Attacks](https://www.securityweek.com/php2shell-exploited-in-destructive-check-point-gateway-attacks/) (SecurityWeek)
- [Check Point gateways hacked via PHP2Shell to deploy VMware ESXi wiper](https://www.bleepingcomputer.com/news/security/check-point-gateways-hacked-via-php2shell-to-deploy-vmware-esxi-wiper/) (Bleeping Computer)
- [SCKit Malware Turns ScreenConnect Support Sessions Into Potential MSP Attack Paths](https://thehackernews.com/2026/11/sckit-malware-targets-screenconnect.html) (The Hacker News)

*Your patch cadence assumes the vendor got it right. Sometimes the vendor is guessing too.*

## Related

- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [Check Point Gateways Exploited to Wipe ESXi Hosts](/field-notes/2026/11/14/field-note/)
- [N-central, RouterOS and ScreenConnect All Under Active Attack](/field-notes/2026/09/07/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*