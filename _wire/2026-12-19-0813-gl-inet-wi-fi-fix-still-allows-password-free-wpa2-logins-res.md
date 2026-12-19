---
layout: wire
title: "GL.iNet Wi-Fi Fix Still Allows Password-Free WPA2 Logins, Researcher Says"
date: 2026-12-19 08:13:27 +00:00
summary: "Researcher Mohammed al-Ramadany says GL.iNet's December 18 firmware, version 4.11.5, still lets a nearby attacker join a network offering WPA2 without the password, through MediaTek's mt_wifi driver. He says WPA3-only networks remain open to a harder login takeover, and that crafted frames reboot or freeze the router. He tested a Flint 2 and published proof-of-concept code."
description: "Researcher Mohammed al-Ramadany says GL.iNet's December 18 firmware, version 4.11.5, still lets a nearby attacker join a network offering WPA2 without the password, through MediaTek's mt_wifi driver. He says WPA3-only networks remain open to a harder login takeover, and that crafted frames reboot or freeze the router. He tested a Flint 2 and published proof-of-concept code."
action: "Install firmware 4.11.5 and use WPA3-only Wi-Fi. The researcher advises moving to OpenWrt, where his login bypasses fail, though it has a disconnection flaw of its own."
urgent: false
cves: []
quick: true
status: ""
beat: "flaw"
updated: "December 19: named the firmware version, added a caveat on OpenWrt and removed a link to an unofficial firmware site."
sources:
  - {"title": "MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypasses in GL.iNet's fixed firmware and in MediaTek's own source", "url": "https://seclists.org/oss-sec/2026/q4/1247", "source": "oss-security"}
  - {"title": "PiSKuit: WPA2/WPA3 Bypasses (and more) on GL.iNet's Fixed Mediatek Driver", "url": "https://subjective.work/blog/piskuit/en.html", "source": "subjective.work"}
---
