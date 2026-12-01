---
layout: field_note
title: "PaperCut Zero-Day Exploited as 8,300+ Gitea Servers Get Hit"
date: 2026-08-28
summary: "PaperCut zero-day under active exploitation, three CVSS 10.0 ServiceNow flaws are patched but self-hosted instances remain exposed, and 8,300+ Gitea servers are being hit with RCE."
description: "PaperCut zero-day under active exploitation, three CVSS 10.0 ServiceNow flaws are patched but self-hosted instances remain exposed, and 8,300+ Gitea servers are being hit with RCE."
---

## Today's Field Note
Three items clear the bar today, and all three are the kind that get you paged. PaperCut confirmed active zero-day exploitation across all NG and MF versions, with confirmed customer incidents and an emergency patch for v25 and v26 (no CVE assigned yet, which tells you how fast this moved). ServiceNow patched three CVSS 10.0 AI Platform flaws allowing unauthenticated code and SQL injection; hosted instances are already covered, but self-hosted and partner-managed deployments are on their own clock. Meanwhile Shadowserver counts over 8,300 internet-exposed Gitea servers still unpatched against a critical RCE that is being exploited right now. PaperCut and Gitea have a long history as ransomware entry points, so treat both as intrusion-in-progress until proven otherwise.

## Today's Action
- Patch PaperCut NG/MF to the emergency v25/v26 release immediately; if you cannot, pull the web UI off the internet and apply PaperCut's mitigations today.
- Hunt PaperCut and Gitea hosts for post-exploitation now (new admin accounts, unexpected child processes, outbound connections), not after patching.
- Inventory ServiceNow: confirm hosted instances took the update, and prioritize patching self-hosted and partner-managed deployments for the three 10.0 AI Platform CVEs.
- Cross-check your external attack surface against Shadowserver's exposure feed for Gitea and PaperCut and close anything internet-facing that does not need to be.
- Assume compromise on any device that was exposed and unpatched during the exploitation window; rotate credentials and secrets stored on those systems.

## Sources

The reporting this post draws on:

- [Three CVSS 10.0 ServiceNow Flaws Could Let Unauthenticated Attackers Execute Code and SQL](https://thehackernews.com/2026/08/three-cvss-100-servicenow-flaws-could.html) (The Hacker News)

*Patch the print server. Yes, the print server. It's always the print server.*

## Related

- [ShinyHunters Claims 284 Million McKesson Patient Records](/2026/08/30/issue-011/)
- [CISA Sets a Saturday Deadline for Exploited NetScaler CVE-2026-8452](/field-notes/2026/08/27/field-note/)
- [The Human Factor: Security Awareness That Isn't Theater](/rtfm/2026/08/26/the-human-factor-security-awareness-that-isn-t-theater/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*