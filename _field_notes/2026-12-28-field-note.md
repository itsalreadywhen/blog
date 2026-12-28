---
layout: field_note
title: "HaloPSA no-login Exploit Chain Is Public, self-hosted Fixes Are Out"
date: 2026-12-28
summary: "Patch self-hosted HaloPSA against a public no-login exploit, require portal login and hunt for earlier access, keep PaperCut NG/MF off the internet and check it for compromise until tonight's fix, then patch ActiveMQ and Vim."
description: "Patch self-hosted HaloPSA against a public no-login exploit, require portal login and hunt for earlier access, keep PaperCut NG/MF off the internet and check it for compromise until tonight's fix, then patch ActiveMQ and Vim."
---

## Today's Field Note
Researcher Sean Bales published Halo2Shell, a working no-login HaloPSA exploit chain, on December 27, Huntress said. By 06:25 UTC today, Halo had uploaded fixed self-hosted builds. HaloPSA servers can store credentials for customers' systems, so a compromised one may expose more than your own network. PaperCut's fixes for its exploited NG/MF flaws are scheduled for 23:00 UTC tonight.

## Today's Action
- **PaperCut NG/MF:** Fixes are scheduled for 23:00 UTC today; until then, keep internet-facing servers off the internet. Check now for PaperCut's listed signs of compromise, and rebuild any compromised server from a clean backup. Install 26.0.8 or 25.0.15, even if you upgraded after December 10. ([full story](/wire/2026/12/28/0728-papercut-advises-pulling-ng-mf-servers-off-internet-before-d/))
- **HaloPSA (self-hosted):** Upgrade to Stable 2.250.115 or Beta 2.264.9 (portal download, upgrader, IIS restart), then confirm the build under ? > About. Then turn on Halo's Self Service Portal settings that require login for the portal, the knowledge base and approvals/quotations. Until then, take servers offline or apply all of Halo's listed WAF rules, including blocking POST /api/tickets and /api/kbarticle/vote. Check for unfamiliar admin API apps, admin password resets and wkhtmltoimage child processes. Upgrading will not remove access gained earlier. ([full story](/wire/2026/12/28/0511-halo-takes-hosted-halopsa-offline-after-no-login-exploit-cha/))
- **Apache ActiveMQ Classic:** Upgrade to 5.19.13 or 6.4.1 (CVE-2026-149118), which may allow no-login code execution through a crafted WebSocket request. Older releases shipped WS connectors enabled, and kept config files carry that through upgrades. Until then, disable unneeded WS or WSS connectors or restrict who can reach them. ([full story](/wire/2026/12/28/0511-apache-activemq-flaw-may-allow-code-execution-without-login/))
- **Vim:** Update to 9.2.1611, which fixes a crafted-file command execution flaw in terminal Vim that works even with 'modelinestrict' on, plus five others (six CVEs). Disabling modelines leaves a tags-file route open. Distro packages may carry fixes under older version numbers; check your vendor's advisory. ([full story](/wire/2026/12/28/0358-vim-crafted-files-can-run-commands-despite-strict-modeline-s/))
- **Mistral Vibe users:** If you created Vibe sandboxes on November 3 or 4, replace every credential or secret those tasks could have stored, at the issuing service. Review the Mistral GitHub App's access and any changes pushed since November 3. ([full story](/wire/2026/12/28/0511-mistral-ai-says-intruder-accessed-some-vibe-sandboxes-in-nov/))
- **Blackboard LMS (universities):** Blackboard says attackers used a single sign-on configuration issue, and restoration has begun. Some customers must change configurations before access returns, so act on any Blackboard request. ([full story](/wire/2026/12/28/1001-blackboard-says-hackers-used-sso-configuration-issue-begins/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 30:** Adobe Experience Manager (CVE-2025-54249), Grafana (CVE-2025-4123), Liferay Portal and DXP (CVE-2024-25608), Google Chromium (CVE-2024-3157)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-149118**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-149118) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-149118)

## Sources

The reporting this post draws on:

- [Halo Takes Its Entire Hosted PSA Platform Offline After a No-Login Exploit for HaloPSA Goes Public](https://thehackernews.com/2026/12/halo-takes-its-entire-hosted-psa.html) (The Hacker News)
- [Advance notice - PaperCut NG/MF security update scheduled for Tuesday, 29 December 2026](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/) (papercut.com)
- [Arbitrary Command Execution via Key Codes Set from a Modeline in Vim < 9.2.1608 · Advisory · vim/vim · GitHub](https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh) (github.com)
- [Critical Apache ActiveMQ Flaw Allows Unauthenticated RCE on Brokers with WebSockets Enabled](https://thehackernews.com/2026/12/critical-apache-activemq-flaw-allows.html) (The Hacker News)
- [Intruder Breached Mistral AI's Vibe Sandboxes, Exposure of Customer Code and Secrets Unresolved](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html) (The Hacker News)
- [Blackboard Breach Triggers Global Learning Platform Outage](https://www.securityweek.com/blackboard-breach-triggers-global-learning-platform-outage/) (securityweek.com)
- [Public "Halo2Shell" Exploit Gives Unauthenticated Attackers SYSTEM Access on HaloPSA Servers](https://www.huntress.com/blog/halo2shell-halopsa) (Huntress)
- [Vim Flaw Can Run Commands When Users Open a Text File Despite Strict Modeline Checks](https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html) (The Hacker News)

*Patch today, PaperCut tonight, hunt anyway.*

## Related

- [Warn Staff About FaceStealer's Fake audio-fix Video Call Lure](/field-notes/2026/12/27/field-note/)
- [Frappe Cloud Breach: Rotate Every Site's Secrets Today](/field-notes/2026/12/26/field-note/)
- [Storm-3429 Added Its Own Secrets to Entra Apps After Ivanti Theft](/2026/12/27/issue-027/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*