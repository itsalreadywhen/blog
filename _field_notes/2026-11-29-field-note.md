---
layout: field_note
title: "Q-Dir and DesktopOK Downloads Trojanized With a Python RAT"
date: 2026-11-29
summary: "Q-Dir and DesktopOK official downloads were trojanized with a Python RAT, and College Board confirmed a breach of its registration and financial aid systems."
description: "Q-Dir and DesktopOK official downloads were trojanized with a Python RAT, and College Board confirmed a breach of its registration and financial aid systems."
---

## Today's Field Note
Two supply-chain-flavored items worth your time today. First, the official distribution channels for SoftwareOK's Q-Dir and DesktopOK Windows utilities were compromised to serve trojanized installers carrying a Python-based remote access trojan. This is signed-off-the-vendor-site poisoning, so your allowlists and "trusted source" assumptions do not save you here. Second, College Board confirmed a breach of its account registration and financial aid application systems after students noticed unauthorized password changes over Thanksgiving, which points at credential abuse or account takeover at scale against a database full of minors' PII. Neither comes with a vendor patch to bless away the problem, which means detection and hunting, not waiting.

## Today's Action
- Hunt for Q-Dir and DesktopOK installer executions in the last 30 days; any download from softwareok.com in that window is suspect. Pull and quarantine the binaries and compare hashes against known-good releases.
- Look for Python interpreter processes spawned by or alongside these utilities, outbound connections from python.exe to unfamiliar hosts, and new scheduled tasks or Run-key persistence tied to them.
- Block and re-image confirmed hosts rather than cleaning; a RAT means assume full compromise and rotate any credentials entered on that box.
- If your org touches College Board (CSS Profile, student accounts), force password resets, invalidate active sessions, and warn affected users to watch for financial-aid-themed phishing.
- Tighten installer governance: pin approved versions, verify signatures and hashes before deployment, and flag utility updates pulled straight from vendor sites for review.

## Sources

The reporting this post draws on:

- [Q-Dir and DesktopOK Windows utilities compromised to push Python RAT](https://www.bleepingcomputer.com/news/security/q-dir-and-desktopok-windows-utilities-compromised-to-push-python-rat/) (Bleeping Computer)
- [College Board confirms data breach after unauthorized password changes](https://www.bleepingcomputer.com/news/security/college-board-confirms-data-breach-after-unauthorized-password-changes/) (Bleeping Computer)

*The download was signed by the same hand that stabbed you.*

## Related

- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [nginx2root and Apache Roller Open Unauthenticated RCE Paths](/field-notes/2026/11/19/field-note/)
- [Change Management as a Security Control](/rtfm/2026/10/07/change-management-as-a-security-control/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*