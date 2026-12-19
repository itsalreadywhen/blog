---
layout: wire
title: "Drupal Core JSON:API Flaw Can Expose Restricted Data Without Login"
date: 2026-12-19 19:27:29 +00:00
summary: "Drupal says attackers are exploiting a flaw in the JSON:API module of Drupal core that lets someone with no login read data the site should keep restricted. Only sites with JSON:API installed are affected. The Drupal Steward service blocks some attacks but not all, so those sites still need the update."
description: "Drupal says attackers are exploiting a flaw in the JSON:API module of Drupal core that lets someone with no login read data the site should keep restricted. Only sites with JSON:API installed are affected. The Drupal Steward service blocks some attacks but not all, so those sites still need the update."
action: "Update Drupal core to 12.0.1, 11.5.1, 11.4.15 or 10.6.24; Drupal 11.3.x and below, 8 and 9 are out of support, so upgrade. Until then, uninstall the JSON:API module."
urgent: true
cves: ["CVE-2026-154269"]
quick: true
status: "On CISA's exploited list since December 17. Federal deadline: December 20."
beat: "flaw"
advisory: {"title": "Drupal core security advisory SA-CORE-2026-020", "url": "https://www.drupal.org/sa-core-2026-020", "source": "Drupal"}
updated: "December 19: added the fixed versions and the workaround from Drupal's advisory."
sources:
  - {"title": "CISA adds Drupal Core to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-154269", "source": "CISA KEV"}
  - {"title": "Drupal core security advisory SA-CORE-2026-020", "url": "https://www.drupal.org/sa-core-2026-020", "source": "Drupal"}
---
