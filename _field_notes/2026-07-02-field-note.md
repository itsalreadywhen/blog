---
layout: field_note
title: "SharePoint RCE Joins KEV as Cisco Confirms Unified CM Exploitation"
date: 2026-07-02
summary: "Three active-exploitation items lead today: SharePoint RCE CVE-2026-45659 hits CISA KEV, Cisco confirms Unified CM exploitation, and an unpatched Argo CD flaw threatens full Kubernetes cluster takeover."
description: "Three active-exploitation items lead today: SharePoint RCE CVE-2026-45659 hits CISA KEV, Cisco confirms Unified CM exploitation, and an unpatched Argo CD flaw threatens full Kubernetes cluster takeover."
---

## Today's Field Note
Three things are burning at once, and two of them have patches you should have applied already. CISA added Microsoft SharePoint RCE CVE-2026-45659 (CVSS 8.8, deserialization of untrusted data) to KEV after confirmed exploitation, and Cisco finally admitted attackers are hitting the Unified CM flaw it patched back in early June, a bug with a public PoC out since disclosure. The new one has no fix: Synacktiv's unpatched Argo CD repo-server RCE lets an unauthenticated attacker who can reach the internal port take over an entire Kubernetes cluster, no CVE assigned yet. If your SharePoint and Unified CM boxes are still on old builds, assume you are already in someone's queue. Meanwhile ChocoPoC is trojanizing GitHub PoC repos to hit the researchers reading this, so watch what you clone.

## Today's Action
- Patch Microsoft SharePoint Server for CVE-2026-45659 now, then hunt for w3wp.exe spawning cmd or PowerShell and unexpected ASPX writes.
- Confirm Cisco Unified CM is on the June or later build; if it lagged, treat as potentially compromised and review admin and CLI access logs.
- Restrict Argo CD repo-server network exposure: block the internal port at the network layer and isolate it from untrusted segments until a fix lands.
- Detonate any GitHub PoC in a throwaway VM before running it; ChocoPoC steals browser creds, cookies, and drops a shell.
- Cross-check FortiGate credential hygiene given FortiBleed feeding INC and Lynx: rotate exposed creds and enforce MFA on VPN.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-45659**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-45659) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-45659)

## Sources

The reporting this post draws on:

- [SharePoint RCE CVE-2026-45659 Added to CISA KEV After Active Exploitation](https://thehackernews.com/2026/07/sharepoint-rce-cve-2026-45659-added-to.html) (The Hacker News)
- [FortiBleed Credential Theft Linked to INC and Lynx Ransomware Operations](https://thehackernews.com/2026/07/fortibleed-credential-theft-linked-to.html) (The Hacker News)
- [CISA Warns of Actively Exploited Microsoft SharePoint Vulnerability](https://www.securityweek.com/cisa-warns-of-actively-exploited-microsoft-sharepoint-vulnerability/) (SecurityWeek)
- [New ChocoPoC RAT Targets Vulnerability Researchers via Fake PoC Exploit Repos](https://thehackernews.com/2026/07/new-chocopoc-rat-targets-vulnerability.html) (The Hacker News)

*It's not if your SharePoint is exposed, it's already when.*

## Related

- [Medtronic Notifies 3.8 Million as Citrix Bleed 2 Feeds Ransomware](/2026/07/05/issue-003/)
- [Anubis Affiliates Ride Citrix Bleed 2 Into Ransomware Access](/field-notes/2026/07/03/field-note/)
- [Warlock Ransomware Hits Critical Infrastructure via SharePoint](/field-notes/2026/10/03/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
