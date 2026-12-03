---
layout: field_note
title: "Three Critical Flaws Exploited at Once, Including Defender's BlueHammer"
date: 2026-06-30
summary: "Three actively exploited critical flaws hit at once: SimpleHelp CVE-2026-48558, Oracle EBS CVE-2026-46817, and Windows Defender 'BlueHammer,' all with confirmed in-the-wild abuse."
description: "Three actively exploited critical flaws hit at once: SimpleHelp CVE-2026-48558, Oracle EBS CVE-2026-46817, and Windows Defender 'BlueHammer,' all with confirmed in-the-wild abuse."
---

## Today's Field Note
Three maximum-pain flaws are live at once, and none of them are theoretical. CVE-2026-48558, a CVSS 10.0 OIDC auth bypass in SimpleHelp, is being used to drop two fresh stealers (Djinn and TaskWeaver) that hunt SSH keys, crypto wallets, cloud, and AI credentials. In parallel, Oracle E-Business Suite's Payments module is under active attack via CVE-2026-46817 (CVSS 9.8), an unauthenticated takeover that Defused has already observed in the wild. And CISA confirmed ransomware crews are now exploiting the Windows Defender privilege-escalation bug dubbed BlueHammer, previously a zero-day. Remote management tooling, ERP financials, and your endpoint defense layer: pick your patch order, but pick fast.

## Today's Action
- Patch SimpleHelp now for CVE-2026-48558, then rotate every SSH key, API token, and credential any SimpleHelp host could reach. Assume the OIDC bypass means existing sessions are burned.
- Apply Oracle's fix for CVE-2026-46817 on E-Business Suite, and if Payments was internet-facing, hunt for unauthorized transactions and new admin accounts.
- Confirm the Windows Defender BlueHammer patch is deployed fleet-wide; CISA-confirmed ransomware use means privilege escalation is the post-foothold step, not the entry.
- Hunt for Djinn and TaskWeaver indicators: outbound traffic to unknown C2, access to wallet files, `.ssh` directories, and cloud/AI credential stores.
- Cross-check whether your SimpleHelp or EBS instances should be reachable from the internet at all. If yes, fix that too.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-46817**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-46817) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-46817)
- **CVE-2026-48558**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48558) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48558)

## Sources

The reporting this post draws on:

- [Attackers Exploit SimpleHelp CVE-2026-48558 to Deploy TaskWeaver and Djinn Stealer](https://thehackernews.com/2026/06/attackers-exploit-simplehelp-cve-2026.html) (The Hacker News)
- [Oracle E-Business Suite Flaw CVE-2026-46817 Actively Exploited in the Wild](https://thehackernews.com/2026/06/oracle-e-business-suite-flaw-cve-2026.html) (The Hacker News)
- [Hackers now exploit critical Oracle E-Business flaw in attacks](https://www.bleepingcomputer.com/news/security/new-oracle-e-business-suite-flaw-now-exploited-in-attacks/) (Bleeping Computer)
- [Exploitation of Recent Oracle E-Business Suite Vulnerability Begins](https://www.securityweek.com/exploitation-of-recent-oracle-e-business-suite-vulnerability-begins/) (SecurityWeek)

*Three tens and a ransomware crew before lunch. Patch in priority order, not in panic.*

## Related

- [SimpleHelp and Oracle EBS Under Attack as libssh2 PoC Drops](/field-notes/2026/06/29/field-note/)
- [Medtronic Notifies 3.8 Million as Citrix Bleed 2 Feeds Ransomware](/2026/07/05/issue-003/)
- [CISA Sets a Saturday Deadline for the Exploited Oracle EBS Flaw](/field-notes/2026/07/16/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
