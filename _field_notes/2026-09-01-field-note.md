---
layout: field_note
title: "PaperCut Zero-Days Hit KEV as Artifactory Bypass Is Exploited"
date: 2026-09-01
summary: "PaperCut NG/MF zero-days (CVE-2026-82078, CVE-2026-81578) are now in CISA KEV and driving data theft, while JFrog Artifactory auth bypass CVE-2026-82329 is under active exploitation days after disclosure."
description: "PaperCut NG/MF zero-days (CVE-2026-82078, CVE-2026-81578) are now in CISA KEV and driving data theft, while JFrog Artifactory auth bypass CVE-2026-82329 is under active exploitation days after disclosure."
---

## Today's Field Note

Two print servers and a package registry are the story today, and all three are the kind of software that sits quietly in the middle of everything. PaperCut NG and MF zero-days (CVE-2026-82078 and CVE-2026-81578) have escalated from patched flaws to active intrusions with confirmed data theft, and CISA has added both to the KEV catalog. Separately, JFrog Artifactory's authentication bypass CVE-2026-82329 is being exploited in the wild, exploitation starting just days after public disclosure, which is roughly how long it takes attackers to read a changelog. Artifactory is a supply-chain chokepoint: a foothold there means access to your build artifacts and credentials, far beyond one box. None of this is exotic, which is exactly why it works.

## Today's Action

- Patch PaperCut NG/MF now and treat any unpatched instance as already compromised; hunt for reverse-tunnel activity and unexpected admin sessions before you close the door.
- Upgrade JFrog Artifactory to the fixed release addressing CVE-2026-82329, and rotate any tokens, API keys, or CI/CD credentials that instance could reach.
- Confirm both PaperCut CVEs against your KEV-driven remediation SLA; the federal deadline is your excuse to move today.
- Pull PaperCut and Artifactory management interfaces off the public internet entirely, then verify with an external scan rather than a config review.
- Review build pipeline logs for anomalous artifact pulls or new service accounts created around the disclosure window.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-81578**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-81578) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-81578)
- **CVE-2026-82078**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-82078) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-82078)
- **CVE-2026-82329**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-82329) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-82329)

## Sources

The reporting this post draws on:

- [Hackers exploit critical JFrog Artifactory flaw to forge admin tokens](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-jfrog-artifactory-flaw-to-forge-admin-tokens/) (Bleeping Computer)
- [Critical JFrog Artifactory Vulnerability Reportedly Exploited in the Wild](https://www.securityweek.com/critical-jfrog-artifactory-vulnerability-reportedly-exploited-in-the-wild/) (SecurityWeek)
- [Attackers Exploit Critical JFrog Artifactory Flaw to Mint Admin Tokens Days After Disclosure](https://thehackernews.com/2026/09/attackers-exploit-critical-jfrog.html) (The Hacker News)
- [PaperCut Exploitation Escalates to Active Intrusions](https://www.securityweek.com/papercut-exploitation-escalates-to-active-intrusions/) (SecurityWeek)

*Patch Tuesday is a schedule; exploitation is not.*

## Related

- [NetScaler Bypass and a PaperCut RCE Chain Are Hitting Schools](/field-notes/2026/09/05/field-note/)
- [Alleged IDScan Leak Dumps 153 Million Driver's License Scans](/2026/09/06/issue-012/)
- [Fire Ant Is Inside Cisco IOS XR Routers and TACACS Servers](/field-notes/2026/08/31/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*