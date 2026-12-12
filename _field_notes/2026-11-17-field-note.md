---
layout: field_note
title: "Optimizely Supply-Chain Hack Hit Sites of 178 Organizations"
date: 2026-11-17
summary: "The Optimizely supply chain hack planted card skimmers and iOS exploit kits on the sites of 178 organizations, while ScreenConnect and a Fireworks AI breach keep the attack surface hot."
description: "The Optimizely supply chain hack planted card skimmers and iOS exploit kits on the sites of 178 organizations, while ScreenConnect and a Fireworks AI breach keep the attack surface hot."
---

## Today's Field Note

Someone turned Optimizely Web Experimentation into a delivery truck. By abusing a flaw in the experimentation platform, an attacker planted malicious code inside the scripts that customer sites load from Optimizely, hitting visitors to at least 178 organizations including CNN, Fox News, BBC, Zoom, Salesforce, GitLab, and Equifax yesterday. The payload skimmed cards, stole crypto, and dropped iOS exploit kits, so this is live client-side compromise, not a theoretical advisory. Meanwhile ConnectWise confirms ScreenConnect attacks continue against on-prem environments where third-party extensions stay enabled (patch to 26.6.5+), and the Fireworks AI breach has now rippled into Uber (150,000 drivers) and a poisoned Cursor/Claude Code extension. The common thread is dependency. You are exposed through things you did not build and cannot patch.

## Today's Action

- Audit every third-party script loaded from Optimizely/Optimizely Web Experimentation. Pull it from pages that handle cards or logins, and check Report URI or your own logs for the injected code served yesterday.
- Take third-party tags off checkout and login pages, and set a strict Content Security Policy (script-src and connect-src). Allowing the Optimizely host would have allowed this too, so the policy alone is not enough.
- Update ScreenConnect technician clients to 26.6.5 or later and disable unused third-party extensions on on-prem instances now.
- Rotate any credentials, API keys, or OAuth tokens tied to Fireworks AI, Cursor, or Claude Code extensions, and review recent extension installs.
- Hunt your card-entry pages for skimmer indicators and scan payment logs for anomalous outbound beacons over the last 48 hours.

## Sources

The reporting this post draws on:

- [Optimizely hack infected CNN, Fox News, BBC, Salesforce sites with malware](https://www.bleepingcomputer.com/news/security/optimizely-supply-chain-attack-delivers-malware-to-cnn-fox-news-bbc-salesforce-sites/) (Bleeping Computer)
- [Hijacked Optimizely Scripts Served Card Skimmer and iOS Exploit Kits to CNN, BBC and Zoom Visitors](https://thehackernews.com/2026/11/hijacked-optimizely-scripts-served-card.html) (The Hacker News)
- [Cursor Traces Malicious Claude Code Extension to Third-Party Breach](https://www.darkreading.com/application-security/cursor-malicious-claude-code-extension-third-party-breach) (Dark Reading)
- [CNN, BBC, Zoom, and other sites served malicious code in supply-chain attack](https://www.malwarebytes.com/blog/news/2026/11/cnn-bbc-zoom-and-other-sites-served-malicious-code-in-supply-chain-attack) (Malwarebytes Labs)

*You own the risk you inherit, even when you never signed for it.*

## Related

- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [Stolen Fireworks AI Key Let Attackers Trojanize a Claude Code Extension](/field-notes/2026/11/15/field-note/)
- [Compromised Claude Code Extension Planted SSH Backdoors](/field-notes/2026/10/30/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*