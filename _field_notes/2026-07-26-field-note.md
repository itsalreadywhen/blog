---
layout: field_note
title: "SourTrade Malvertising Assembles Malware Inside the Browser"
date: 2026-07-26
summary: "The SourTrade malvertising campaign has browsers assemble malware in memory to dodge URL-based detection, while ClickFix cryptominer lures hit Steam forums."
description: "The SourTrade malvertising campaign has browsers assemble malware in memory to dodge URL-based detection, while ClickFix cryptominer lures hit Steam forums."
---

## Today's Field Note
Two campaigns worth your morning. Confiant detailed SourTrade on July 23: a malvertising operation running since late 2024 that impersonates TradingView, Solana, and Luno to hit retail traders. The novelty is delivery. Instead of serving one complete payload from a fixed URL, the browser fetches fragments and assembles the final Windows executable in memory, using the legitimate Bun runtime as a base. That defeats static URL blocklists and single-file signature detection, which is the whole point. Separately, ClickFix lures are back on Steam discussion forums, posing as fixes for game problems and dropping XMRig cryptominers via the usual paste-this-into-Run social engineering. Neither is exotic, but both route around network-layer controls and lean on user execution, so your endpoint and behavior telemetry are doing the real work here.

## Today's Action
- Alert on Bun runtime (`bun.exe`) executing from user-writable paths or spawned by a browser process, then hunt for it in your fleet.
- Block or restrict the Windows Run dialog and `powershell.exe`/`mshta.exe` launched from clipboard-paste workflows to blunt ClickFix.
- Add Confiant's SourTrade IOCs and the impersonated domains (fake TradingView, Solana, Luno lookalikes) to blocklists, but do not rely on URL blocking alone.
- Hunt for sustained CPU spikes and outbound mining-pool connections tied to XMRig on endpoints used by gamers or BYOD.
- Remind users that no legitimate site or forum post asks them to paste commands into Run or a terminal.

## Sources

The reporting this post draws on:

- [Steam forum ClickFix attacks infect gamers with XMRig cryptominers](https://www.bleepingcomputer.com/news/security/steam-forum-clickfix-attacks-infect-gamers-with-xmrig-cryptominers/) (Bleeping Computer)

*The malware stopped shipping whole. Now your browser does the assembly.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [SharePoint Machine-Key Theft Means Patching Alone Won't Evict Attackers](/field-notes/2026/07/22/field-note/)
- [The Human Factor: Security Awareness That Isn't Theater](/rtfm/2026/08/26/the-human-factor-security-awareness-that-isn-t-theater/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*