---
layout: wire
title: "OpenWrt Fixes Pre-Login Root Command Flaw in uhttpd Web Server"
date: 2026-12-22 09:53:36 +00:00
summary: "OpenWrt has fixed a flaw in uhttpd, the web server behind LuCI, that lets anyone who can reach it run commands as root without logging in. Earlier releases with its ubus module are affected, but the default firewall blocks internet access, so attackers need LAN access or an allowed network. Root access was shown on one build; OpenWrt says others should be treated as exploitable."
description: "OpenWrt has fixed a flaw in uhttpd, the web server behind LuCI, that lets anyone who can reach it run commands as root without logging in. Earlier releases with its ubus module are affected, but the default firewall blocks internet access, so attackers need LAN access or an allowed network. Root access was shown on one build; OpenWrt says others should be treated as exploitable."
action: "Upgrade to OpenWrt 25.12.7 or later, or uhttpd 2026.11.05~93b05e0b or newer. OpenWrt said on December 8 that 24.10 no longer gets security fixes; until upgraded, limit web interface access to trusted networks."
post_line: "Anyone who can reach the router's web interface can run root commands without logging in; by default that means LAN access."
urgent: false
cves: []
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "OpenWRT: uhttpd pre-auth RCE etc. prior to 25.12.7", "url": "https://seclists.org/oss-sec/2026/q4/1257", "source": "oss-security"}
  - {"title": "OpenWrt Patches 13-Year-Old Router Web Interface Flaw That Can Give Attackers Root Access", "url": "https://thehackernews.com/2026/12/openwrt-patches-13-year-old-router-web.html", "source": "The Hacker News"}
---
