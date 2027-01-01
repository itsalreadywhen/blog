---
layout: wire
title: "Qt TLS Certificate Check Can Be Bypassed for IPv6 Connections"
date: 2027-01-01 20:28:20 +00:00
summary: "Qt's TLS check can be bypassed on IPv6 connections, letting someone on the network path pose as the server, Mohammed al-Ramadany disclosed on December 31. He said a trusted certificate for the attacker's own IPv6 address, which GlobalSign, DigiCert and SSL.com issue, suffices; NixOS says company-name certificates also passed. NixOS and OpenBSD applied his patch; upstream Qt has not."
description: "Qt's TLS check can be bypassed on IPv6 connections, letting someone on the network path pose as the server, Mohammed al-Ramadany disclosed on December 31. He said a trusted certificate for the attacker's own IPv6 address, which GlobalSign, DigiCert and SSL.com issue, suffices; NixOS says company-name certificates also passed. NixOS and OpenBSD applied his patch; upstream Qt has not."
action: "Qt 5.9 through 6.12.1 is affected, with no upstream Qt fix as of December 31. Apply al-Ramadany's patch or a distribution update carrying it, such as OpenBSD's or NixOS's, confirming your branch includes it."
post_line: "Someone on the network path can pose as the server using a trusted certificate issued for their own IPv6 address."
urgent: false
cves: []
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Qt 5.9 to 6.12.1: TLS certificate check can be bypassed for IPv6 addresses", "url": "https://seclists.org/oss-sec/2026/q4/1425", "source": "oss-security"}
  - {"title": "qt{5,6}.qtbase: fix certificate check for IPv6 addresses by LeSuisse · Pull Request #609911 · NixOS/nixpkgs · GitHub", "url": "https://github.com/NixOS/nixpkgs/pull/609911", "source": "github.com"}
---
