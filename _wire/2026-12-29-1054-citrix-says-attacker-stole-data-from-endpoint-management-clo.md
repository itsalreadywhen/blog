---
layout: wire
title: "Citrix Says Attacker Stole Data From Endpoint Management Cloud Service"
date: 2026-12-29 10:54:41 +00:00
summary: "Citrix said on December 28 that an attacker used an Apache Axis flaw needing no login to breach its Endpoint Management cloud service on December 24 and copy some customers' data, including directory, Wi-Fi and VPN passwords and device location history. Citrix rebuilt the service and tells all cloud customers to rotate configured secrets. It reported exploits against unpatched self-hosted XenMobile Servers but no evidence other products were accessed."
description: "Citrix said on December 28 that an attacker used an Apache Axis flaw needing no login to breach its Endpoint Management cloud service on December 24 and copy some customers' data, including directory, Wi-Fi and VPN passwords and device location history. Citrix rebuilt the service and tells all cloud customers to rotate configured secrets. It reported exploits against unpatched self-hosted XenMobile Servers but no evidence other products were accessed."
action: "CEM cloud customers: rotate all CEM-configured secrets and check enrolled devices and accounts for activity since December 24. XenMobile Server: install 10.15 Rolling Patch 15 Hotfix or 10.16 Rolling Patch 10 Hotfix, or later."
post_line: "Citrix tells all cloud customers to rotate configured secrets; the Apache Axis flaw used needs no login."
urgent: true
cves: ["CVE-2026-90436"]
quick: true
status: "On CISA's exploited list since November 18. Federal deadline: November 21."
beat: "attack"
sources:
  - {"title": "Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation", "url": "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html", "source": "The Hacker News"}
  - {"title": "Citrix discloses breach, urges customers to rotate credentials", "url": "https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/", "source": "Bleeping Computer"}
  - {"title": "Citrix Cloud Service Hacked via Known Apache Vulnerability", "url": "https://www.securityweek.com/citrix-cloud-service-hacked-via-known-apache-vulnerability/", "source": "securityweek.com"}
---
