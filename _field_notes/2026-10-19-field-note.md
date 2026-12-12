---
layout: field_note
title: "Broadcom Wi-Fi Root RCE Gets a Public PoC"
date: 2026-10-19
summary: "Broadcom Wi-Fi root RCE with public PoC, active exploitation of a SiteGuard WAF command injection flaw, and an OpenCode breach that may have leaked customers' AI provider API keys."
description: "Broadcom Wi-Fi root RCE with public PoC, active exploitation of a SiteGuard WAF command injection flaw, and an OpenCode breach that may have leaked customers' AI provider API keys."
---

## Today's Field Note
Three things worth your attention. Quentin Kaiser disclosed an unpatched flaw in Broadcom's Wi-Fi setup software on October 16: an attacker in radio range runs code as root on Broadcom-based routers with no password and no pairing, demonstrated live against home gateways from three Belgian ISPs. Separately, attackers are actively exploiting an OS command injection bug in SiteGuard Server Edition to run commands as root or SYSTEM, the kind of flaw that turns your WAF into the breach. And OpenCode confirmed an intruder reached a legacy system on the night of October 16, potentially exposing the OpenAI, Anthropic, and Google API keys users stored in OpenCode Console. Keys do not patch themselves, so treat every one as burned.

## Today's Action
- If you run OpenCode Console, rotate every OpenAI, Anthropic, and Google API key stored there now, and review provider billing and usage logs for unfamiliar calls.
- Inventory Broadcom-based routers and ISP gateways, keep them off management networks, and budget to replace the older eCos models, which will never be patched. No setting is known to block it.
- Patch SiteGuard Server Edition immediately; if you cannot, restrict management access and scan for signs of root/SYSTEM command execution.
- Stage this month's Windows Server security updates on Exchange hosts. Microsoft confirmed a regression in OWA sign-in and mail flow, and published an Endpoint Mapper registry setting as the workaround.
- Pull provider-side API key scoping and rate limits tighter across the board, breach or not.

## Sources

The reporting this post draws on:

- [OpenCode Console Breach May Have Exposed OpenAI, Anthropic, and Google API Keys](https://thehackernews.com/2026/10/opencode-console-breach-may-have.html) (The Hacker News)
- [Unpatched Broadcom Wi-Fi Flaw Lets Attackers in Range Run Code as Root on Routers](https://thehackernews.com/2026/10/unpatched-broadcom-wi-fi-flaw-lets.html) (The Hacker News)
- [Microsoft: October Windows Server updates break Exchange sign-in, mail flow](https://www.bleepingcomputer.com/news/microsoft/microsoft-october-windows-server-updates-cause-exchange-issues/) (Bleeping Computer)
- [OpenCode hack exposes API keys amid AI distillation attacks](https://www.bleepingcomputer.com/news/security/opencode-hack-exposes-api-keys-amid-ai-distillation-attacks/) (Bleeping Computer)

*Your WAF had one job, and now the attacker has root.*

## Related

- [Hijacked Captive Portals Phish Traveling Staff for M365 Logins](/field-notes/2026/07/27/field-note/)
- [ShinyHunters Claims 284 Million McKesson Patient Records](/2026/08/30/issue-011/)
- [Anthropic Cut Claude Tests Off the Internet After It Hit Real Websites](/2026/10/11/issue-017/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*