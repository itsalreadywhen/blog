---
layout: wire
title: "Apache ActiveMQ Flaw May Allow Code Execution Without Login"
date: 2026-12-28 05:11:15 +00:00
summary: "An ActiveMQ Classic flaw fixed in new releases may let an attacker with no account run code with the broker's privileges via a crafted WebSocket request. Only brokers with a WS or WSS connector enabled and reachable are exposed. Apache says that transport is off by default. The Hacker News found older releases shipped it enabled, and kept configuration files carry that through upgrades."
description: "An ActiveMQ Classic flaw fixed in new releases may let an attacker with no account run code with the broker's privileges via a crafted WebSocket request. Only brokers with a WS or WSS connector enabled and reachable are exposed. Apache says that transport is off by default. The Hacker News found older releases shipped it enabled, and kept configuration files carry that through upgrades."
action: "Upgrade ActiveMQ Classic to 5.19.13 or 6.4.1. Until then, The Hacker News advises disabling unneeded WS or WSS connectors or restricting who can reach them."
post_line: "No account is needed, and brokers are exposed only if a WS or WSS connector is enabled and reachable."
urgent: false
cves: ["CVE-2026-149118"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Critical Apache ActiveMQ Flaw Allows Unauthenticated RCE on Brokers with WebSockets Enabled", "url": "https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html", "source": "The Hacker News"}
  - {"title": "ActiveMQ Security Fixes: 5.19.13 and 6.4.1 - Brandefense", "url": "https://brandefense.io/blog/activemq-security-fixes-december-2026/", "source": "brandefense.io"}
---
