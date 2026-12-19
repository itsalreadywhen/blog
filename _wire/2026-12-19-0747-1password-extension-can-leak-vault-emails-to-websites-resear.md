---
layout: wire
title: "1Password Extension Can Leak Vault Emails to Websites, Researcher Says"
date: 2026-12-19 07:47:25 +00:00
summary: "Terra researcher Oren Yomtov says 1Password's Chromium browser extension, on default settings, lets any site visited while the vault is unlocked infer saved data by measuring its autofill menu's height as the page types guesses. 1Password has fixed leaks of names and partial card numbers, but Yomtov says email addresses still leak by default. BleepingComputer could not reproduce the leak."
description: "Terra researcher Oren Yomtov says 1Password's Chromium browser extension, on default settings, lets any site visited while the vault is unlocked infer saved data by measuring its autofill menu's height as the page types guesses. 1Password has fixed leaks of names and partial card numbers, but Yomtov says email addresses still leak by default. BleepingComputer could not reproduce the leak."
action: "Updating 1Password's browser extension is not enough: also turn off email and username autofill suggestions in its settings."
urgent: false
cves: []
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Side-channel attack could leak 1Password vault data to any site", "url": "https://www.bleepingcomputer.com/news/security/side-channel-attack-could-leak-1password-vault-data-to-any-site/", "source": "Bleeping Computer"}
---
