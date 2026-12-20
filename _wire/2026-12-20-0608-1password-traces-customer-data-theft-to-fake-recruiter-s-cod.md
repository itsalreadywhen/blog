---
layout: wire
title: "1Password Traces Customer Data Theft to Fake Recruiter's Coding Test"
date: 2026-12-20 06:08:46 +00:00
summary: "1Password said December 17 that a fake recruiter's malicious coding test let an attacker take a developer's GitHub token and tag unreviewed code as a release, which ran in production for 24 minutes on November 19. It pulled names, emails, SRP sign-in data and invitation and recovery tokens for some US-hosted accounts. 1Password found no sign vaults were accessed; CrowdStrike was still checking on December 17."
description: "1Password said December 17 that a fake recruiter's malicious coding test let an attacker take a developer's GitHub token and tag unreviewed code as a release, which ran in production for 24 minutes on November 19. It pulled names, emails, SRP sign-in data and invitation and recovery tokens for some US-hosted accounts. 1Password found no sign vaults were accessed; CrowdStrike was still checking on December 17."
action: "Check that every path to production, including release tags, ships only reviewed commits, and limit release tag creation to approved automation."
post_line: "Names, emails, SRP data and recovery tokens of some US-hosted accounts taken; 1Password found no sign of vault access."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "1Password Hack Began With a Fake Job Interview and Led to Customer Account Data Theft", "url": "https://thehackernews.com/2026/12/1password-hack-began-with-fake-job.html", "source": "The Hacker News"}
  - {"title": "1Password links November security breach to fake job interview", "url": "https://www.bleepingcomputer.com/news/security/1password-links-november-security-breach-to-fake-job-interview/", "source": "Bleeping Computer"}
  - {"title": "Fake Job Interview Led to 1Password Data Breach", "url": "https://www.securityweek.com/fake-job-interview-led-to-1password-data-breach/", "source": "SecurityWeek"}
  - {"title": "1Password to ditch corporate Linux devices after bogus job interview led to breach", "url": "https://www.theregister.com/security/2026/12/18/1password-to-ditch-corporate-linux-devices-after-bogus-job-interview-led-to-breach/5317662", "source": "The Register"}
---
