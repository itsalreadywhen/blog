---
layout: wire
title: "Oracle Patches Database XML DB Flaw Allowing Code Execution Without Login"
date: 2026-12-20 10:37:30 +00:00
summary: "Oracle's December 15 update fixed a flaw in Oracle Database's XML DB that lets attackers run commands without logging in, given network access to the listener and an XDB service name. Datadog found Oracle Database Free exposes that service by default. NHS England rates exploitation likely; Datadog relayed Lupovis reports of scanning with a public exploit."
description: "Oracle's December 15 update fixed a flaw in Oracle Database's XML DB that lets attackers run commands without logging in, given network access to the listener and an XDB service name. Datadog found Oracle Database Free exposes that service by default. NHS England rates exploitation likely; Datadog relayed Lupovis reports of scanning with a public exploit."
action: "Apply Oracle's December 2026 database patch, which 19.33 and 23.26.4 also need; upgrade pre-19c. Until patched, partly mitigate by allowing only trusted clients on all host ports; Oracle warns this may break some applications."
post_line: "Attackers need only network access to the listener and an XDB service name; NHS England rates exploitation likely."
urgent: true
cves: ["CVE-2026-127507"]
quick: true
status: ""
advisory: {"title": "Oracle Critical Security Patch Update Advisory - December 2026", "url": "https://www.oracle.com/security-alerts/cspudec2026.html", "source": "oracle.com"}
beat: "flaw"
sources:
  - {"title": "Oracle24Shell: Pre-authentication RCE in Oracle Database (CVE-2026-127507)", "url": "https://securitylabs.datadoghq.com/articles/oracle24shell-pre-authentication-rce-oracle-database/", "source": "Datadog Security Labs"}
  - {"title": "Oracle squashes critical database bug that's been lurking since 2002", "url": "https://www.theregister.com/security/2026/12/17/oracle-squashes-critical-database-bug-thats-been-lurking-since-2002/5317373", "source": "The Register"}
  - {"title": "Oracle Critical Security Patch Update Advisory - December 2026", "url": "https://www.oracle.com/security-alerts/cspudec2026.html", "source": "oracle.com"}
---
