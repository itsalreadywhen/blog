---
layout: field_note
title: "Ledger Signing Flaw Can Expose Private Keys in 8 Crypto Apps"
date: 2026-12-13
summary: "Ledger is urging users to update and move funds over a signing flaw that can expose private keys, while StormBamboo phishes Tibetan organizations with flood lures and a breach links EVE Online players' characters to their real identities."
description: "Ledger is urging users to update and move funds over a signing flaw that can expose private keys, while StormBamboo phishes Tibetan organizations with flood lures and a breach links EVE Online players' characters to their real identities."
last_modified_at: 2026-12-18 20:00:00 +00:00
---

*Correction, December 18: This note first said updating and moving to new addresses was enough. Ledger recommends a new recovery phrase or a bc1q address, because the next address in the same Taproot account is not safe.*

## Today's Field Note
Ledger disclosed a flaw that lets an attacker derive a private key once that key has signed enough transactions. It affects Taproot accounts that sent bitcoin using a Ledger Bitcoin app older than 2.6.0, plus seven other Ledger apps. Updates are out, and Ledger says to install them and then move funds, which is the correct order of operations. StormBamboo (Volexity's name for a China-nexus group formerly called StormCloud, overlapping Bronze Highland) is phishing Tibetan organizations with August 2026 Nepal-Tibet flood lures to deliver the Sliver implant. Fenris Creations confirmed an EVE Online breach that lets the attacker link in-game characters to real-world identities. In a game known for long cons and player espionage, that link is a targeting list.

## Today's Action
- Taproot accounts that sent with Ledger's Bitcoin app below 2.6.0: update to 2.6.0, then move funds to an account on a new recovery phrase or to a bc1q address, not the next Taproot address. Move Ordinals and Runes first, using a wallet that supports them. On a Nano S, move to bc1q now.
- Other seven apps: update Ledger OS, reinstall each per Ledger's advisory, then move funds from reused addresses to a new account.
- Tibetan NGOs and their supporters: pull Volexity's StormBamboo indicators, hunt Sliver C2 traffic, quarantine flood-themed attachments and links.
- Treat disaster-relief lures as a standing phishing theme in awareness training. Espionage crews reuse whatever is in the news.
- Warn staff who play EVE Online to expect phishing using their character names, verify anything from Fenris, enable 2FA and change reused passwords.

## Sources

The reporting this post draws on:

- [Ledger Urges Affected Users to Move Funds as Signing Flaw Risks Private Keys in 8 Crypto Apps](https://thehackernews.com/2026/12/ledger-urges-affected-users-to-move.html) (The Hacker News)
- [China-Linked Hackers Use Nepal-Tibet Flood Lures in Sliver Phishing Campaign Targeting Over 200](https://thehackernews.com/2026/12/china-linked-hackers-use-nepal-tibet.html) (The Hacker News)
- [EVE Online data breach exposes players' real-world identities](https://www.bleepingcomputer.com/news/security/eve-online-data-breach-exposes-players-real-world-identities/) (Bleeping Computer)

*The hardware wallet runs software. Update it, then move the money.*

## Related

- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)
- [Erlang/OTP TLS Flaw Lets Attackers Impersonate Servers](/field-notes/2026/11/30/field-note/)
- [The Human Factor: Security Awareness That Isn't Theater](/rtfm/2026/08/26/the-human-factor-security-awareness-that-isn-t-theater/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*