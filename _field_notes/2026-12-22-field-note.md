---
layout: field_note
title: "Rotate Credentials Shared with Ivanti's Cloud ITSM Today"
date: 2026-12-22
summary: "Rotate every credential shared with Ivanti's cloud ITSM, update iPhones and iPads to 27.3.1, then patch Keycloak, OpenWrt and Apache Traffic Server."
description: "Rotate every credential shared with Ivanti's cloud ITSM, update iPhones and iPads to 27.3.1, then patch Keycloak, OpenWrt and Apache Traffic Server."
---

## Today's Field Note
Ivanti suspended its cloud ITSM service on December 20 after attackers accessed a database of integration credentials customers shared with it. Microsoft says a campaign it tracks as Storm-3429 has misused those credentials since December 19 to query Microsoft Graph, search mailboxes and gain persistent access. Ivanti says a handful of customers' data may have been impacted. Nomios saw the credentials used for app sign-ins, which skip MFA, so start rotating them this morning.

## Today's Action
- **Ivanti cloud ITSM customers:** Rotate every app secret, API key and service-account credential shared with the service, starting with email and identity ones, then confirm the old ones fail. Block Tencent-based IPs. In Entra ID, check Ivanti service principal sign-ins since December 17 from unfamiliar networks and remove app credentials added without approval. ([full story](/wire/2026/12/22/0352-microsoft-ties-ivanti-credential-abuse-to-storm-3429-campaig/))
- **iPhone and iPad:** Update to iOS 27.3.1 and iPadOS 27.3.1, which fix three flaws. Apple knows of a report that a backup flaw may have been exploited against specific targeted individuals. For older iPhones and iPads, Macs, Safari and other Apple devices, install the fixed versions on Apple's security releases page. ([full story](/wire/2026/12/22/0352-apple-patches-iphone-and-ipad-flaw-that-may-have-been-exploi/))
- **Staff with older iPhones:** Kaspersky says criminals use the Coruna and DarkSword kits to infect unpatched phones from a malicious page, no tap needed. Tell staff on iOS 13 to 18 to reboot and update. If exposed, move crypto to new wallets made on a clean device and end Telegram and Instagram sessions. ([full story](/wire/2026/12/22/0953-kaspersky-criminals-use-coruna-darksword-kits-to-steal-iphon/))
- **Keycloak:** A 9.6-severity authentication bypass with a public proof-of-concept is suspected in attacks. It lets anyone with an account at a configured external identity provider log in as any local user, including realm admins. Before upgrading, export each realm's user events, admin events and identity provider configuration. Update upstream Keycloak to 26.8.3. For Red Hat build of Keycloak 26.4 and 26.6 and Red Hat Single Sign-On 7.6, install the fixed builds in Red Hat's advisory. Afterwards, sign out all active sessions and check admin accounts and role assignments against a known-good list.
- **OpenWrt:** Upgrade to 25.12.7 or later, or to uhttpd 2026.11.05~93b05e0b or newer, to fix a pre-login root command flaw. OpenWrt said on December 8 that 24.10 no longer gets security fixes. Until you upgrade, limiting web interface access to trusted networks is only a partial stopgap. ([full story](/wire/2026/12/22/0953-openwrt-fixes-pre-login-root-command-flaw-in-uhttpd-web-serv/))
- **Apache Traffic Server:** Upgrade 9.x to 9.2.17 and all 10.x releases, including 10.0.x and 10.1.x, to 10.2.2. The 39 fixes include request smuggling and an ACL bypass. ([full story](/wire/2026/12/22/0010-apache-traffic-server-patches-request-smuggling-and-acl-bypa/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 23:** F5 AI Guardrails and Red Team (CVE-2026-144435), Meta Platforms WhatsApp (CVE-2026-23871)
- **Thursday, December 24:** Palo Alto Networks PAN-OS (CVE-2026-0342)

## Sources

The reporting this post draws on:

- [Ivanti Takes Cloud ITSM Offline After Attackers Use Stolen Credentials to Access Microsoft 365](https://thehackernews.com/2026/12/ivanti-takes-cloud-itsm-offline-after.html) (The Hacker News)
- [About the security content of iOS 27.3.1 and iPadOS 27.3.1 - Apple Support](https://support.apple.com/en-us/150281) (support.apple.com)
- [Microsoft Links Ivanti Credential Abuse to Suspected AI-Assisted Storm-3429 Campaign](https://thehackernews.com/2026/12/microsoft-links-ivanti-credential-abuse.html) (The Hacker News)
- [Kaspersky uncovers iPhone attacks using Coruna and DarkSword to steal cryptocurrency and hijack Instagram and Telegram accounts](https://www.kaspersky.com/about/press-releases/kaspersky-uncovers-iphone-attacks-using-coruna-and-darksword-to-steal-cryptocurrency-and-hijack-instagram-and-telegram-accounts) (kaspersky.com)
- [Apache Traffic Server Patches 39 Vulnerabilities, Including Two CVSS 3.1 Flaws Scoring 10.0](https://thehackernews.com/2026/12/apache-traffic-server-patches-39.html) (The Hacker News)
- [Coinbase discloses vendor data breach exposing KYC verification info](https://www.bleepingcomputer.com/news/security/coinbase-discloses-vendor-data-breach-exposing-kyc-verification-info/) (Bleeping Computer)
- [OpenWRT: uhttpd pre-auth RCE etc. prior to 25.12.7](https://seclists.org/oss-sec/2026/q4/1257) (oss-security)
- [Ivanti ITSM incident: Nomios SOC findings and guidance](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/) (nomios.co.uk)

*The credentials you gave Ivanti still work until you change them.*

## Related

- [Keycloak Brokering Flaw Suspected in Attacks; Update to 26.8.3](/field-notes/2026/12/21/field-note/)
- [WhatsApp to Force iPhone Updates as Web-Based iOS Malware Spreads](/field-notes/2026/12/02/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*