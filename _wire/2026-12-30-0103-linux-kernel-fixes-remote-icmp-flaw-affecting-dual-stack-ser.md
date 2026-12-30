---
layout: wire
title: "Linux Kernel Fixes Remote ICMP Flaw Affecting Dual-Stack Servers"
date: 2026-12-30 01:03:42 +00:00
summary: "Researcher Juan Agustin Niccolini disclosed on December 29, 2026 a Linux kernel flaw, fixed in a December 20 release, that lets an unauthenticated remote attacker's forged ICMP error make the kernel read memory out of bounds. He says dual-stack servers with an open TCP port are exposed on kernels since 2012; crashes are easy, code execution possible."
description: "Researcher Juan Agustin Niccolini disclosed on December 29, 2026 a Linux kernel flaw, fixed in a December 20 release, that lets an unauthenticated remote attacker's forged ICMP error make the kernel read memory out of bounds. He says dual-stack servers with an open TCP port are exposed on kernels since 2012; crashes are easy, code execution possible."
action: "Update to Linux v7.4 or a kernel with commit 10d1066aa67c. Meanwhile, apply the researcher's iptables rule from his site, not the list archive, per network namespace and after reboots; his L2TP rule can hang connections."
post_line: "Researcher says Linux servers running IPv4 and IPv6 with an open TCP port are exposed; crashes are easy, code execution possible."
urgent: false
cves: ["CVE-2026-157840"]
quick: true
status: ""
advisory: {"title": "ConfusedTCP: remote Linux kernel memory corruption", "url": "https://agus.red/ConfusedTCP", "source": "agus.red"}
beat: "flaw"
sources:
  - {"title": "CVE-2026-157840 \"ConfusedTCP\": Linux remote kernel memory corruption on default configuration from v3.6 (2012-09-30) to v7.4", "url": "https://seclists.org/oss-sec/2026/q4/1386", "source": "oss-security"}
  - {"title": "Re: CVE-2026-157840 \"ConfusedTCP\": Linux remote kernel memory corruption on default configuration from v3.6 (2012-09-30) to v7.4", "url": "https://seclists.org/oss-sec/2026/q4/1388", "source": "oss-security"}
  - {"title": "ConfusedTCP: remote Linux kernel memory corruption", "url": "https://agus.red/ConfusedTCP", "source": "agus.red"}
---
