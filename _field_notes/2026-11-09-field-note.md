---
layout: field_note
title: "LNbits Tells Operators to Pull Lightning Wallet Servers Offline"
date: 2026-11-09
summary: "CISA adds an actively exploited SonicWall SonicOS MFA bypass (CVE-2026-19868) to KEV, while LNbits tells all operators to pull their Lightning wallet servers offline amid live theft."
description: "CISA adds an actively exploited SonicWall SonicOS MFA bypass (CVE-2026-19868) to KEV, while LNbits tells all operators to pull their Lightning wallet servers offline amid live theft."
---

## Today's Field Note
Two items demand hands on keyboard today. CISA added CVE-2026-19868, a SonicWall SonicOS MFA bypass (CVSS 7.1/7.5), to the KEV catalog citing reports of real-world exploitation. An authentication reinforcement flaw on an edge firewall is exactly the kind of thing that gets turned into initial access before anyone finishes reading the advisory, so treat the KEV listing as a clock already running. Separately, the LNbits project has told every operator to shut down their Bitcoin Lightning wallet servers now, after at least one operator watched roughly 0.023 BTC walk out via an exploit on new accounts, with fixes still pending. When upstream says power it off rather than patch it, they mean it.

## Today's Action
- Inventory SonicWall SonicOS appliances and apply the vendor fix for CVE-2026-19868; if you cannot patch today, restrict management and SSLVPN exposure to known IPs.
- Pull SonicOS auth and VPN logs for anomalous MFA-less logins and new sessions from unexpected geographies.
- If you run LNbits, shut the server down now and keep it offline until the project ships its pending fixes, then audit new account activity and withdrawals.
- Confirm your SonicWall is covered by a current KEV-driven patch SLA; federal timelines are a reasonable floor for everyone else.
- Add SonicWall edge devices to your priority list for the whole week, beyond today's firefight.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-19868**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19868) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19868)

## Sources

The reporting this post draws on:

- [CISA Flags SonicWall SonicOS MFA Bypass Flaw Amid Reports of Possible Exploitation](https://thehackernews.com/2026/11/cisa-flags-sonicwall-sonicos-mfa-bypass.html) (The Hacker News)
- [LNbits Urges All Operators to Shut Down Their Bitcoin Lightning Wallet Servers Amid Attacks](https://thehackernews.com/2026/11/lnbits-urges-all-operators-to-shut-down.html) (The Hacker News)

*The alarm is not the fire. The fire started earlier.*

## Related

- [SSHole and a SonicWall MFA Bypass Are Both Under Active Attack](/field-notes/2026/11/07/field-note/)
- [Bricksforge and SonicWall Max-Severity Flaws Exploited Within Days](/field-notes/2026/10/12/field-note/)
- [Crédit Mutuel Arkéa Lost $133M Through a Compromised Service Provider](/2026/11/08/issue-020/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*