---
layout: field_note
title: "SSHole and a SonicWall MFA Bypass Are Both Under Active Attack"
date: 2026-11-07
summary: "SonicWall's CVE-2026-19868 SAML/MFA bypass and OpenSSH's SSHole (CVE-2026-123158) are both under active exploitation, with firewalls and exposed Linux boxes taking fire within hours."
description: "SonicWall's CVE-2026-19868 SAML/MFA bypass and OpenSSH's SSHole (CVE-2026-123158) are both under active exploitation, with firewalls and exposed Linux boxes taking fire within hours."
---

## Today's Field Note
Two edge-facing auth bypasses are live, and they share a theme: your MFA assumption is only as good as the login path nobody audited. SonicWall patched CVE-2026-19868 in SonicOS, which lets an attacker who holds credentials for one login method walk past SAML checks, including SAML-enforced MFA, and it is already being exploited through SSL-VPN. Separately, OpenSSH's SSHole (CVE-2026-123158, CVSS 8.1) is drawing exploitation attempts within hours of disclosure, popping root on a honeypot by signing into passwordless accounts on musl-based Linux with PAM disabled. Neither is exotic; both are the kind of thing that turns a Tuesday into a long weekend. Patch the perimeter first, then go find the accounts you forgot had no password.

## Today's Action
- Apply SonicWall's SonicOS updates now (all seven fixes), prioritizing internet-facing SSL-VPN appliances, and review SAML/VPN auth logs for logins from unexpected methods.
- Patch OpenSSH on any musl-based Linux hosts (Alpine and similar); confirm PAM status and eliminate or lock accounts with no password set.
- Rotate SonicWall VPN credentials and reconfirm MFA enforcement end to end, beyond the SAML layer.
- Hunt now: check honeypot and edge logs for SSH root access to passwordless accounts and for SSL-VPN sessions that skipped expected MFA prompts.
- If you run Chainalysis tooling, treat all customer credentials and tokens as compromised and rotate immediately.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-123158**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123158) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123158)
- **CVE-2026-19868**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19868) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19868)

## Sources

The reporting this post draws on:

- [SonicWall Patches Exploited SonicOS Vulnerability That Weakens VPN Logins](https://www.securityweek.com/sonicwall-patches-exploited-sonicos-bug-that-weakens-vpn-logins/) (SecurityWeek)
- [Hackers Target OpenSSH SSHole Flaw Within Hours of Disclosure, Gain Root on Honeypot](https://thehackernews.com/2026/11/hackers-exploited-openssh-sshole-flaw.html) (The Hacker News)
- [SonicWall warns of new SSL-VPN MFA bypass flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/sonicwall-warns-of-new-ssl-vpn-mfa-bypass-flaw-exploited-in-attacks/) (Bleeping Computer)
- [CISA Adds One Known Exploited Vulnerability to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/06/cisa-adds-one-known-exploited-vulnerability-catalog) (CISA Advisories)

*You locked the front door. SSHole walked in through the account you forgot to give a password.*

## Related

- [Crédit Mutuel Arkéa Lost $133M Through a Compromised Service Provider](/2026/11/08/issue-020/)
- [N-able Pulls N-central Offline After 33 PoC-Backed Bugs Drop](/field-notes/2026/11/10/field-note/)
- [LNbits Tells Operators to Pull Lightning Wallet Servers Offline](/field-notes/2026/11/09/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*