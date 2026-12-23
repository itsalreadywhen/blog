---
layout: wire
title: "Storm-3429 Signed In With App Secrets It Added, Microsoft Says"
date: 2026-12-23 11:46:15 +00:00
summary: "Storm-3429 added secrets and certificates to other apps and service principals in some Entra ID tenants from December 18 to 21, then signed in with some, Microsoft said. In some, it also took Azure storage keys and Kubernetes credentials. Rotating only the stolen Ivanti credentials can leave a way back in. Ivanti, which does not believe a zero-day was used, listed ITSM cloud as still suspended on December 23."
description: "Storm-3429 added secrets and certificates to other apps and service principals in some Entra ID tenants from December 18 to 21, then signed in with some, Microsoft said. In some, it also took Azure storage keys and Kubernetes credentials. Rotating only the stolen Ivanti credentials can leave a way back in. Ivanti, which does not believe a zero-day was used, listed ITSM cloud as still suspended on December 23."
action: "Preserve Entra ID and mailbox logs from December 17, remove unauthorized secrets and certificates added since then, replace every credential supplied to Ivanti ITSM and delete the old ones, and rotate searched-mailbox secrets."
post_line: "Rotating only the stolen Ivanti credentials can leave attackers a way back into affected Entra ID tenants."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
update_of: "2026-12-22-0352-microsoft-ties-ivanti-credential-abuse-to-storm-3429-campaig"
sources:
  - {"title": "Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created", "url": "https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html", "source": "The Hacker News"}
  - {"title": "Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access", "url": "https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/", "source": "Microsoft Security Blog"}
  - {"title": "Ivanti Cloud ITSM outage continues following security incident", "url": "https://www.techtarget.com/news/ivanti-cloud-itsm-outage-continues-following-security-incident/886593/", "source": "techtarget.com"}
---
