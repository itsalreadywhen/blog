---
layout: wire
title: "Linux Kernel TCP Flaw Reached Over Plain TCP in Project Zero Lab Test"
date: 2026-12-19 08:13:27 +00:00
summary: "Google Project Zero's Jann Horn triggered the Linux kernel IPv4 TCP use-after-free over one connection in research published December 18, using a kernel modified to widen the race; he does not claim the method is practical. Red Hat's bulletin, updated December 5, says disabling Multipath TCP is not a complete defense. A fix shipped in October."
description: "Google Project Zero's Jann Horn triggered the Linux kernel IPv4 TCP use-after-free over one connection in research published December 18, using a kernel modified to widen the race; he does not claim the method is practical. Red Hat's bulletin, updated December 5, says disabling Multipath TCP is not a complete defense. A fix shipped in October."
action: "Install a fixed kernel (first fixed: 5.10.272, 5.15.223, 6.1.190, 6.6.159, 6.12.113, 6.18.56, 7.2.10, 7.3, or your distro's build), then reboot."
urgent: false
cves: ["CVE-2026-98432"]
quick: true
status: ""
beat: "research"
sources:
  - {"title": "Google Finds New Way to Trigger Critical Linux Kernel Flaw Without Multipath TCP", "url": "https://thehackernews.com/2026/12/google-finds-new-way-to-trigger.html", "source": "The Hacker News"}
---
