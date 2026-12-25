---
layout: wire
title: "Adoptium Bot Accounts Leak Signing Key, Temurin Listing Re-Signed"
date: 2026-12-25 07:06:50 +00:00
summary: "Workflows pushed on December 24 under two Adoptium bot accounts, which SafeDep says appear compromised, leaked CI secrets, including package-upload and Docker Hub logins, into public GitHub logs. Researchers found the leaked marketplace key signed a Temurin listing pointing at an outside host for about four minutes, with its checksum unchanged. Adoptium said it rotated affected secrets and took its API offline, with no return date as of December 25."
description: "Workflows pushed on December 24 under two Adoptium bot accounts, which SafeDep says appear compromised, leaked CI secrets, including package-upload and Docker Hub logins, into public GitHub logs. Researchers found the leaked marketplace key signed a Temurin listing pointing at an outside host for about four minutes, with its checksum unchanged. Adoptium said it rotated affected secrets and took its API offline, with no return date as of December 25."
action: "Pause apt installs and upgrades from packages.adoptium.net until Adoptium confirms a repository review. If you fetched Temurin 17.0.21.1+2 Linux x64 via the marketplace on December 24, verify its SHA-256 and GPG signature."
post_line: "The altered listing kept its checksum; Adoptium said on December 24 it rotated affected secrets and took its API offline."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL", "url": "https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html", "source": "The Hacker News"}
  - {"title": "Eclipse Temurin JDK Metadata Signing Key and Infrastructure Secrets Leaked", "url": "https://safedep.io/blog/adoptium-ci-secrets", "source": "safedep.io"}
  - {"title": "Adoptium CI Incident: Two Bot Accounts Exposed Release Secrets, Reached Azure, and Re-Signed a Temurin Marketplace Listing - StepSecurity", "url": "https://www.stepsecurity.io/blog/adoptium-ci-compromise-bot-accounts-release-secrets-azure-temurin", "source": "stepsecurity.io"}
---
