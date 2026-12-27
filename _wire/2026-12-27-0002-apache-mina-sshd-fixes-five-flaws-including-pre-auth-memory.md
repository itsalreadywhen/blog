---
layout: wire
title: "Apache MINA SSHD Fixes Five Flaws Including Pre-Auth Memory Exhaustion"
date: 2026-12-27 00:02:33 +00:00
summary: "Apache disclosed five flaws on December 26 in MINA SSHD, a Java library for SSH clients and servers. One may let attackers with no login take down servers by exhausting memory. Three need an account: flaws in gssapi-with-mic authentication and service request handling, and memory exhaustion via SCP with WinSCP clients. Another can let a man-in-the-middle feed clients attacker data."
description: "Apache disclosed five flaws on December 26 in MINA SSHD, a Java library for SSH clients and servers. One may let attackers with no login take down servers by exhausting memory. Three need an account: flaws in gssapi-with-mic authentication and service request handling, and memory exhaustion via SCP with WinSCP clients. Another can let a man-in-the-middle feed clients attacker data."
action: "Update Apache MINA SSHD to 2.21.0, or to 3.0.0-M8 if you run a 3.0.0 milestone, and ask vendors of products that bundle it for fixed builds."
post_line: "SSH servers and clients built on the Java library are affected, including a man-in-the-middle flaw on the client side."
urgent: false
cves: ["CVE-2026-133125", "CVE-2026-113878", "CVE-2026-145781", "CVE-2026-147699", "CVE-2026-124322"]
quick: true
status: ""
advisory: {"title": "SSHD Downloads — Apache MINA", "url": "https://mina.apache.org/sshd-project/downloads.html", "source": "mina.apache.org"}
beat: "flaw"
sources:
  - {"title": "CVE-2026-133125: Apache MINA SSHD: Pre-auth OOM", "url": "https://seclists.org/oss-sec/2026/q4/1346", "source": "oss-security"}
  - {"title": "CVE-2026-113878: Apache MINA SSHD: Missing critical step in gssapi-with-mic SSH authentication", "url": "https://seclists.org/oss-sec/2026/q4/1343", "source": "oss-security"}
  - {"title": "CVE-2026-145781: Apache MINA SSHD: Server accepts multiple service requests for the same service", "url": "https://seclists.org/oss-sec/2026/q4/1347", "source": "oss-security"}
  - {"title": "CVE-2026-147699: Apache MINA SSHD: Improper client-side authentication", "url": "https://seclists.org/oss-sec/2026/q4/1348", "source": "oss-security"}
  - {"title": "CVE-2026-124322: Apache MINA SSHD: Possible memory exhaustion in server-side SCP with WinSCP clients", "url": "https://seclists.org/oss-sec/2026/q4/1345", "source": "oss-security"}
  - {"title": "SSHD Downloads — Apache MINA", "url": "https://mina.apache.org/sshd-project/downloads.html", "source": "mina.apache.org"}
---
