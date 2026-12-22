---
layout: wire
title: "Microsoft Ties Ivanti Credential Abuse to Storm-3429 Campaign"
date: 2026-12-22 03:52:40 +00:00
summary: "Microsoft said on December 21 that a campaign it tracks as Storm-3429 has misused Ivanti integration credentials in Entra ID tenants since December 19 to query Microsoft Graph, search mailboxes and gain persistent access. Microsoft suspects it was AI-assisted, and Ivanti agrees it was automated. Ivanti says a handful of customers' data may have been impacted. Its cloud ITSM was still offline on December 22, per The Hacker News."
description: "Microsoft said on December 21 that a campaign it tracks as Storm-3429 has misused Ivanti integration credentials in Entra ID tenants since December 19 to query Microsoft Graph, search mailboxes and gain persistent access. Microsoft suspects it was AI-assisted, and Ivanti agrees it was automated. Ivanti says a handful of customers' data may have been impacted. Its cloud ITSM was still offline on December 22, per The Hacker News."
action: "Rotate credentials shared with Ivanti, starting with email and identity ones. Check Ivanti service principal sign-ins from unfamiliar networks and remove app credentials added without approval."
post_line: "Microsoft says a suspected AI-assisted campaign has used Ivanti app credentials to search mailboxes since December 19."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
update_of: "2026-12-21-1947-ivanti-suspends-cloud-itsm-after-attackers-access-customer-c"
sources:
  - {"title": "Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign", "url": "https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html", "source": "The Hacker News"}
---
