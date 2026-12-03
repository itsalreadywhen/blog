---
layout: field_note
title: "Iran-Linked Actors Hit 30-Plus Minnesota Water Systems"
date: 2026-07-31
summary: "Iran-linked actors hit 30-plus Minnesota water systems while unauthenticated RCE flaws land in TeamCity and VMware, both prime targets for the same playbook."
description: "Iran-linked actors hit 30-plus Minnesota water systems while unauthenticated RCE flaws land in TeamCity and VMware, both prime targets for the same playbook."
---

## Today's Field Note
Three things worth your attention, and they rhyme. A likely Iran-backed actor compromised more than 30 community water systems in Minnesota by hitting internet-exposed PLCs, and CISA is now telling the whole water sector to get their controllers off the public internet. Meanwhile JetBrains patched CVE-2026-63077, an unauthenticated RCE in TeamCity On-Premises exploitable through the agent polling protocol, and Broadcom shipped fixes for three critical VMware flaws (auth bypass, RCE, and VM escape) across vCenter, ESX, Workstation, and Fusion. Build servers and hypervisors are exactly what ransomware crews go for after initial access, and exposed OT is exactly what nation-state actors go for. None of this needs a novel technique. It needs you to have left something facing the internet.

## Today's Action
- Inventory internet-exposed OT now: PLCs, HMIs, and any water/wastewater controllers. Pull them behind a VPN or firewall and change [default credentials](/rtfm/2026/08/19/default-credentials-and-configuration-drift/) per CISA's guidance.
- Patch TeamCity On-Premises for CVE-2026-63077 today, and if it was internet-facing, treat it as potentially compromised (audit agents, tokens, and build artifacts).
- Apply Broadcom's VMware updates to vCenter, ESX, Workstation, and Fusion; prioritize any management interface reachable outside your admin network.
- Separately, brief helpdesk and staff on the Microsoft Teams vishing to Chaos ransomware pattern: no one grants remote access off an inbound Teams call.
- Hunt for the fake-update lure family (AtlasRAT, DPRK macOS Contagious Interview) in proxy and EDR logs.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-63077**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63077) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63077)

## Sources

The reporting this post draws on:

- [Critical Code Execution Vulnerability Patched in TeamCity](https://www.securityweek.com/critical-code-execution-vulnerability-patched-in-teamcity/) (SecurityWeek)
- [JetBrains warns of critical TeamCity remote code execution flaw](https://www.bleepingcomputer.com/news/security/jetbrains-warns-of-critical-teamcity-remote-code-execution-flaw/) (Bleeping Computer)
- [Microsoft Teams vishing attacks lead to Chaos ransomware attacks](https://www.bleepingcomputer.com/news/security/microsoft-teams-vishing-attacks-lead-to-chaos-ransomware-attacks/) (Bleeping Computer)

*Nothing here was clever. That's the part that should bother you.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [Cisco FMC Static-Credential Zero-Day Lands in CISA KEV](/field-notes/2026/07/30/field-note/)
- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*