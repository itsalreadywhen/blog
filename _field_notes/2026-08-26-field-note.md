---
layout: field_note
title: "SLEEPWALKER Backdoor Waits Silently for a Single Crafted Packet"
date: 2026-08-26
summary: "CISA confirms active exploitation of a critical Gitea RCE (CVE-2026-60004) as attackers drop miner payloads, and a new SLEEPWALKER Windows backdoor waits silently for a single crafted packet before executing."
description: "CISA confirms active exploitation of a critical Gitea RCE (CVE-2026-60004) as attackers drop miner payloads, and a new SLEEPWALKER Windows backdoor waits silently for a single crafted packet before executing."
---

## Today's Field Note
CISA added Gitea's CVE-2026-60004 (CVSS 9.8) to the exploited-vulnerabilities pile, and it is being hit in the wild. The catch that should worry you: it only takes ordinary write access to a repo to land shell commands as the Gitea user, so a single low-privilege contributor account or a stale bot token is your entry point. Patched in 1.27.1 back in late July, which means the window to patch quietly has closed and you are now racing the miners. Separately, an independent researcher documented SLEEPWALKER, an unsigned 64-bit DLL side-loaded and left inert in memory until a specific crafted packet wakes it, then it runs its own 23-instruction bytecode. Passive backdoors that never beacon do not show up in your egress logs, so do not expect the usual C2 noise to save you.

## Today's Action
- Upgrade Gitea to 1.27.1 or later now. If you cannot, restrict repo write access and rotate any bot or CI tokens.
- Audit Gitea accounts with write access and kill stale, service, or over-permissioned users.
- Check Gitea and adjacent hosts for unexpected miner processes, cron entries, and outbound pool connections.
- Hunt for unsigned side-loaded DLLs in odd application directories and inventory inbound packets to hosts that should not be listening (SLEEPWALKER wakes on a single crafted packet, not on beaconing).
- Add CVE-2026-60004 to your patch SLA tracker and confirm exposure of any internet-facing Gitea instances.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-60004**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-60004) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-60004)

## Sources

The reporting this post draws on:

- [Critical Gitea RCE Actively Exploited as Reported Attack Drops Miner-Like Payload](https://thehackernews.com/2026/08/critical-gitea-rce-actively-exploited.html) (The Hacker News)
- [CISA Warns of Exploited Gitea Vulnerability](https://www.securityweek.com/cisa-warns-of-exploited-gitea-vulnerability/) (SecurityWeek)

*Passive backdoors don't call home. Go find them.*

## Related

- [Four Live Supply-Chain Compromises Turn Updaters Into Attack Surface](/field-notes/2026/10/20/field-note/)
- [Coordinated OT Intrusions Hit Minnesota Water Utilities](/field-notes/2026/07/29/field-note/)
- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*