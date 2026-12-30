---
layout: wire
title: "Apache Software Foundation Says Intruder Reached Backups Via Syncope Demo"
date: 2026-12-30 03:55:36 +00:00
summary: "The Apache Software Foundation said an intruder, detected December 8, reached some internal systems and backups and credentials stored there through a public Syncope demo that gave out administrator logins. A default Syncope connector lets administrators who can create or update connectors run server commands. The ASF has pulled the demo, replaced possibly exposed credentials and does not believe project source code or releases were affected."
description: "The Apache Software Foundation said an intruder, detected December 8, reached some internal systems and backups and credentials stored there through a public Syncope demo that gave out administrator logins. A default Syncope connector lets administrators who can create or update connectors run server commands. The ASF has pulled the demo, replaced possibly exposed credentials and does not believe project source code or releases were affected."
action: "Upgrade Syncope to 4.1.5 or 4.2.0, but that alone is not enough: on any version, remove the ConnId CMD connector JAR from the bundles directory if present, then restart all Core instances."
post_line: "Syncope's default connector lets admins who can create or update connectors run server commands."
urgent: false
cves: ["CVE-2026-149407"]
quick: true
status: ""
advisory: {"title": "Apache Software Foundation Security Notice - Apache Infrastructure Website", "url": "https://infra.apache.org/blog/security-notice-2026.html", "source": "infra.apache.org"}
beat: "attack"
sources:
  - {"title": "Apache Software Foundation Breached via Public Syncope Demo, Exposing Backups and Credentials", "url": "https://thehackernews.com/2026/12/apache-software-foundation-breached-via.html", "source": "The Hacker News"}
  - {"title": "Apache Software Foundation Security Notice - Apache Infrastructure Website", "url": "https://infra.apache.org/blog/security-notice-2026.html", "source": "infra.apache.org"}
---
