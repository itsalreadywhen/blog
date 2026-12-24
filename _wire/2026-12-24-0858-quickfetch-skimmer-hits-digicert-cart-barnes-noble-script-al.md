---
layout: wire
title: "QuickFetch Skimmer Hits DigiCert Cart; Barnes & Noble Script Altered"
date: 2026-12-24 08:58:12 +00:00
summary: "On December 22, Sansec found a card skimmer on DigiCert's shopping cart, planted through TransPerfect's OneLink translation service by a group it tracks as QuickFetch. It captures card numbers, CVVs, expiry dates, names and addresses. On December 21 the group altered two Clarip scripts loaded by Barnes & Noble and four other sites; Sansec says both were cleaned that day."
description: "On December 22, Sansec found a card skimmer on DigiCert's shopping cart, planted through TransPerfect's OneLink translation service by a group it tracks as QuickFetch. It captures card numbers, CVVs, expiry dates, names and addresses. On December 21 the group altered two Clarip scripts loaded by Barnes & Noble and four other sites; Sansec says both were cleaned that day."
action: "Check checkout pages and the cloud storage hosting your third-party scripts against Sansec's QuickFetch indicators. Remove altered or added files, then rotate storage keys and close public write access."
post_line: "The skimmer, planted on DigiCert's cart via TransPerfect's OneLink, captures card numbers, CVVs and expiry dates."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "DigiCert, Barnes & Noble sites compromised to steal credit cards", "url": "https://www.bleepingcomputer.com/news/security/digicert-barnes-and-noble-sites-compromised-to-steal-credit-cards/", "source": "Bleeping Computer"}
  - {"title": "QuickFetch supply chain attacks hit DigiCert and Barnes & Noble", "url": "https://sansec.io/research/quickfetch-supply-chain-attacks", "source": "sansec.io"}
---
