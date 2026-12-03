---
layout: field_note
title: "Compromised Claude Code Extension Planted SSH Backdoors"
date: 2026-10-30
summary: "CISA confirms active exploitation of a max-severity GitLab RCE (CVE-2026-97229) while a compromised Claude Code extension on Open VSX planted SSH backdoors on developer machines."
description: "CISA confirms active exploitation of a max-severity GitLab RCE (CVE-2026-97229) while a compromised Claude Code extension on Open VSX planted SSH backdoors on developer machines."
---

## Today's Field Note
Two items deserve your attention before coffee gets cold. CISA added CVE-2026-97229, a CVSS 10.0 integer overflow in GitLab CE/EE, to the KEV catalog with confirmed exploitation granting unauthenticated RCE (seen against Alpine Linux infrastructure), alongside an actively exploited Cisco firewall DoS flaw. Separately, the official Anthropic Claude Code extension was trojanized on the Open VSX registry via a Cursor Marketplace compromise, dropping a persistent SSH backdoor on developer hosts before being pulled. The pattern is the usual one: your CI/CD and your developers' laptops are the soft underbelly, and attackers know it. GitLab sits at the center of both your source and your pipeline, so an unauthenticated RCE there is a full-stack problem, not an app bug.

## Today's Action
- Patch GitLab CE/EE now for CVE-2026-97229; if you cannot, restrict network exposure of the instance and hunt for anomalous processes and new runner registrations.
- Apply the Cisco firewall update CISA flagged and confirm KEV compliance deadlines against your inventory.
- Audit every developer host for the compromised Claude Code extension pulled from Open VSX; check for unauthorized SSH keys in authorized_keys and unexpected sshd config changes.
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