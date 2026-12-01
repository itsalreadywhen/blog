---
layout: field_note
title: "AhsayCBS Backup Servers Exploited as NetScaler Patches Another Flaw"
date: 2026-10-09
summary: "Citrix NetScaler (CVE-2026-107406) and AhsayCBS (CVE-2026-105133/105134) are the day's edge-device priorities, with AhsayCBS already under active exploitation."
description: "Citrix NetScaler (CVE-2026-107406) and AhsayCBS (CVE-2026-105133/105134) are the day's edge-device priorities, with AhsayCBS already under active exploitation."
---

## Today's Field Note
Edge boxes are the story again, because they always are. Citrix is urging immediate patching of CVE-2026-107406, a memory overflow in NetScaler ADC and Gateway that can reach RCE or DoS under certain SAML configurations. Meanwhile, two unpatched AhsayCBS backup flaws (CVE-2026-105133, an auth bypass, and CVE-2026-105134, OS command injection) are already being exploited in the wild, which is the exact combination that turns a backup server into an attacker's foothold. Add Cisco's batch of critical NX-OS bugs allowing root-level code execution on Nexus switches, and the pattern is clear: the perimeter and the fabric behind it are both in play this week. Patch availability is not the same as patch applied, and attackers know the gap.

## Today's Action
- Inventory all internet-facing NetScaler ADC and Gateway instances, confirm SAML usage, and apply the CVE-2026-107406 fix now. Rotate sessions and check for post-exploit persistence given NetScaler's history.
- Treat AhsayCBS as compromised until proven otherwise. No vendor patch exists for CVE-2026-105133/105134, so restrict management access to trusted IPs and hunt for anomalous OS commands and new accounts.
- Prioritize the Cisco NX-OS critical advisories on your Nexus switches; schedule emergency maintenance for anything reachable from untrusted segments.
- Pull external exposure reports for all three product families and confirm what is actually listening, not what you think is listening.
- Verify [backup integrity](/rtfm/2026/08/12/backup-integrity-vs-backup-existence/) and isolation specifically, since AhsayCBS sits directly in the recovery path.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-105133**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-105133) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-105133)
- **CVE-2026-105134**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-105134) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-105134)
- **CVE-2026-107406**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-107406) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-107406)

## Sources

The reporting this post draws on:

- [Citrix Patches Critical NetScaler Flaw That Could Enable RCE in SAML Deployments](https://thehackernews.com/2026/10/citrix-patches-critical-netscaler-flaw.html) (The Hacker News)
- [Citrix Urges Immediate Patching of Critical NetScaler Vulnerability](https://www.securityweek.com/citrix-urges-immediate-patching-of-critical-netscaler-vulnerability/) (SecurityWeek)
- [Attackers Exploit AhsayCBS Flaws to Deploy XMRig Miners Disguised as Microsoft Edge](https://thehackernews.com/2026/10/attackers-exploit-ahsaycbs-flaws-to.html) (The Hacker News)
- [Unpatched AhsayCBS Vulnerabilities Exploited in the Wild](https://www.securityweek.com/unpatched-ahsaycbs-vulnerabilities-exploited-in-the-wild/) (SecurityWeek)

*You patched the firewall; the backup server let them in anyway.*

## Related

- [Anthropic Killed Claude's Internet After It Attacked Real Websites](/2026/10/11/issue-017/)
- [NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited](/field-notes/2026/10/05/field-note/)
- [Cisco SD-WAN Manager Zero-Day Lands in KEV in a Rough Day for Edge Gear](/field-notes/2026/10/01/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*