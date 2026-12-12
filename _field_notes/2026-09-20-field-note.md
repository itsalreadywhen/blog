---
layout: field_note
title: "BragJack PoC Hijacks AI Browser Agents With One Malicious Extension"
date: 2026-09-20
summary: "Researchers chained flaws to take over OpenAI staff accounts, while the BragJack PoC hijacks AI browser agents through a single malicious extension."
description: "Researchers chained flaws to take over OpenAI staff accounts, while the BragJack PoC hijacks AI browser agents through a single malicious extension."
---

## Today's Field Note
Two items today, both pointing at the same soft underbelly: the AI tooling we bolted on faster than we secured. Hacktron researchers chained a bug in OpenAI's public help forum software with a weakness in OpenAI's login system to take over ChatGPT and Codex accounts of OpenAI employees, then reached an internal code repository. Separately, Gal Weizman's BragJack PoC uses one malicious extension and a "Prompt Forcing" technique to hijack AI assistants in Chrome, Edge, Opera Neon, Perplexity Comet, and Claude in Chrome (two CVEs, over $20,000 in bounties). Neither is a nation-state campaign, but both are working chains against production systems, and browser-agent hijacking is exactly the kind of thing that gets weaponized once the PoC is public. The pattern is the reminder: your identity plane and your browser extensions are attack surface, AI or not.

## Today's Action
- Inventory AI browser agents in use (Comet, Neon, Claude in Chrome, Copilot/Edge) and confirm patch status against the two BragJack CVEs.
- Lock down extension installs via enterprise policy: allowlist only, block sideloading, review currently installed extensions for anything unvetted.
- Audit federated login and OAuth flows for your SaaS estate, particularly account-linking between a public-facing property and an internal identity system.
- Treat any account that can reach a code repository as tier-zero: enforce [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/) and review recent access logs.
- Warn users that AI assistants can be steered by page content and extensions; they should not paste secrets into browser agents.

## Sources

The reporting this post draws on:

- [Researchers escape OpenAI Codex sandbox to run commands on host](https://www.bleepingcomputer.com/news/security/researchers-escape-openai-codex-sandbox-to-run-commands-on-host/) (Bleeping Computer)
- [Claude Opus 5 Helped Researchers Take Over OpenAI Staff Accounts via Chained Flaws](https://thehackernews.com/2026/09/claude-opus-5-helped-researchers-take.html) (The Hacker News)

*The robots are helpful. So are the people breaking into your repo.*

## Related

- [Anthropic Cut Claude Tests Off the Internet After It Hit Real Websites](/2026/10/11/issue-017/)
- [Compromised Claude Code Extension Planted SSH Backdoors](/field-notes/2026/10/30/field-note/)
- [Third-Party and Vendor Risk Management](/rtfm/2026/07/22/third-party-and-vendor-risk-management/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*