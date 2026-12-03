---
layout: field_note
title: "N-able Pulls N-central Offline After 33 PoC-Backed Bugs Drop"
date: 2026-11-10
summary: "Active exploitation hits Barracuda ESG, OpenSSH (SSHole), and Chrome's eighth zero-day of the year, while N-able pulls N-central offline after 33 PoC-backed bugs drop."
description: "Active exploitation hits Barracuda ESG, OpenSSH (SSHole), and Chrome's eighth zero-day of the year, while N-able pulls N-central offline after 33 PoC-backed bugs drop."
---

## Today's Field Note
Four separate fires today, and all of them already have flames at the door. Attackers are exploiting two patched Barracuda ESG flaws for root, and CISA's KEV additions now include the "SSHole" OpenSSH bug (CVE-2026-123158) being used live to run commands, steal creds, and dig in. Google shipped its eighth Chrome zero-day of 2026 (CVE-2026-125350, a use-after-free in XML, reported anonymously November 6 and already in the wild). Meanwhile N-able yanked its hosted N-central offline and told on-prem customers to shut servers down after a researcher dropped 33 PoC-backed bugs ("Able2Shell") including full takeover. None of this is theoretical, and the N-able situation means your RMM is now an inbound vector.

## Today's Action
- Patch Barracuda ESG immediately and hunt for root-level command execution and new accounts; assume compromise if exposed and unpatched.
- Apply OpenSSH fixes for CVE-2026-123158 (SSHole) now, then review auth logs and authorized_keys for persistence and credential theft.
- Force-update Chrome/Chromium to the build fixing CVE-2026-125350 and confirm restarts actually applied; this is being exploited.
- If you run N-central on-prem, shut it down per N-able guidance until patched; treat the box as fully reachable until you verify otherwise.
- Cross-check today's four KEV additions (GPUStack, FreeSWITCH, IBM Aspera Faspex, OpenSSH) against your inventory and meet the three-day federal clock even if you're not federal.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-123158**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123158) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123158)
- **CVE-2026-125350**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-125350) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-125350)

## Sources

The reporting this post draws on:

- [CISA Warns of Active Exploitation of OpenSSH, GPUStack, FreeSWITCH, and IBM Flaws](https://thehackernews.com/2026/11/cisa-warns-of-active-exploitation-of.html) (The Hacker News)
- [IBM Aspera Faspex, SignalWire FreeSwitch Vulnerabilities Exploited in Attacks](https://www.securityweek.com/ibm-aspera-faspex-signalwire-freeswitch-vulnerabilities-exploited-in-attacks/) (SecurityWeek)
- [Hackers exploit SSHole OpenSSH flaw to breach Linux systems](https://www.bleepingcomputer.com/news/security/hackers-exploit-sshole-openssh-flaw-to-breach-linux-systems/) (Bleeping Computer)
- [Google Issues Chrome Security Update for Eighth Actively Exploited Zero-Day of 2026](https://thehackernews.com/2026/11/google-issues-chrome-security-update.html) (The Hacker News)

*Four doors, all already open. Pick the one closest to your crown jewels and start there.*

## Related

- [SSHole and a SonicWall MFA Bypass Are Both Under Active Attack](/field-notes/2026/11/07/field-note/)
- [Crédit Mutuel Arkéa Lost $133M Through a Compromised Service Provider](/2026/11/08/issue-020/)
- [Chrome V8 Zero-Day Exploited as WordPress RCEs Draw 440,000 Attempts](/field-notes/2026/09/04/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*