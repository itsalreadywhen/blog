---
layout: field_note
title: "Stolen Fireworks AI Key Let Attackers Trojanize a Claude Code Extension"
date: 2026-11-15
summary: "A stolen Fireworks AI key let attackers trojanize Anthropic's official Claude Code extension on Cursor's marketplace, and the US disrupted a North Korean crypto theft op."
description: "A stolen Fireworks AI key let attackers trojanize Anthropic's official Claude Code extension on Cursor's marketplace, and the US disrupted a North Korean crypto theft op."
---

## Today's Field Note
The supply chain for AI tooling just took a predictable hit. Cursor confirmed an attacker used an access key exposed in a breach at Fireworks AI to copy data from a read-only store, then worked up to pushing a trojanized version of Anthropic's official Claude Code extension through Cursor's marketplace. This is the second-order blast radius we keep warning about: one vendor's leaked credential becomes another vendor's malicious package becomes your developers' endpoints running attacker code with full IDE context. Separately, the US disrupted a North Korean social engineering campaign (tracked as FaceStealer) tied to over $400 million in crypto theft, a reminder that DPRK operators are still running the long con, this time through deepfake video calls. Treat your AI extensions like any other third-party dependency, because that is exactly what they are.

## Today's Action
- Audit installed Cursor extensions, confirm the Claude Code extension version, and pull 2.1.312 and 2.1.313.
- Rotate any API keys or tokens that passed through developer IDEs running the trojanized extension, and check egress logs for unexpected outbound calls.
- Inventory your exposure to Fireworks AI, revoke and reissue any access keys you have issued to or shared with them.
- Treat marketplace extensions as code dependencies: pin versions, review publisher integrity, and alert on unexpected updates.
- Warn executives and anyone near crypto wallets about FaceStealer's deepfake video calls, and verify unexpected meeting invites through another channel, even from known contacts.

## Sources

The reporting this post draws on:

- [Cursor Says Stolen Fireworks AI Key Led to Trojanized Claude Code Extension Incident](https://thehackernews.com/2026/11/stolen-fireworks-ai-key-led-to-cursor.html) (The Hacker News)
- [Cursor confirms security breach led to malicious Claude Code extension](https://www.bleepingcomputer.com/news/security/cursor-confirms-security-breach-led-to-malicious-claude-code-extension/) (Bleeping Computer)
- [Anthropic’s Claude Fable 5.2 blocks fewer security tasks, while Mythos gets better at finding bugs](https://www.bleepingcomputer.com/news/artificial-intelligence/anthropics-claude-fable-52-blocks-fewer-security-tasks-while-mythos-gets-better-at-finding-bugs/) (Bleeping Computer)
- [Cursor Supply Chain Attack Started at Fireworks AI](https://www.securityweek.com/cursor-supply-chain-attack-started-at-fireworks/) (SecurityWeek)

*Your IDE is now part of your attack surface. It always was.*

## Related

- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)
- [Compromised Claude Code Extension Planted SSH Backdoors](/field-notes/2026/10/30/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*