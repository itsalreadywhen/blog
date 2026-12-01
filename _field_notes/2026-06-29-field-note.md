---
layout: field_note
title: "SimpleHelp and Oracle EBS Under Attack as libssh2 PoC Drops"
date: 2026-06-29
summary: "Active exploitation hits SimpleHelp (CVE-2026-48558) and Oracle EBS (CVE-2026-46817), while a public PoC drops for the libssh2 client flaw CVE-2026-55200."
description: "Active exploitation hits SimpleHelp (CVE-2026-48558) and Oracle EBS (CVE-2026-46817), while a public PoC drops for the libssh2 client flaw CVE-2026-55200."
---

## Today's Field Note
Three things worth your attention, all already in motion. Attackers are exploiting CVE-2026-48558 in SimpleHelp to drop Djinn Stealer, a cross-platform infostealer hitting Windows, macOS, and Linux — RMM tools remain a favorite because compromising one gets you everyone downstream. Separately, Oracle E-Business Suite's CVE-2026-46817 is now under active attack per Defused, the kind of financial-app flaw that doesn't stay quiet. And a public PoC just landed for CVE-2026-55200, a critical libssh2 client-side memory corruption bug (CVSS 9.2) where a malicious *server* can pop your *client* with no credentials and no interaction — every release through 1.11.1 is affected, which is a lot of embedded surface area.

## Today's Action
- Patch SimpleHelp immediately and hunt for Djinn Stealer indicators; review RMM logs for unexpected sessions and downstream deployments since disclosure.
- Apply Oracle's fix for CVE-2026-46817 on all EBS financial instances; if you can't patch today, restrict external access and watch for anomalous EBS activity.
- Inventory everything linking libssh2 ≤1.11.1 — including embedded and vendored copies — and prioritize updates for any client that connects to untrusted SSH endpoints.
- Treat outbound SSH from build agents, scanners, and automation as the new risk vector for CVE-2026-55200; inbound is no longer the only exposure.
- Pull the SimpleHelp and Oracle CVEs into your emergency change queue; both have moved from disclosure to exploitation faster than a normal patch cycle tolerates.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-46817** — [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-46817) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-46817)
- **CVE-2026-48558** — [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48558) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48558)
- **CVE-2026-55200** — [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-55200) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-55200)

## Sources

The reporting this post draws on:

- [Attackers Exploit SimpleHelp CVE-2026-48558 to Deploy TaskWeaver and Djinn Stealer](https://thehackernews.com/2026/06/attackers-exploit-simplehelp-cve-2026.html) (The Hacker News)
- [Oracle E-Business Suite Flaw CVE-2026-46817 Actively Exploited in the Wild](https://thehackernews.com/2026/06/oracle-e-business-suite-flaw-cve-2026.html) (The Hacker News)
- [Public PoC Released for Critical libssh2 CVE-2026-55200 Client-Side SSH Flaw](https://thehackernews.com/2026/06/public-poc-released-for-critical.html) (The Hacker News)
- [Hackers now exploit critical Oracle E-Business flaw in attacks](https://www.bleepingcomputer.com/news/security/new-oracle-e-business-suite-flaw-now-exploited-in-attacks/) (Bleeping Computer)

*It's already when. Patch like it.*

## Related

- [Three Critical Flaws Exploited at Once, Including Defender's BlueHammer](/field-notes/2026/06/30/field-note/)
- [Russia Targets Signal Backups While AI Runs the Malware](/2026/06/29/issue-001/)
- [Medtronic Notifies 3.8 Million as Citrix Bleed 2 Feeds Ransomware](/2026/07/05/issue-003/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
