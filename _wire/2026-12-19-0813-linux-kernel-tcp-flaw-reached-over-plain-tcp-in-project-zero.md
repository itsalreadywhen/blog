---
layout: wire
title: "Linux Kernel TCP Flaw Reached Over Plain TCP in Project Zero Lab Test"
date: 2026-12-19 08:13:27 +00:00
summary: "Google Project Zero's Jann Horn has shown that a Linux kernel flaw rated 9.8 can be triggered over one ordinary TCP connection, without Multipath TCP. He used a modified kernel and does not claim the method is practical. But in October, Anthropic showed an exploit that gained root without a login on a server with a Multipath TCP listener. Red Hat says disabling Multipath TCP is not a complete defense."
description: "Google Project Zero's Jann Horn has shown that a Linux kernel flaw rated 9.8 can be triggered over one ordinary TCP connection, without Multipath TCP. He used a modified kernel and does not claim the method is practical. But in October, Anthropic showed an exploit that gained root without a login on a server with a Multipath TCP listener. Red Hat says disabling Multipath TCP is not a complete defense."
action: "Install a fixed kernel (first fixed: 5.10.272, 5.15.223, 6.1.190, 6.6.159, 6.12.113, 6.18.56, 7.2.10, 7.3, or your distro's build), then reboot."
urgent: false
cves: ["CVE-2026-98432"]
quick: true
status: ""
beat: "research"
updated: "December 19: added the severity score and the October exploit."
sources:
  - {"title": "Google Finds New Way to Trigger Critical Linux Kernel Flaw Without Multipath TCP", "url": "https://thehackernews.com/2026/12/google-finds-new-way-to-trigger.html", "source": "The Hacker News"}
---
