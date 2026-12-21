---
layout: wire
title: "Gemini CLI, Other Open-Source Builds Ran Attacker Code From Unmerged PRs"
date: 2026-12-21 14:04:56 +00:00
summary: "Unmerged pull requests ran attacker code in builds at Gemini CLI, Genesis, tRPC and others December 18 and 19, StepSecurity and SafeDep found; researchers report a second account repeated it December 20. Opening a pull request sufficed. Gemini CLI's API key was published encrypted in a public artifact; that workflow was unchanged December 21, per The Hacker News. nodejs.org says no secrets were exposed."
description: "Unmerged pull requests ran attacker code in builds at Gemini CLI, Genesis, tRPC and others December 18 and 19, StepSecurity and SafeDep found; researchers report a second account repeated it December 20. Opening a pull request sufficed. Gemini CLI's API key was published encrypted in a public artifact; that workflow was unchanged December 21, per The Hacker News. nodejs.org says no secrets were exposed."
action: "If your CI or Vercel or Netlify previews built a fork pull request December 18 to 20, rotate every secret those builds could read, and require approval before fork builds get secrets."
post_line: "Researchers say opening a pull request was enough; Gemini CLI's API key was published encrypted in a public artifact."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Attackers Run Malicious Code in Gemini CLI and Other Builds via Unmerged Pull Requests", "url": "https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html", "source": "The Hacker News"}
  - {"title": "Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds - StepSecurity", "url": "https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack", "source": "stepsecurity.io"}
  - {"title": "Gemini CLI, Supabase, MUI and nodejs.org Leaked Secrets Through Pull Requests", "url": "https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase", "source": "safedep.io"}
---
