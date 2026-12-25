---
layout: wire
title: "Lazarus Uses Rewritten BLINDINGCAN to Steal Browser Keys, Gen Says"
date: 2026-12-25 22:45:11 +00:00
summary: "Gen Digital says Lazarus ran a from-scratch rewrite of its BLINDINGCAN backdoor on a machine in Japan in November 2026; how it got in is unknown. Operators deployed a keylogger and tools that pull Chrome and Edge keys to decrypt saved passwords and cookies. Gen found the same loader family on two more machines, in Japan and the Philippines."
description: "Gen Digital says Lazarus ran a from-scratch rewrite of its BLINDINGCAN backdoor on a machine in Japan in November 2026; how it got in is unknown. Operators deployed a keylogger and tools that pull Chrome and Edge keys to decrypt saved passwords and cookies. Gen found the same loader family on two more machines, in Japan and the Philippines."
action: "Check %LOCALAPPDATA% and %APPDATA% subfolders for sspicli.dll, wininet.dll or WTSAPI32.dll, and for unexpected LSA packages or netsvcs services such as WmdmPmSp. On a hit, remove persistence, then rotate passwords used there and revoke sessions."
post_line: "Gen says the operators deployed a keylogger and tools to decrypt saved Chrome and Edge passwords and cookies."
urgent: false
cves: []
quick: true
status: ""
beat: "research"
sources:
  - {"title": "Gen Blogs", "url": "https://www.gendigital.com/blog/insights/research/lazarus-blindingcan-attack-chain", "source": "gendigital.com"}
---
