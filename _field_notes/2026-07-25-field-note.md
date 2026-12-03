---
layout: field_note
title: "Hotel Wi-Fi DNS Campaign Harvests Microsoft 365 Credentials"
date: 2026-07-25
summary: "A public PoC for an authenticated RCE in self-managed GitLab lands the same day as an active hotel Wi-Fi DNS campaign harvesting Microsoft 365 credentials."
description: "A public PoC for an authenticated RCE in self-managed GitLab lands the same day as an active hotel Wi-Fi DNS campaign harvesting Microsoft 365 credentials."
---

## Today's Field Note
Yuhang Wu at depthfirst dropped a working PoC for an authenticated RCE in self-managed GitLab 18.11.3. No admin rights, no CI runner access, no victim interaction: an ordinary user commits two crafted Jupyter notebooks, requests the diff, and runs commands as `git`. That is every internal repo server with self-registration turned on. Separately, attackers are rewriting DNS on hotel and conference-center Wi-Fi to serve fake Microsoft 365 login pages, so your traveling execs are the soft target this week. Neither of these waits for your patch window.

## Today's Action
- Inventory self-managed GitLab instances, confirm versions, and apply the fixed release now. Do not trust "internal only" as mitigation.
- Disable open self-registration on GitLab and audit recently created accounts and any new Jupyter notebook commits with diff requests.
- Remind traveling staff: never authenticate to Microsoft 365 through a captive portal or unexpected login prompt on hotel Wi-Fi. Route them through VPN.
- Enforce [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/) (FIDO2/passkeys) on M365 so a cloned login page nets nothing usable.
- Hunt for anomalous M365 sign-ins from hospitality-area IPs and impossible-travel patterns over the last two weeks.

## Sources

The reporting this post draws on:

- [Researcher Publishes GitLab RCE PoC Letting Authenticated Users Run Commands as Git](https://thehackernews.com/2026/07/researcher-publishes-gitlab-rce-poc.html) (The Hacker News)
- [Hackers hijack hotel Wi-Fi DNS to steal Microsoft 365 accounts](https://www.bleepingcomputer.com/news/security/hackers-hijack-hotel-wi-fi-dns-to-steal-microsoft-365-accounts/) (Bleeping Computer)

*Two ways in today, and neither of them knocked.*

## Related

- [Hijacked Captive Portals Phish Traveling Staff for M365 Logins](/field-notes/2026/07/27/field-note/)
- [CVSS 10 GitLab File-Read Bug Probed Within Hours of Disclosure](/field-notes/2026/09/12/field-note/)
- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*