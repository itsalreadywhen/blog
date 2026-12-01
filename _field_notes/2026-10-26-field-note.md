---
layout: field_note
title: "Gheist Campaign Strip-Mines GitHub Secrets From Actions Logs"
date: 2026-10-26
summary: "PHP2Shell RCE flaws (CVE-2026-109618/109619) are under active exploitation, Microsoft 365 token-replay AitM attacks hit 79 orgs, and the Gheist campaign is strip-mining GitHub secrets via Actions logs."
description: "PHP2Shell RCE flaws (CVE-2026-109618/109619) are under active exploitation, Microsoft 365 token-replay AitM attacks hit 79 orgs, and the Gheist campaign is strip-mining GitHub secrets via Actions logs."
---

## Today's Field Note

Three things are live right now, so triage accordingly. PHP2Shell (CVE-2026-109618 and CVE-2026-109619) is confirmed exploited in the wild, and while Unit 42 just walked back its attribution on one European government incident, the scanning (suspected North Korea) and exploitation attempts have not stopped. Separately, Huntress tracked a Microsoft 365 adversary-in-the-middle campaign that captured sign-in sessions and replayed tokens for 497 successful logins across 79 organizations, meaning MFA did not save anyone whose session got relayed. And Wiz documented Gheist, an automated operation using stolen GitHub tokens to plant workflows that dump repo secrets into Actions logs, then delete the runs to cover the trail. These are credential and token problems more than they are patch problems, which is exactly why they work.

## Today's Action

- Patch PHP2Shell (CVE-2026-109618, CVE-2026-109619) on any internet-facing PHP application now, and hunt for webshells and anomalous outbound connections on anything you could not patch today.
- Revoke and reissue active Microsoft 365 refresh tokens, enforce conditional access with device compliance, and hunt for sign-ins from unexpected ASNs in the July 14 to September 22 window.
- Rotate all GitHub Actions secrets and audit recent workflow runs for deleted runs or secrets printed to logs; restrict token scopes and enable push protection.
- Audit GitHub PATs and app tokens for excessive scope and unexpected origins, and kill any you cannot account for.
- Confirm your M365 logging captures token replay (non-interactive sign-ins) as well as failed password attempts.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-109618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109618)
- **CVE-2026-109619**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109619) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109619)

## Sources

The reporting this post draws on:

- [CISA Confirms Active Exploitation of Two PHP2Shell Flaws Enabling Remote Code Execution](https://thehackernews.com/2026/10/cisa-confirms-active-exploitation-of.html) (The Hacker News)
- [Gheist Uses Stolen GitHub Tokens to Steal Private Repository Secrets via Actions Logs](https://thehackernews.com/2026/10/gheist-uses-stolen-github-tokens-to.html) (The Hacker News)
- [PHP2Shell security flaws now sucessfully exploited in the wild](https://www.bleepingcomputer.com/news/security/php2shell-security-flaws-now-sucessfully-exploited-in-the-wild/) (Bleeping Computer)
- [CISA Adds Two Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/10/26/cisa-adds-two-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*Patched is not the same as safe when the attacker already has the key.*

## Related

- [PHP2Shell Under Active Exploitation as LiteLLM's Pipeline Is Hijacked](/field-notes/2026/10/22/field-note/)
- [Hijacked Maintainer Accounts Run a GitHub Actions Credential Heist](/field-notes/2026/10/10/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*