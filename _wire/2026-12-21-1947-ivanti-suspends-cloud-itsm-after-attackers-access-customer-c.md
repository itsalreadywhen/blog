---
layout: wire
title: "Ivanti Suspends Cloud ITSM After Attackers Access Customer Credentials"
date: 2026-12-21 19:47:57 +00:00
summary: "Ivanti suspended its cloud ITSM service on December 20 after attackers accessed a database of integration credentials customers shared with it, and gave no restoration date as of December 21. Ivanti says they were used against a limited number of customer environments and doesn't believe a zero-day was involved. Nomios saw them used for app sign-ins, which skip MFA, to customers' Microsoft 365, then Microsoft Graph queries."
description: "Ivanti suspended its cloud ITSM service on December 20 after attackers accessed a database of integration credentials customers shared with it, and gave no restoration date as of December 21. Ivanti says they were used against a limited number of customer environments and doesn't believe a zero-day was involved. Nomios saw them used for app sign-ins, which skip MFA, to customers' Microsoft 365, then Microsoft Graph queries."
action: "Rotate every app secret, API key and service-account credential shared with Ivanti's cloud ITSM, starting with email and identity, then check the old ones fail."
post_line: "Ivanti says the stolen secrets were used against a limited number of customers; Nomios saw Microsoft 365 sign-ins."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365", "url": "https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html", "source": "The Hacker News"}
  - {"title": "Ivanti ITSM incident: Nomios SOC findings and guidance", "url": "https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/", "source": "nomios.co.uk"}
---
