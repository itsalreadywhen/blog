---
layout: field_note
title: "N-central Zero-Days and an Apache HTTP/2 RCE Demand Action Today"
date: 2026-11-12
summary: "N-able N-central zero-days, Apache HTTP/2 RCE, and a GitHub CI secret-stealer are all live threats demanding action today."
description: "N-able N-central zero-days, Apache HTTP/2 RCE, and a GitHub CI secret-stealer are all live threats demanding action today."
---

## Today's Field Note
Three things are already in motion. N-able pulled N-central offline after a researcher dropped 30-plus zero-days, and attackers started swinging at the unauthenticated ones before the hotfix landed, so RMM is once again the soft underbelly of every MSP downstream. Apache patched CVE-2026-119618, a critical mod_http2 RCE reachable by any unauthenticated attacker on versions 2.4.55 through 2.4.70 (fixed in 2.4.71), which ships inside RHEL whether you remember installing it or not. And an attacker burned 4,837 hijacked GitHub accounts to plant a CI secret-stealer across at least 1,806 repositories, meaning your cloud credentials may have walked out through a workflow you trust by default. None of this waits for your change window.

## Today's Action
- Patch Apache httpd to 2.4.71 now; if you cannot, disable mod_http2 or turn off HTTP/2 on internet-facing servers until you can.
- Apply N-able's N-central hotfix, confirm the platform is not internet-exposed, and hunt for admin-takeover indicators before trusting it again.
- Rotate every secret and cloud credential reachable from GitHub Actions CI, audit recent workflow runs, and enforce [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/) on all developer accounts.
- Review GitHub org audit logs for unexpected writes since Tuesday and revoke sessions/tokens on any account you cannot vouch for.
- Pull affected GitHub repos' commit history for injected workflow steps, including the subtle ones.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-119618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-119618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-119618)

## Sources

The reporting this post draws on:

- [Critical Apache HTTP/2 Flaw Could Let Unauthenticated Attackers Execute Code Remotely](https://thehackernews.com/2026/11/critical-apache-http2-flaw-could-let.html) (The Hacker News)
- [Apache Patches Critical HTTP Server RCE Found by Anthropic, Google](https://www.securityweek.com/apache-patches-critical-http-server-rce-found-by-anthropic-google/) (SecurityWeek)
- [Apache HTTP Server patches critical HTTP/2 remote code execution flaw](https://www.bleepingcomputer.com/news/security/apache-http-server-patches-critical-http-2-remote-code-execution-flaw/) (Bleeping Computer)

*Patch the thing that ships by default; that's the one they're counting on.*

## Related

- [N-central and F5 BIG-IP APM Exploited as Chrome Patches a Zero-Day](/field-notes/2026/09/09/field-note/)
- [Crédit Mutuel Arkéa Lost $133M Through a Compromised Service Provider](/2026/11/08/issue-020/)
- [Tabletop Exercises That Aren't Checkbox Drills](/rtfm/2026/11/04/tabletop-exercises-that-aren-t-checkbox-drills/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*