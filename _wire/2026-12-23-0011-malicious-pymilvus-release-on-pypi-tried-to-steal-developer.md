---
layout: wire
title: "Malicious PyMilvus Release on PyPI Tried to Steal Developer Credentials"
date: 2026-12-23 00:11:02 +00:00
summary: "Security firms including Socket say a PyMilvus version pushed to PyPI on December 22, 2026 through the project's own release workflow tries, when imported, to collect cloud, Git and AI coding tool credentials, environment variables and shell histories. The Hacker News said it was pulled after about 30 minutes. Socket says a bug appears to stop it before it sends anything."
description: "Security firms including Socket say a PyMilvus version pushed to PyPI on December 22, 2026 through the project's own release workflow tries, when imported, to collect cloud, Git and AI coding tool credentials, environment variables and shell histories. The Hacker News said it was pulled after about 30 minutes. Socket says a bug appears to stop it before it sends anything."
action: "Remove pymilvus 3.0.6 from environments, caches, mirrors and images, and pin 3.0.5. Rotate credentials on any system that imported it."
post_line: "Runs on import and targets cloud, Git and AI tool credentials; Socket says a bug appears to stop it sending data."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "PyMilvus Supply Chain Attack Targets Cloud and AI Developer Credentials", "url": "https://socket.dev/blog/pymilvus-compromise?utm_medium=feed", "source": "Socket"}
  - {"title": "Hackers Abuse PyMilvus Release Pipeline to Target Cloud and AI Developer Credentials", "url": "https://thehackernews.com/2026/12/hackers-abuse-pymilvus-release-pipeline.html", "source": "The Hacker News"}
---
