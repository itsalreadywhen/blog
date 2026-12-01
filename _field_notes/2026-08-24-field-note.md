---
layout: field_note
title: "Iran-Linked Actors Took a UK Power Plant Offline for Four Days"
date: 2026-08-24
summary: "CISA orders a three-day patch on an actively exploited Zimbra flaw, while Iran-linked actors took a UK power plant offline for four days."
description: "CISA orders a three-day patch on an actively exploited Zimbra flaw, while Iran-linked actors took a UK power plant offline for four days."
---

## Today's Field Note
CISA added an actively exploited Zimbra Collaboration Suite (ZCS) flaw to the KEV catalog and gave federal agencies a three-day clock to patch, which is the shortest fuse they hand out and means real attacks are landing now, not theoretically. Zimbra is the usual soft target: internet-facing mail, slow patch cycles, and a long history of webmail RCE and XSS chains being strung together for account takeover. Separately, Iran-linked operators kept a UK power plant offline for four days, a reminder that OT disruption is no longer hypothetical and distributed energy infrastructure is squarely in scope. And UAT-10147, a Chinese-speaking crew, is hitting exposed Windows and Linux web servers globally with SPECTRE malware carrying EDR bypass and a Linux rootkit. Three different pressures, all pointing at your exposed edge.

## Today's Action
- Patch Zimbra ZCS to the latest release today, per the CISA KEV directive, and treat the three-day federal deadline as your own regardless of sector.
- Hunt for post-exploitation on Zimbra hosts: review webmail logs, check for rogue filters/forwarders, unexpected admin sessions, and web shells in the ZCS web root.
- For UAT-10147: audit internet-facing web servers, verify EDR agent integrity on both Windows and Linux, and check Linux hosts for rootkit indicators (hidden processes, tampered kernel modules).
- OT and energy operators: confirm [segmentation](/rtfm/2026/07/29/segmentation-as-an-assumption-not-a-diagram/) between IT and control networks, review remote access paths into distributed generation assets, and validate manual-operation fallback given the UK plant outage.
- Confirm you can actually receive Zimbra patches and that these boxes are in your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/) before you assume you are covered.

## Sources

The reporting this post draws on:

- [UAT-10147 Uses AI to Scale Server Attacks, Deploys SPECTRE With EDR Bypass and Linux Rootkit](https://thehackernews.com/2026/08/uat-10147-uses-ai-to-scale-server.html) (The Hacker News)

*Three days to patch means someone already had three weeks in.*

## Related

- [Zimbra and GitLab Exploited While NetScaler's Bypass Waits Its Turn](/field-notes/2026/08/20/field-note/)
- [Progress Tells ShareFile Customers to Power Off Their Servers](/2026/07/12/issue-004/)
- [Russia's Laundry Bear Used a Zimbra Zero-Click to Loot Mailboxes](/field-notes/2026/07/24/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*