---
layout: field_note
title: "ScreenConnect Flaw Spreads Worm-Like Under Active Exploitation"
date: 2026-09-14
summary: "ConnectWise ScreenConnect, GitLab, and JFrog Artifactory are all under active exploitation right now, and the ScreenConnect flaw is spreading worm-like."
description: "ConnectWise ScreenConnect, GitLab, and JFrog Artifactory are all under active exploitation right now, and the ScreenConnect flaw is spreading worm-like."
---

## Today's Field Note

Three exploited-in-the-wild items landed together, so triage accordingly. ConnectWise patched a ScreenConnect flaw already being used in worm-like attacks, letting an attacker push and execute files over an active remote session, which is exactly the kind of thing that turns one compromised endpoint into a fleet. CISA added a max-severity GitLab vulnerability to its exploited list, and three JFrog Artifactory flaws (auth bypass plus privilege escalation to admin) are being chained to drop backdoors into your build pipeline. Meanwhile Microsoft's record 972-CVE September patch is breaking RDS and USB audio on Windows Server, so the usual "just patch everything" advice gets complicated this month. Exploited RMM and CI/CD infrastructure is not a nuisance, it is a direct path to your software supply chain.

## Today's Action

- Patch ScreenConnect immediately; if you cannot, restrict access and hunt for unexpected file transfers or child processes spawned from active sessions.
- Apply the JFrog Artifactory fixes and audit admin accounts, tokens, and any recently deployed artifacts for backdoors.
- Cross-check your GitLab version against the CISA KEV entry and patch or isolate exposed instances today.
- Stage the September Windows updates in a test ring before broad deployment; watch specifically for RDS failures and dead USB audio on Server hosts.
- Treat RMM and CI/CD platforms as tier-zero: enforce MFA, rotate service tokens, and log every remote session.

## Sources

The reporting this post draws on:

- [Microsoft: September updates cause RDS failures on Windows Server](https://www.bleepingcomputer.com/news/microsoft/microsoft-september-updates-cause-rds-failures-on-windows-server/) (Bleeping Computer)
- [Three JFrog Artifactory Flaws Exploited for Backdoor Deployment](https://www.securityweek.com/three-jfrog-artifactory-flaws-exploited-for-backdoor-deployment/) (SecurityWeek)
- [ConnectWise Patches ScreenConnect Vulnerability Exploited in Worm-Like Attacks](https://www.securityweek.com/connectwise-patches-screenconnect-vulnerability-exploited-in-worm-like-attacks/) (SecurityWeek)

*The build pipeline is production. Defend it like one.*

## Related

- [Dutch NCSC Warns of Imminent Attacks on Check Point VPN Bugs](/field-notes/2026/09/13/field-note/)
- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [N-central, RouterOS and ScreenConnect All Under Active Attack](/field-notes/2026/09/07/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*