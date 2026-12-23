---
layout: wire
title: "Trellix HX Appliances Hit by Zero-Day Attacks, Canada Warns"
date: 2026-12-23 07:03:54 +00:00
summary: "The Canadian Centre for Cyber Security warned on December 22 about attacks on Trellix HX endpoint security appliances. Trellix confirmed zero-day exploitation on December 5 after reports from a handful of customers; the flaw lets attackers take over internet-facing appliances without logging in. Its advisory covering three patched flaws, all usable without logging in, does not name which; the Dutch NCSC indicated several were exploited."
description: "The Canadian Centre for Cyber Security warned on December 22 about attacks on Trellix HX endpoint security appliances. Trellix confirmed zero-day exploitation on December 5 after reports from a handful of customers; the flaw lets attackers take over internet-facing appliances without logging in. Its advisory covering three patched flaws, all usable without logging in, does not name which; the Dutch NCSC indicated several were exploited."
action: "Confirm HX Primary has Security Content 999.108 (999.109 on 5.3.0-5.3.2), or Managed Defense equivalents, and HX-DMZ 999.110 plus Hotfix 1, installed offline. Then hunt for compromise using Trellix's indicators, available on request."
post_line: "The exploited flaw lets attackers take over internet-facing HX appliances without logging in; patches are out."
urgent: true
cves: ["CVE-2026-13403", "CVE-2026-107105", "CVE-2026-107101"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Critical Trellix Vulnerabilities Linked to Zero-Day Attacks", "url": "https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/", "source": "securityweek.com"}
  - {"title": "Trellix HX Console RCE Exploited as Zero-Day (CVE-2026-13403)", "url": "https://blog.ostorlab.co/trellix-hx-console-rce-cve-2026-13403.html", "source": "blog.ostorlab.co"}
---
