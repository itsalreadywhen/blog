---
layout: field_note
title: "Dagster PyPI Releases 1.13.36 and 0.29.36 Carry a Credential Stealer"
date: 2027-01-02
summary: "Strip Dagster 1.13.36 and 0.29.36 from PyPI installs and rotate secrets, finish iPhone and iPad updates against the d0wnp0ur Safari kit, and rotate credentials typed into Zap steps."
description: "Strip Dagster 1.13.36 and 0.29.36 from PyPI installs and rotate secrets, finish iPhone and iPad updates against the d0wnp0ur Safari kit, and rotate credentials typed into Zap steps."
---

## Today's Field Note
An attacker published 16 official Dagster packages as 1.13.36 and 0.29.36 on PyPI on January 2. Their .pth file runs a stealer at every Python start, even without importing Dagster, and ships secrets to a public ntfy.sh topic. PyPI removed the files, but direct download links still worked at 15:16 UTC. Because pip is Python too, the file goes before pip does.

## Today's Action
- **Dagster (PyPI):** Delete _dagster_runtime.pth with shell tools before running any Python, pip included. Then set DG_RT_OFF=1, remove every 1.13.36 and 0.29.36 package, install 1.13.35 (integrations 0.29.35), drop those versions from lockfiles, and rotate every secret the environment could read. ([full story](/wire/2027/01/02/1548-dagster-pypi-releases-carry-stealer-that-runs-when-python-st/))
- **iPhones and iPads:** iVerify says attackers are testing the d0wnp0ur Safari exploit kit on live websites, where a visit can be enough (CVE-2026-132519, CVE-2026-113897). It is unreliable and targets Safari cookies. Update version 27 devices to 27.3.1 or later, iPadOS 26 to 26.7.4 or later, and other versions per Apple's advisory. Restrict devices on 27.0 through 27.2.1 until updated and check them for compromise. ([full story](/wire/2027/01/01/2028-attackers-test-safari-exploit-kit-for-iphones-on-live-websit/))
- **Zapier:** An intruder used a staff account to query Zapier's customer records and Zap configurations from March 30 to July 27, 2026. Treat credentials typed into Zap steps as exposed. Zapier sees no evidence App Connections credentials were affected. Check paused and deleted Zaps too; the cleanup tool skips deleted Zaps and older versions. Rotate the credentials, move Zaps to App Connections before revoking old keys, and audit third-party logs. ([full story](/wire/2027/01/02/0136-zapier-says-intruder-used-staff-account-to-query-customer-da/))
- **Qt 5.9 through 6.12.1:** An on-path attacker holding a trusted certificate named for another IPv6 address or a company can impersonate the server. No upstream fix as of December 31; apply Mohammed al-Ramadany's patch or a distribution build carrying it (OpenBSD, NixOS) and confirm your branch has it. ([full story](/wire/2027/01/01/2028-qt-tls-certificate-check-can-be-bypassed-for-ipv6-connection/))
- **Virginia state agency staff:** Report cyber incidents and threats to the Commonwealth's Cyber Center, as Governor Spanberger's December 31 emergency order requires. ([full story](/wire/2027/01/02/0136-virginia-declares-cyber-state-of-emergency-after-attacks-on/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Saturday, January 2:** PaperCut MF (CVE-2026-160619), Broadcom VMware vCenter (CVE-2026-149566), Trellix HX Console (3 flaws), PaperCut NG/MF (CVE-2026-94182)
- **Sunday, January 3:** Halo Service Solutions HaloPSA (CVE-2026-160777)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-113897**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-113897) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-113897)
- **CVE-2026-132519**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-132519) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-132519)

## Sources

The reporting this post draws on:

- [Dagster PyPI Compromise: 16 Packages Ship a Credential Stealer](https://safedep.io/blog/dagster-pypi-compromise) (safedep.io)
- [d0wnp0ur: Attackers Build an iOS 27 Exploit Kit Live](https://www.iverify.com/blog/attackers-build-d0wnp0ur-ios-27-exploit-kit) (iverify.com)
- [Security Bulletin December 31, 2026: Unauthorized access to internal analytics tool](https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool) (help.zapier.com)
- [Qt 5.9 to 6.12.1: TLS certificate check can be bypassed for IPv6 addresses](https://seclists.org/oss-sec/2026/q4/1425) (oss-security)
- [Virginia declares state of emergency over escalating AI cyberattacks](https://www.bleepingcomputer.com/news/security/virginia-declares-state-of-emergency-over-escalating-ai-cyberattacks/) (Bleeping Computer)
- [(SECURITY) 16 dagster packages on PyPI compromised (1.13.36 / 0.29.36): credential stealer runs on every Python start via .pth · Issue #34734 · dagster-io/dagster · GitHub](https://github.com/dagster-io/dagster/issues/34734) (github.com)
- [First-known exploit chain against Apple’s iOS 27 has some unusual features](https://cyberscoop.com/d0wnp0ur-ios-27-safari-exploit-kit-active-attacks-iverify/) (CyberScoop)
- [qt{5,6}.qtbase: fix certificate check for IPv6 addresses by LeSuisse · Pull Request #609911 · NixOS/nixpkgs · GitHub](https://github.com/NixOS/nixpkgs/pull/609911) (github.com)

*Python runs your startup files before it runs your doubts.*

## Related

- [Foxit Admin Console Customers Should Revoke Entra App Secrets](/field-notes/2027/01/01/field-note/)
- [Exploited Trellix HX Console Flaws Need Patching and a Hunt](/field-notes/2026/12/31/field-note/)
- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*