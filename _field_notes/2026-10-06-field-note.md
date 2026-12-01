---
layout: field_note
title: "Atlassian Ships a 9.3 Pre-Auth File Read Bug Across 8 Products"
date: 2026-10-06
summary: "Rejetto HFS servers are under active scanning for CVE-2026-61500, Atlassian ships a 9.3 pre-auth file read bug across 8 products, and Microsoft patches an out-of-band Exchange privilege escalation."
description: "Rejetto HFS servers are under active scanning for CVE-2026-61500, Atlassian ships a 9.3 pre-auth file read bug across 8 products, and Microsoft patches an out-of-band Exchange privilege escalation."
---

## Today's Field Note
Three patch-now items surfaced today, and one is already past the theoretical stage. Attackers are actively scanning for CVE-2026-61500 in Rejetto HFS, a weak signing key flaw that enables session forgery, account takeover, and RCE. Scanning is the warmup; HFS boxes tend to sit exposed and forgotten, which is exactly the profile that gets owned. Alongside that, Atlassian disclosed CVE-2026-21589 (CVSS 9.3), an unauthenticated file read across eight self-hosted Data Center products, and Microsoft pushed an out-of-band fix for CVE-2026-96940, a weak-authorization privilege escalation in Exchange Server that lets an authenticated attacker reach other users' mailboxes. None of these need novel tradecraft. They need you to still be unpatched.

## Today's Action
- Patch or take offline any internet-facing Rejetto HFS instance now; rotate signing keys and invalidate sessions after CVE-2026-61500 remediation.
- Inventory self-hosted Atlassian Data Center products (Jira, Confluence, et al.) and apply the CVE-2026-21589 fix; restrict web root exposure where patching lags.
- Apply Microsoft's out-of-band update for CVE-2026-96940 on Exchange Server, prioritizing externally reachable and admin-adjacent accounts.
- Pull web logs on HFS and Atlassian hosts for anomalous requests to known file paths and forged-session activity predating the patch.
- Confirm no leftover exposed HFS servers exist via external scan; the forgotten ones are the ones that bite.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-21589**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-21589) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-21589)
- **CVE-2026-61500**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-61500) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-61500)
- **CVE-2026-96940**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-96940) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-96940)

## Sources

The reporting this post draws on:

- [Atlassian warns of critical file-access flaw in Jira, Confluence](https://www.bleepingcomputer.com/news/security/atlassian-warns-of-critical-file-access-flaw-in-jira-confluence/) (Bleeping Computer)
- [Atlassian Data Center Flaw Draws Exploitation Attempts Within Two Hours of Public Details](https://thehackernews.com/2026/10/atlassian-data-center-flaw-draws.html) (The Hacker News)
- [Attackers Target Rejetto HFS Flaw That Enables Admin Session Forgery and RCE](https://thehackernews.com/2026/10/attackers-target-rejetto-hfs-flaw-that.html) (The Hacker News)
- [Exploitation Hits Rejetto HFS Vulnerability Discovered by AI](https://www.securityweek.com/exploitation-hits-rejetto-hfs-vulnerability-discovered-by-ai/) (SecurityWeek)

*File it, patch it, forget you ever had free time.*

## Related

- [Atlassian's CVE-2026-21589 Hits Jira, Confluence and Bitbucket](/field-notes/2026/10/07/field-note/)
- [NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited](/field-notes/2026/10/05/field-note/)
- [Anthropic Killed Claude's Internet After It Attacked Real Websites](/2026/10/11/issue-017/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*