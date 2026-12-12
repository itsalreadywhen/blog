---
layout: field_note
title: "Arista VeloCloud Hit by Its Third Zero-Day in Four Months"
date: 2026-10-23
summary: "Arista's VeloCloud Orchestrator is under active exploitation via a critical SQL injection bug (its third zero-day in four months), China's Storm-0940 is using an AI pentest tool to hit ConnectWise tenants at scale, and the LiteLLM release pipeline was hijacked to push credential-stealing packages."
description: "Arista's VeloCloud Orchestrator is under active exploitation via a critical SQL injection bug (its third zero-day in four months), China's Storm-0940 is using an AI pentest tool to hit ConnectWise tenants at scale, and the LiteLLM release pipeline was hijacked to push credential-stealing packages."
---

## Today's Field Note
Three live fires worth your attention. Arista disclosed a critical SQL injection zero-day in VeloCloud Orchestrator, exploited in the wild, that lets any authenticated user (down to a read-only customer account) escalate to operator, the top tier of control. This is the third VeloCloud Orchestrator zero-day in four months, which tells you where attention is going. Being current on the September fix did not help. Meanwhile Microsoft tied China's Storm-0940 to the ConnectWise supply chain compromise, where an AI-enabled pentest tool called Artex automated the attack across more than 2,200 tenants, and the LiteLLM release pipeline was hijacked via stolen GitHub CLI OAuth tokens to push credential-stealing packages to PyPI and Docker. The common thread: trusted management planes and build pipelines are doing the attacker's lateral movement for them.

## Today's Action
- Patch VeloCloud Orchestrator On-Prem now per Arista's October 22 advisory, then audit VCO accounts (including read-only customer logins) for unexpected operator escalation.
- If you run ConnectWise, hunt for Storm-0940 activity across all tenants, review [privileged access](/rtfm/2026/10/28/privileged-access-management-beyond-the-vault/) grants, and rotate any credentials touched during the window.
- Pin and verify LiteLLM package and Docker image hashes, pull any versions from the compromised window, and rotate secrets and environment variables exposed to those builds.
- Rotate GitHub CLI OAuth tokens and audit which tokens can push or approve packages; enforce protected branches and required reviews on release pipelines.
- Check VeloCloud and ConnectWise logs for anomalous privilege changes and outbound connections; known IOCs will miss a fresh campaign.

## Sources

The reporting this post draws on:

- [China APT Uses AI Pentest Tool Artex in ConnectWise Attacks](https://www.securityweek.com/china-apt-uses-ai-pentest-tool-artex-in-connectwise-attacks/) (SecurityWeek)
- [Arista Warns of Critical VeloCloud SQL Injection Zero-Day Exploited in Attacks](https://thehackernews.com/2026/10/arista-warns-of-critical-velocloud-sql.html) (The Hacker News)
- [Arista patches new VeloCloud Orchestrator zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/arista-patches-new-velocloud-orchestrator-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [CISA Flags Two Actively Exploited Critical Flaws in Collabora Online and Arista VeloCloud](https://thehackernews.com/2026/10/cisa-flags-two-actively-exploited.html) (The Hacker News)

*File this one under things you already own but haven't looked at lately.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [PHP Ships Only Mitigations for an Unpatched RCE](/field-notes/2026/10/24/field-note/)
- [PHP2Shell Under Active Exploitation as LiteLLM's Pipeline Is Hijacked](/field-notes/2026/10/22/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*