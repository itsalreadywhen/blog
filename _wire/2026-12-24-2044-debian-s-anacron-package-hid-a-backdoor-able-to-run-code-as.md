---
layout: wire
title: "Debian's Anacron Package Hid a Backdoor Able to Run Code as Root"
date: 2026-12-24 20:44:18 +00:00
summary: "Researchers said on December 24, 2026 that Debian's anacron package has carried a backdoor since December 2025 that runs a 4 KB file left in /tmp as root if it matches one SHA-256 hash. The payload is unknown. Debian put a fix in unstable that day, while testing still had an affected build. ForeThreat found the code in Kali and one Ubuntu release."
description: "Researchers said on December 24, 2026 that Debian's anacron package has carried a backdoor since December 2025 that runs a 4 KB file left in /tmp as root if it matches one SHA-256 hash. The payload is unknown. Debian put a fix in unstable that day, while testing still had an affected build. ForeThreat found the code in Kali and one Ubuntu release."
action: "Upgrade Debian unstable to anacron 2.3-53.1. Elsewhere, check for versions 2.3-46 through 2.3-53 or Ubuntu 2.3-50ubuntu1 and remove anacron if unneeded until a fixed build ships."
post_line: "Debian put a fix in unstable on December 24, 2026, but testing still had an affected build and the payload is unknown."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1312", "source": "oss-security"}
  - {"title": "anacron - Debian Package Tracker", "url": "https://tracker.debian.org/pkg/anacron", "source": "tracker.debian.org"}
  - {"title": "Google Security finds a backdoor in Debian's anacron package, versions 2.3-46 to 2.3-53", "url": "https://forethreat.com/news/debian-anacron-backdoor-dec-2026/", "source": "forethreat.com"}
---
