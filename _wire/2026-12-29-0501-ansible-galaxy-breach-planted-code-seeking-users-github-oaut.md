---
layout: wire
title: "Ansible Galaxy Breach Planted Code Seeking Users' GitHub OAuth Tokens"
date: 2026-12-29 05:01:44 +00:00
summary: "The Ansible community team confirmed a security incident at Galaxy, took it offline December 26, rotated credentials and ended all sessions; it was still down December 29. StepSecurity says a publisher account let attackers run code on Galaxy's servers, query users' GitHub OAuth tokens and obtain storage credentials. It found no malicious change in 1,026 mirrored collection versions, one with untraced binaries aside, but calls that no all-clear."
description: "The Ansible community team confirmed a security incident at Galaxy, took it offline December 26, rotated credentials and ended all sessions; it was still down December 29. StepSecurity says a publisher account let attackers run code on Galaxy's servers, query users' GitHub OAuth tokens and obtain storage credentials. It found no malicious change in 1,026 mirrored collection versions, one with untraced binaries aside, but calls that no all-clear."
action: "Anyone who ever signed in to Galaxy with GitHub: revoke the Ansible Galaxy OAuth app; rotate publishing tokens. Self-hosted galaxy_ng or Private Automation Hub: set run_ansible_doc = False, review imports since December 7, rotate import-worker credentials."
post_line: "StepSecurity says a publisher account let attackers run code on Galaxy's servers; the registry was still down December 29."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Hackers Breached Ansible Galaxy and Planted Code Targeting Users’ GitHub OAuth Tokens", "url": "https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html", "source": "The Hacker News"}
  - {"title": "Ansible Galaxy Compromise: What We Verified Across 1,026 Collection Versions, and How to Check Your Exposure - StepSecurity", "url": "https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure", "source": "stepsecurity.io"}
---
