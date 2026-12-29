---
layout: wire
title: "PaperCut Ships NG/MF Fixes After Attackers Chain Flaws for Code Execution"
date: 2026-12-29 05:01:44 +00:00
summary: "PaperCut shipped NG and MF updates fixing seven flaws, two critical, after a small number of targeted attacks chained up to four flaws to run code on internet-facing servers, though it has not determined which combination. One critical MF flaw needs no login, only network access and a crafted file in a sensitive location. PaperCut says patching alone does not clean a compromised server."
description: "PaperCut shipped NG and MF updates fixing seven flaws, two critical, after a small number of targeted attacks chained up to four flaws to run code on internet-facing servers, though it has not determined which combination. One critical MF flaw needs no login, only network access and a crafted file in a sensitive location. PaperCut says patching alone does not clean a compromised server."
action: "Install 26.0.8, or 25.0.15 on 25.x (26.0.8 on Linux, macOS and 24.x or earlier), after December 10 hardening if Release Stations run separately. Then check every server for compromise; rebuild compromised ones from clean backups."
post_line: "One critical MF flaw needs no login, and PaperCut says patching alone does not clean a compromised server."
urgent: true
cves: ["CVE-2026-160619", "CVE-2026-160620", "CVE-2026-160621", "CVE-2026-160616", "CVE-2026-160617", "CVE-2026-150054", "CVE-2026-160618"]
quick: true
status: ""
advisory: {"title": "PaperCut NG/MF Security Bulletin (29 Dec 2026)", "url": "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/", "source": "papercut.com"}
beat: "flaw"
update_of: "2026-12-28-0728-papercut-advises-pulling-ng-mf-servers-off-internet-before-d"
sources:
  - {"title": "PaperCut Ships Urgent Patches After Attackers Chain Up to 4 Flaws for Remote Code Execution", "url": "https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html", "source": "The Hacker News"}
  - {"title": "PaperCut NG/MF Security Bulletin (29 Dec 2026)", "url": "https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/", "source": "papercut.com"}
---
