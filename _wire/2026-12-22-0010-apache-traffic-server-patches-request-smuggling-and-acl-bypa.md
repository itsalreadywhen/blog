---
layout: wire
title: "Apache Traffic Server Patches Request Smuggling and ACL Bypass Flaws"
date: 2026-12-22 00:10:27 +00:00
summary: "Apache released Traffic Server updates on December 15 fixing 39 flaws, The Hacker News reported. Two allow request smuggling. One mishandles duplicate chunked headers. The other mistakes crafted header names for real ones and reaches more releases. A third skips IP-based remap ACL rules when proxy.config.acl.subjects selects PLUGIN and no plugin has set a verified client address."
description: "Apache released Traffic Server updates on December 15 fixing 39 flaws, The Hacker News reported. Two allow request smuggling. One mishandles duplicate chunked headers. The other mistakes crafted header names for real ones and reaches more releases. A third skips IP-based remap ACL rules when proxy.config.acl.subjects selects PLUGIN and no plugin has set a verified client address."
action: "Upgrade Apache Traffic Server 9.x to 9.2.17, and all 10.x releases, including 10.0.x and 10.1.x, to 10.2.2."
post_line: "One smuggling bug, triggered by crafted header names, reaches more releases; fixes shipped December 15."
urgent: false
cves: ["CVE-2026-150577", "CVE-2026-150536", "CVE-2026-150543", "CVE-2026-150582", "CVE-2026-150542", "CVE-2026-150548"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0", "url": "https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html", "source": "The Hacker News"}
  - {"title": "Apache Traffic Server: Multiple vulnerabilities fixed in 9.2.17 and 10.2.2", "url": "https://seclists.org/oss-sec/2026/q4/1254", "source": "oss-security"}
---
