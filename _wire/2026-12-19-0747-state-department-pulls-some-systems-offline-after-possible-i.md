---
layout: wire
title: "State Department Pulls Some Systems Offline After Possible Incident"
date: 2026-12-19 07:47:25 +00:00
summary: "The US State Department has taken some systems offline while it investigates a potential security incident, per an internal memo Reuters reported December 17. An official familiar with the matter said no data appears to have been improperly accessed. The department has not said whether the incident is linked to a .NET Framework flaw that Microsoft says a self-propagating worm is exploiting on internet-facing IIS servers running ASP.NET."
description: "The US State Department has taken some systems offline while it investigates a potential security incident, per an internal memo Reuters reported December 17. An official familiar with the matter said no data appears to have been improperly accessed. The department has not said whether the incident is linked to a .NET Framework flaw that Microsoft says a self-propagating worm is exploiting on internet-facing IIS servers running ASP.NET."
action: "Install Microsoft's December 8 .NET Framework and December 10 IIS updates. If you suspect compromise, replace ASP.NET machine keys too, because patching alone won't remove an attacker who has them."
urgent: true
cves: ["CVE-2026-142748", "CVE-2026-105519"]
quick: true
status: "On CISA's exploited list: CVE-2026-142748, deadline December 12; CVE-2026-105519, deadline December 13."
beat: "attack"
updated: "December 19: added the official's statement on data, and the second exploited IIS flaw to the advice."
sources:
  - {"title": "State Department takes systems offline amid cybersecurity investigation", "url": "https://arstechnica.com/gadgets/2026/12/state-department-takes-systems-offline-amid-cybersecurity-investigation/", "source": "Ars Technica"}
  - {"title": "Critical ASP.NET and IIS vulnerabilities: exploitation and mitigation guidance", "url": "https://www.microsoft.com/en-us/security/blog/2026/12/11/critical-asp-net-iis-vulnerabilities-exploitation-mitigation-microsoft-defender-guidance/", "source": "Microsoft Security Blog"}
---
