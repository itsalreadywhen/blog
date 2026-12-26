---
layout: wire
title: "Frappe Says Attacker Harvested Secrets Across Frappe Cloud Servers"
date: 2026-12-26 00:05:46 +00:00
summary: "Frappe says an attacker used software flaws on 23 December to reach Frappe Cloud servers and customer sites. Treat every site as affected, it says: passwords, API secrets, config credentials, encryption_key and GitHub tokens may be exposed. Frappe kept bench SSH off on 26 December. SafeDep says apparently compromised accounts leaked a short-lived Frappe bot token and up to 20 cBioPortal CI secrets, including npm and Maven Central credentials."
description: "Frappe says an attacker used software flaws on 23 December to reach Frappe Cloud servers and customer sites. Treat every site as affected, it says: passwords, API secrets, config credentials, encryption_key and GitHub tokens may be exposed. Frappe kept bench SSH off on 26 December. SafeDep says apparently compromised accounts leaked a short-lived Frappe bot token and up to 20 cBioPortal CI secrets, including npm and Maven Central credentials."
action: "Frappe Cloud customers: revoke credentials at providers, AI keys first; remove unknown API keys, Server Scripts. With email working, change encryption key resetting API secrets, two-factor (brief maintenance; connected apps stop), then add new secrets."
post_line: "Frappe says to treat every customer site as affected; passwords, API secrets and GitHub tokens may be exposed."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "CI Secrets Exposed at Frappe and cBioPortal", "url": "https://safedep.io/blog/frappe-cbioportal-ci-secrets", "source": "safedep.io"}
  - {"title": "Security Incident 2026-12-23", "url": "https://docs.frappe.io/cloud/security-incident-2026-12-23", "source": "docs.frappe.io"}
---
