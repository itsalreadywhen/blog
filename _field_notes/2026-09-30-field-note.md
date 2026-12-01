---
layout: field_note
title: "NetScaler CVE-2026-88772 Exploited With Public Exploit Details"
date: 2026-09-30
summary: "Citrix NetScaler CVE-2026-88772 is under active exploitation with public exploit details, and Apple CVE-2026-86950 is being weaponized in targeted attacks."
description: "Citrix NetScaler CVE-2026-88772 is under active exploitation with public exploit details, and Apple CVE-2026-86950 is being weaponized in targeted attacks."
---

## Today's Field Note
Citrix NetScaler is on fire again. CVE-2026-88772 (CVSS 9.5), a DTLS memory overflow that hits default configs, is under active exploitation, and Mandiant and GTIG have watched attackers ride it to root, drop WHIPSHOT and SLAPSHOT plus custom web shells, harvest credentials, and pivot inland across government, finance, tech, education, and legal targets in North America and Europe. Technical exploit details are now public, which means the window between "sophisticated actor" and "everyone" is closing fast. Separately, Apple is patching CVE-2026-86950, an out-of-bounds write already weaponized in targeted attacks (read: mercenary spyware territory), so treat your executive and high-risk devices accordingly. These are not theoretical. They are being used against people who look like your users right now.

## Today's Action
- Patch NetScaler ADC and Gateway to the fixed builds for CVE-2026-88772 immediately, then assume compromise on any appliance exposed before patching.
- Hunt NetScaler for web shells, unexpected root processes, and tunneling activity; rotate all credentials and secrets those appliances could touch, and kill active sessions.
- Push the Apple update covering CVE-2026-86950 to all iOS and macOS fleet devices today, prioritizing executives, journalists, and other high-risk profiles.
- Review NetScaler ingress logs for anomalous DTLS traffic and outbound connections dating back several weeks before disclosure.
- Confirm your NetScaler boxes are not sitting in default config with DTLS reachable from the internet, and restrict management interfaces.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-86950**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-86950) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-86950)
- **CVE-2026-88772**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-88772) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-88772)

## Sources

The reporting this post draws on:

- [Citrix NetScaler CVE-2026-88772 Exploit Details Show Pre-Auth Path to Shellcode Execution](https://thehackernews.com/2026/09/citrix-netscaler-cve-2026-88772-exploit.html) (The Hacker News)
- [Hackers exploit Citrix NetScaler zero-day to deploy web shells](https://www.bleepingcomputer.com/news/security/hackers-exploit-citrix-netscaler-zero-day-to-deploy-web-shells/) (Bleeping Computer)
- [Attackers Exploit NetScaler Flaw for Root Access, Deploy WHIPSHOT and SLAPSHOT](https://thehackernews.com/2026/09/attackers-exploit-netscaler-flaw-for.html) (The Hacker News)
- [Government, Finance Orgs Targeted in Weeks-Long NetScaler Zero-Day Attacks](https://www.securityweek.com/government-finance-orgs-targeted-in-weeks-long-netscaler-zero-day-attacks/) (SecurityWeek)

*Patch the skeleton key before someone else finishes copying it.*

## Related

- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)
- [ShinyHunters Retools Its Oracle PeopleSoft Exploit](/field-notes/2026/09/28/field-note/)
- [NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited](/field-notes/2026/10/05/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*