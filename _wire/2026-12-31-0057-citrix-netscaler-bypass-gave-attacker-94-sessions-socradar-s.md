---
layout: wire
title: "Citrix NetScaler Bypass Gave Attacker 94 Sessions, SOCRadar Says"
date: 2026-12-31 00:57:38 +00:00
summary: "SOCRadar says an operator scanned 9,337 Citrix NetScaler endpoints on December 24, 2026, and obtained valid sessions on 94 without a login, via a months-old authentication bypass affecting Gateway and AAA virtual server setups. A follow-on root payload did not work. The operator's exposed list of vulnerable gateways has since been downloaded by at least 34 other IP addresses."
description: "SOCRadar says an operator scanned 9,337 Citrix NetScaler endpoints on December 24, 2026, and obtained valid sessions on 94 without a login, via a months-old authentication bypass affecting Gateway and AAA virtual server setups. A follow-on root payload did not work. The operator's exposed list of vulnerable gateways has since been downloaded by at least 34 other IP addresses."
action: "Upgrade NetScaler ADC and Gateway to 14.1-73.64 or 13.1-64.43, per SOCRadar, then terminate all active sessions, since patching does not end stolen ones. Check Citrix's advisory for FIPS builds."
post_line: "Needs no login on Gateway or AAA setups, and SOCRadar says at least 34 other IPs downloaded the vulnerable-gateway list."
urgent: true
cves: ["CVE-2026-19490", "CVE-2026-88771"]
quick: true
status: "On CISA's exploited list: CVE-2026-19490, deadline September 12; CVE-2026-88771, deadline September 30."
advisory: {"title": "CVE-2026-19490 Mass Exploitation Hits 94 NetScaler Endpoints", "url": "https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/", "source": "socradar.io"}
beat: "flaw"
sources:
  - {"title": "CVE-2026-19490 Mass Exploitation Hits 94 NetScaler Endpoints", "url": "https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/", "source": "socradar.io"}
---
