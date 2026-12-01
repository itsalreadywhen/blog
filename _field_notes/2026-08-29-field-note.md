---
layout: field_note
title: "Attackers Bypass PaperCut's First Patch, Forcing a Second"
date: 2026-08-29
summary: "PaperCut ships a second emergency patch after attackers bypass the first, GiveWP hits max severity with unauthenticated RCE, and CISA adds an actively exploited ownCloud flaw to the KEV catalog."
description: "PaperCut ships a second emergency patch after attackers bypass the first, GiveWP hits max severity with unauthenticated RCE, and CISA adds an actively exploited ownCloud flaw to the KEV catalog."
---

## Today's Field Note
Three things worth your attention, all of them being exploited right now. PaperCut released a second emergency patch for NG and MF after researchers found multiple bypasses of the first fix; attackers are chaining two flaws to hit trusted configuration and run arbitrary Java without authentication. If you patched PaperCut last week, you are not done. Separately, a maximum-severity bug in the GiveWP WordPress donation plugin gives unauthenticated attackers command execution on the host, and CISA just added ownCloud CVE-2023-49105 (CVSS 9.8) to the KEV catalog after a Chinese-speaking actor used it to steal nuclear research data from a Philippine body. Old CVEs do not retire; they wait.

## Today's Action
- Apply the latest PaperCut NG/MF emergency update immediately. The prior patch does not cover the known bypasses.
- If PaperCut is internet-facing, pull it behind a VPN or IP allowlist now and review admin config for unauthorized changes.
- Update the GiveWP plugin on every WordPress install, or disable it until you can. Scan hosts for signs of command execution.
- Patch or decommission any ownCloud instance exposed to CVE-2023-49105; check WebDAV logs for phpinfo/pre-signed URL abuse.
- Inventory these three across your estate before you assume you are unaffected. Assume exposed instances were already reached.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2023-49105**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2023-49105) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2023-49105)

## Sources

The reporting this post draws on:

- [ownCloud Flaw Exploited to Steal Nuclear Records From Philippine Research Body](https://thehackernews.com/2026/08/snowflake-github-actions-flaw-lets.html) (The Hacker News)
- [GiveWP WordPress donation plugin flaw lets hackers execute server commands](https://www.bleepingcomputer.com/news/security/givewp-wordpress-donation-plugin-flaw-lets-hackers-execute-server-commands/) (Bleeping Computer)

*The patch you shipped Friday is the bypass you read about Monday.*

## Related

- [ShinyHunters Claims 284 Million McKesson Patient Records](/2026/08/30/issue-011/)
- [PaperCut Zero-Day Exploited as 8,300+ Gitea Servers Get Hit](/field-notes/2026/08/28/field-note/)
- [The Human Factor: Security Awareness That Isn't Theater](/rtfm/2026/08/26/the-human-factor-security-awareness-that-isn-t-theater/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*