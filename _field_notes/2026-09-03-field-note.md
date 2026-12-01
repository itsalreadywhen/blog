---
layout: field_note
title: "CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day"
date: 2026-09-03
summary: "CISA flags seven exploited flaws including a 10.0 SonicWall SMA 1000 SSRF zero-day, while JFrog Artifactory and Sangoma Switchvox are under active exploitation."
description: "CISA flags seven exploited flaws including a 10.0 SonicWall SMA 1000 SSRF zero-day, while JFrog Artifactory and Sangoma Switchvox are under active exploitation."
---

## Today's Field Note
The edge is on fire again, same as always. CISA added seven bugs to KEV, led by CVE-2026-83548, a CVSS 10.0 SSRF in SonicWall SMA 1000 that unauthenticated attackers are using for RCE, the third round of SMA 1000 zero-days this summer alone. Separately, CVE-2026-82329 in JFrog Artifactory is being exploited to forge admin tokens, meaning your build pipeline and artifact repo may already belong to someone else. And CVE-2026-9586 in Sangoma Switchvox, an unauthenticated SQLi, is dropping reverse shells on VoIP boxes right now. None of these need credentials, all three are internet-facing, and the patches exist. This is a triage day, not a planning day.

## Today's Action
- Patch SonicWall SMA 1000 immediately for CVE-2026-83548, and hunt for SSRF-driven RCE indicators before assuming you were fast enough.
- Update JFrog Artifactory against CVE-2026-82329, then audit admin tokens and access tokens for anything you did not create.
- Patch Sangoma Switchvox for CVE-2026-9586 and review VoIP hosts for reverse shells and unexpected outbound connections.
- Work all seven CISA KEV additions from Wednesday, including the four not named here, and confirm none of them touch your edge.
- Pull internet-facing management interfaces (SonicWall, Artifactory, Switchvox) off the open internet or behind a VPN where feasible.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-82329**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-82329) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-82329)
- **CVE-2026-83548**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-83548) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-83548)
- **CVE-2026-9586**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-9586) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-9586)

## Sources

The reporting this post draws on:

- [Sangoma Switchvox Vulnerabilities Exploited in the Wild](https://www.securityweek.com/sangoma-switchvox-vulnerabilities-exploited-in-the-wild/) (SecurityWeek)
- [Attackers Exploit Two SonicWall SMA 1000 Zero-Days That May Form an Attack Chain](https://thehackernews.com/2026/09/attackers-exploit-two-sonicwall-sma.html) (The Hacker News)
- [Hackers exploit Sangoma Switchvox flaw to deploy reverse shells](https://www.bleepingcomputer.com/news/security/hackers-exploit-sangoma-switchvox-flaw-to-deploy-reverse-shells/) (Bleeping Computer)
- [Hackers exploit critical JFrog Artifactory flaw to forge admin tokens](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-jfrog-artifactory-flaw-to-forge-admin-tokens/) (Bleeping Computer)

*Patch the edge or the edge patches you.*

## Related

- [Alleged IDScan Leak Dumps 153 Million Driver's License Scans](/2026/09/06/issue-012/)
- [SonicWall SMA1000 Zero-Days Chained for Unauthenticated RCE](/field-notes/2026/09/02/field-note/)
- [PaperCut Zero-Days Hit KEV as Artifactory Bypass Is Exploited](/field-notes/2026/09/01/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*