---
layout: wire
title: "Drupal Core JSON:API Flaw Can Expose Restricted Data Without Login"
date: 2026-12-19 19:27:29 +00:00
summary: "A missing authorization check in Drupal core's JSON:API component lets a remote attacker with no account reach certain data and values that access rules should keep restricted. CISA says attackers have exploited the flaw. The damage is information disclosure rather than code execution, but the flaw is in core itself, so Drupal site owners should check their release."
description: "A missing authorization check in Drupal core's JSON:API component lets a remote attacker with no account reach certain data and values that access rules should keep restricted. CISA says attackers have exploited the flaw. The damage is information disclosure rather than code execution, but the flaw is in core itself, so Drupal site owners should check their release."
action: "Update Drupal core per Drupal's instructions; CISA says to stop using it if no mitigation covers your branch."
urgent: true
cves: ["CVE-2026-154269"]
quick: true
status: "On CISA's exploited list since December 17. Federal deadline: December 20."
beat: "flaw"
sources:
  - {"title": "CISA adds Drupal Core to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-154269", "source": "CISA KEV"}
---
