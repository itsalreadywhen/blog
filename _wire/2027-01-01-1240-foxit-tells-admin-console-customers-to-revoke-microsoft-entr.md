---
layout: wire
title: "Foxit Tells Admin Console Customers to Revoke Microsoft Entra App Secrets"
date: 2027-01-01 12:40:29 +00:00
summary: "Foxit says attackers used a cross-tenant authorization flaw in its Admin Console to access certain customer integration settings and credentials, The Hacker News reported. Its hotfix does not revoke existing credentials. Huntress said one IP signed in with client secrets to Foxit apps in 100 tenants on December 31. Foxit blocked known attacker IPs that day and, as of January 1, was still investigating which customers were affected."
description: "Foxit says attackers used a cross-tenant authorization flaw in its Admin Console to access certain customer integration settings and credentials, The Hacker News reported. Its hotfix does not revoke existing credentials. Huntress said one IP signed in with client secrets to Foxit apps in 100 tenants on December 31. Foxit blocked known attacker IPs that day and, as of January 1, was still investigating which customers were affected."
action: "Check sign-ins from 149.88.98[.]71. Revoke Foxit's SSO/directory sync secret and older unused ones, which stops sync, not SSO; add none for now; review the app's permissions and December 31 logs for new credentials or permission changes."
post_line: "Foxit's hotfix does not revoke existing credentials; Huntress said one IP signed in to Foxit apps in 100 tenants."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets", "url": "https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html", "source": "The Hacker News"}
---
