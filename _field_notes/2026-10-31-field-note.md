---
layout: field_note
title: "PHP2Shell Attacks Are Rooting Palo Alto Firewalls"
date: 2026-10-31
summary: "Three active-exploitation items: chained Ivanti Connect Secure flaws (now in CISA KEV), PHP2Shell attacks rooting Palo Alto firewalls, and a malicious Claude Code extension on Cursor that planted SSH backdoors."
description: "Three active-exploitation items: chained Ivanti Connect Secure flaws (now in CISA KEV), PHP2Shell attacks rooting Palo Alto firewalls, and a malicious Claude Code extension on Cursor that planted SSH backdoors."
---

## Today's Field Note
It is an edge-device day, and not a good one. CISA added two Ivanti Connect Secure flaws (including CVE-2026-111357, CVSS 8.8) to the KEV catalog after attackers chained three bugs into unauthenticated root. Meanwhile PHP2Shell is weaponizing the critical PHP CGI flaws to root Palo Alto firewalls across a pool of over 22 million exposed instances, and it has been running for more than a week. Separately, a trojanized Claude Code extension sat in Cursor's marketplace for roughly 11 hours on October 29, planting persistent SSH backdoors on up to 5,000 developer machines. Your perimeter and your developers both got hit this week, so triage accordingly.

## Today's Action
- Patch Ivanti Connect Secure now per the vendor advisory, then hunt for root-level webshells and anomalous admin sessions. Assume compromise if you were exposed and unpatched.
- Confirm your PHP/PHP-CGI builds are patched and that Palo Alto management and GlobalProtect interfaces are not internet-facing. Check PAN-OS logs for PHP2Shell indicators.
- Audit any machine that installed the Claude Code extension on Cursor around October 29. Inspect `~/.ssh/authorized_keys` for unknown keys and rotate affected credentials.
- Apply the WordPress Core RCE patch (versions 4.7 through 7.1.3) immediately. Nearly 63,000 attack attempts landed within 24 hours of disclosure.
- Pull your edge devices (Ivanti, Palo Alto, TeamViewer) into a focused [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/) and verify every one is on a supported, patched build.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-111357**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111357) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111357)

## Sources

The reporting this post draws on:

- [Attackers Chain Three Ivanti Connect Secure Flaws to Gain Unauthenticated Root Access](https://thehackernews.com/2026/10/attackers-chain-three-ivanti-connect.html) (The Hacker News)
- [Malicious Claude Code extension on Cursor planted SSH backdoors](https://www.bleepingcomputer.com/news/security/malicious-claude-code-extension-on-cursor-planted-ssh-backdoors/) (Bleeping Computer)
- [PHP2Shell Attacks Root Palo Alto Firewalls but Fail Against WordPress](https://www.securityweek.com/php2shell-attacks-root-palo-alto-firewalls-but-fail-against-wordpress/) (SecurityWeek)
- [Official Claude Code VS Code Extension Compromised to Install Persistent SSH Backdoor](https://thehackernews.com/2026/10/official-claude-code-vs-code-extension.html) (The Hacker News)

*The castle wall was always the softest part. Patch it like you believe that.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware](/field-notes/2026/07/21/field-note/)
- [Qilin and INC Exploit a Palo Alto Flaw to Bypass MFA](/field-notes/2026/10/21/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*