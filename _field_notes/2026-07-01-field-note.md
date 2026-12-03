---
layout: field_note
title: "Langflow RCE Exploited While an Azure CLI Password Spray Runs"
date: 2026-07-01
summary: "Active exploitation of Langflow RCE (CVE-2026-33017) and an ongoing Azure CLI password spray dominate today, alongside a batch of max-severity Adobe ColdFusion patches."
description: "Active exploitation of Langflow RCE (CVE-2026-33017) and an ongoing Azure CLI password spray dominate today, alongside a batch of max-severity Adobe ColdFusion patches."
---

## Today's Field Note

Three things worth your attention today, and none of them are the Chrome 382-fix pile-on (patch it, move on). First, Langflow's unauthenticated RCE (CVE-2026-33017, CVSS 9.3) is under active exploitation, with attackers scanning exposed AI app endpoints and dropping Monero miners. That is the entry-level payload, so assume the crypto miner is just the tenant who showed up first. Second, Huntress is tracking a live Azure CLI password spray out of LSHIY LLC infrastructure (2a0a:d683::/32, AS32167): 81 million-plus attempts, at least 78 accounts already compromised between June 12 and 26. Third, Adobe shipped seven max-severity (10/10) fixes for ColdFusion and Campaign Classic, all arbitrary code execution. ColdFusion is a perennial ransomware on-ramp, and the PoC gap on these never lasts long.

## Today's Action

- Inventory internet-facing Langflow instances now and patch to a fixed release; if you cannot patch today, pull them behind auth or off the internet entirely.
- Block the LSHIY range 2a0a:d683::/32 (AS32167) at the edge, then audit Azure sign-in logs for successful auth from that space and force resets on any hit.
- Enforce MFA and conditional access on all Azure/Entra accounts, and disable legacy or CLI-based auth paths where you can.
- Apply the Adobe ColdFusion and Campaign Classic patches for the seven CVSS 10 flaws; ColdFusion goes to the front of the queue.
- Hunt Langflow hosts for XMRig and unexpected outbound Monero traffic before assuming the miner was the only guest.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-33017**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-33017) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-33017)

## Sources

The reporting this post draws on:

- [Adobe Patches Critical ColdFusion, Campaign Classic Vulnerabilities](https://www.securityweek.com/adobe-patches-critical-coldfusion-campaign-classic-vulnerabilities/) (SecurityWeek)
- [Langflow RCE Exploited to Deploy Monero Miner on Exposed AI App Endpoints](https://thehackernews.com/2026/06/langflow-rce-exploited-to-deploy-monero.html) (The Hacker News)
- [Adobe patches seven max severity ColdFusion, Campaign flaws](https://www.bleepingcomputer.com/news/security/adobe-patches-seven-max-severity-coldfusion-campaign-flaws/) (Bleeping Computer)
- [Massive Password Spray Campaign Targeting Azure CLI](https://www.securityweek.com/massive-password-spray-campaign-targeting-azure-cli/) (SecurityWeek)

*Patch the front door before you argue about the drapes.*

## Related

- [GhostLock: A 15-Year-Old Linux Root Escape Hits Every Major Distro](/field-notes/2026/07/08/field-note/)
- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)
- [Least Privilege, Actually Enforced](/rtfm/2026/07/01/least-privilege-actually-enforced/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
