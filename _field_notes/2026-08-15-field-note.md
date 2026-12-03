---
layout: field_note
title: "macOS Screen Sharing Bypass PoC Exploited to Drop Monero Miners"
date: 2026-08-15
summary: "Attackers are exploiting a public macOS Screen Sharing auth-bypass PoC to drop Monero miners, while a service provider flaw led to €30M in Commerzbank fraud."
description: "Attackers are exploiting a public macOS Screen Sharing auth-bypass PoC to drop Monero miners, while a service provider flaw led to €30M in Commerzbank fraud."
---

## Today's Field Note
The Dutch NCSC confirms active exploitation of a macOS Screen Sharing authentication bypass, now that working exploit code is public. Right now the payload is just a Monero miner, which is the polite version of "someone has code execution on your fleet and hasn't decided what to do with it yet." Treat cryptomining as a canary, not the ceiling. Separately, the Commerzbank case (four arrested in Brazil, three charged in Europe, €30M gone) is a reminder that your risk often lives in a third party's flaw, not your own stack. Both stories point the same direction: the perimeter you don't control is the one being worked.

## Today's Action
- Inventory macOS endpoints with Remote Management / Screen Sharing enabled and disable it wherever it isn't explicitly required.
- Patch macOS now via the relevant Apple security update; do not wait for a maintenance window on an actively exploited auth bypass.
- Restrict Screen Sharing (port 5900) and Remote Management to known management IPs at the firewall; block inbound from the internet entirely.
- Hunt for unexplained CPU spikes, unknown launch daemons, and outbound connections to mining pools on Macs as an indicator of the miner payload.
- Review third-party and service-provider access to payment and account systems; confirm what a compromised vendor could reach, per the Commerzbank pattern.

## Sources

The reporting this post draws on:

- [Apple macOS Screen Sharing Flaw Exploited on Internet-Exposed Macs to Install Monero Miner](https://thehackernews.com/2026/08/apple-macos-screen-sharing-flaw.html) (The Hacker News)
- [Hackers exploit macOS Screen Sharing flaw to deploy Monero miner](https://www.bleepingcomputer.com/news/security/hackers-exploit-macos-screen-sharing-flaw-to-deploy-monero-miner/) (Bleeping Computer)

*The call is always coming from a house you forgot you rented.*

## Related

- [Dutch NCSC Warns of Imminent Attacks on Check Point VPN Bugs](/field-notes/2026/09/13/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [Third-Party and Vendor Risk Management](/rtfm/2026/07/22/third-party-and-vendor-risk-management/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*