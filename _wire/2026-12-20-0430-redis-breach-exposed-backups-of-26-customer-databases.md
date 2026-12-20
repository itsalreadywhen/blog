---
layout: wire
title: "Redis Breach Exposed Backups of 26 Customer Databases"
date: 2026-12-20 04:30:18 +00:00
summary: "Redis said attackers who broke in on December 13 reached its development and release systems, took 8.4 MB of backups from 26 entry-level databases bought through third-party services, and exposed some credentials. In a December 17 update, Redis said its review found no released software was modified, and new releases were paused while it restored build systems with new keys."
description: "Redis said attackers who broke in on December 13 reached its development and release systems, took 8.4 MB of backups from 26 entry-level databases bought through third-party services, and exposed some credentials. In a December 17 update, Redis said its review found no released software was modified, and new releases were paused while it restored build systems with new keys."
action: "If you install Redis from its official APT or RPM repositories, remove the old signing key and add the new one before your next install or update."
post_line: "Redis said on December 17 its review found no released software was modified, and new releases were paused."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Redis suffers security breach exposing customer database backups", "url": "https://www.bleepingcomputer.com/news/security/redis-suffers-security-breach-exposing-customer-database-backups/", "source": "Bleeping Computer"}
  - {"title": "Security Incident: Redis development systems", "url": "https://redis.io/blog/security-incident-redis-development-systems-122026/", "source": "redis.io"}
  - {"title": "Redis breach exposes customer database backups", "url": "https://www.techtarget.com/news/redis-breach-exposes-customer-database-backups/886364/", "source": "techtarget.com"}
---
