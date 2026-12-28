---
layout: wire
title: "PaperCut Advises Pulling NG/MF Servers Off Internet Before December 28 Fix"
date: 2026-12-28 07:28:19 +00:00
summary: "PaperCut has scheduled NG/MF security fixes for 23:00 UTC on December 28, 2026. It advised taking internet-facing servers off the internet until then, citing targeted exploitation of exposed servers. It said Anthropic's security research lab and outside experts found the exploit chains. Admins who upgraded after its December 10 bulletin still need this release, and branches older than the two being patched get no backport."
description: "PaperCut has scheduled NG/MF security fixes for 23:00 UTC on December 28, 2026. It advised taking internet-facing servers off the internet until then, citing targeted exploitation of exposed servers. It said Anthropic's security research lab and outside experts found the exploit chains. Admins who upgraded after its December 10 bulletin still need this release, and branches older than the two being patched get no backport."
action: "Take internet-facing NG/MF servers off the internet and check PaperCut's indicators of compromise, rebuilding any compromised server from a clean backup. Once released, install 26.0.8 or 25.0.15; on 24 or earlier, upgrade to 26.0.8."
post_line: "PaperCut cites targeted exploitation of exposed servers; branches older than the two being patched get no backport."
urgent: true
cves: []
quick: true
status: ""
beat: "flaw"
update_of: "2026-12-24-1850-papercut-warns-of-active-attacks-on-internet-facing-ng-mf-se"
sources:
  - {"title": "Advance notice - PaperCut NG/MF security update scheduled for Tuesday, 29 December 2026", "url": "https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/", "source": "papercut.com"}
---
