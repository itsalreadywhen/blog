---
layout: field_note
title: "Compromised Claude Code Extension Planted SSH Backdoors"
date: 2026-10-30
summary: "CISA confirms active exploitation of a max-severity GitLab RCE (CVE-2026-97229) while a compromised Claude Code extension on Cursor's marketplace planted SSH backdoors on developer machines."
description: "CISA confirms active exploitation of a max-severity GitLab RCE (CVE-2026-97229) while a compromised Claude Code extension on Cursor's marketplace planted SSH backdoors on developer machines."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first said the trojanized Claude Code extension was on Open VSX. It was on Cursor's marketplace.*

## Today's Field Note
Two items deserve your attention before coffee gets cold. CISA added CVE-2026-97229, a CVSS 10.0 integer overflow in GitLab CE/EE, to the KEV catalog. It allows unauthenticated RCE, and an attack on Alpine Linux came close enough that the project rebuilt its GitLab server. CISA listed it alongside an actively exploited Cisco firewall DoS flaw. Separately, the official Anthropic Claude Code extension was trojanized on Cursor's marketplace, dropping a persistent SSH backdoor on developer hosts before being pulled. The pattern is the usual one: your CI/CD and your developers' laptops are the soft underbelly, and attackers know it. GitLab sits at the center of both your source and your pipeline, so an unauthenticated RCE there is a full-stack problem, not an app bug.

## Today's Action
- Patch GitLab CE/EE now for CVE-2026-97229. If you run it on your own Ruby, upgrade Ruby to 3.3.13, 3.4.12 or 4.0.9 as well, because the GitLab update alone is not enough. If you cannot patch, restrict network exposure of the instance and hunt for anomalous processes and new runner registrations.
- Apply the Cisco firewall update CISA flagged and confirm KEV compliance deadlines against your inventory.
- Audit every developer host running Cursor for Claude Code extension 2.1.312 or 2.1.313; check for unauthorized SSH keys in authorized_keys and unexpected sshd config changes.
- Rotate SSH credentials and GitLab tokens for any host or account that touched the affected versions.
- Pull and review GitLab access logs for unauthenticated requests hitting the vulnerable endpoint over the past two weeks.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-97229**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-97229) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-97229)

## Sources

The reporting this post draws on:

- [CISA Adds Actively Exploited GitLab RCE and Cisco Firewall DoS Flaws to KEV](https://thehackernews.com/2026/10/cisa-adds-actively-exploited-gitlab-rce.html) (The Hacker News)
- [Attacker Tried to Exploit Alpine Linux’s GitLab via CVSS 10.0 Flaw Its Ruby Left Open](https://thehackernews.com/2026/10/attacker-tried-to-exploit-alpine-linuxs.html) (The Hacker News)
- [Max-Severity GitLab Vulnerability Exploited Against Alpine Linux](https://www.securityweek.com/max-severity-gitlab-vulnerability-exploited-against-alpine-linux/) (SecurityWeek)
- [Malicious Claude Code extension on Cursor planted SSH backdoors](https://www.bleepingcomputer.com/news/security/malicious-claude-code-extension-on-cursor-planted-ssh-backdoors/) (Bleeping Computer)

*Your pipeline is production. Patch it like it is.*

## Related

- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)
- [Stolen Fireworks AI Key Let Attackers Trojanize a Claude Code Extension](/field-notes/2026/11/15/field-note/)
- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*