---
layout: field_note
title: "Halo Says Attackers Are Exploiting self-hosted HaloPSA Servers"
date: 2026-12-29
summary: "Halo says attackers are exploiting unpatched self-hosted HaloPSA; patch it and check for compromise, update mailcow's SOGo, install PaperCut's fixes, rotate Citrix Endpoint Management cloud secrets and revoke the Ansible Galaxy OAuth app."
description: "Halo says attackers are exploiting unpatched self-hosted HaloPSA; patch it and check for compromise, update mailcow's SOGo, install PaperCut's fixes, rotate Citrix Endpoint Management cloud secrets and revoke the Ansible Galaxy OAuth app."
---

## Today's Field Note
Halo said on December 28 that attackers are exploiting unpatched self-hosted HaloPSA servers, and Huntress saw limited exploitation against one organization. The attack needs no login and could expose credentials for linked Microsoft 365 and RMM tools, so the damage may not stop at your own network. mailcow also warned of reported attacks on a no-login SOGo flaw.

## Today's Action
- **HaloPSA (self-hosted):** If you have not patched, take servers offline and apply Stable 2.250.115 or Beta 2.264.9. All self-hosted customers, patched or not, should require logins in Self Service Portal settings and check for new admin API keys and admin password resets. ([full story](/wire/2026/12/28/2044-halo-says-attackers-now-exploiting-self-hosted-halopsa-serve/))
- **mailcow (SOGo):** Run update.sh for mailcow 2026-12b (sogo image 5.12.14-2), change any hand-set DOVECOT_MASTER_PASS, run docker compose up -d, then check for compromise. Until then, use mailcow's nginx rules. For other SOGo servers, watch Alinto for a fixed release. ([full story](/wire/2026/12/29/0501-mailcow-warns-of-attacks-on-no-login-sogo-file-read-flaw/))
- **PaperCut NG/MF:** The fixes have shipped. Install 26.0.8, or 25.0.15 on 25.x (26.0.8 on Linux, macOS and 24.x or earlier). If Release Stations run separately, apply the December 10 hardening first. PaperCut says patching alone does not clean a compromised server, so check every server and rebuild compromised ones from clean backups. ([full story](/wire/2026/12/29/0501-papercut-ships-ng-mf-fixes-after-attackers-chain-flaws-for-c/))
- **Citrix Endpoint Management:** Citrix says a December 24 breach of its cloud service copied some customers' data, including directory, Wi-Fi and VPN passwords. Cloud customers should rotate all CEM-configured secrets and check enrolled devices and accounts for activity since December 24. Citrix reported exploits against unpatched self-hosted XenMobile Servers. Install 10.15 Rolling Patch 15 Hotfix or 10.16 Rolling Patch 10 Hotfix, or later (CVE-2026-90436), and check for compromise. Updated NetScaler WAF signatures help meanwhile. ([full story](/wire/2026/12/29/1054-citrix-says-attacker-stole-data-from-endpoint-management-clo/))
- **Ansible Galaxy:** StepSecurity says attackers who breached Galaxy could query users' GitHub OAuth tokens. Anyone who ever signed in to Galaxy with GitHub should revoke the Ansible Galaxy OAuth app and rotate publishing tokens. Self-hosted galaxy_ng or Private Automation Hub should set run_ansible_doc = False, review imports since December 7 and rotate import-worker credentials. ([full story](/wire/2026/12/29/0501-ansible-galaxy-breach-planted-code-seeking-users-github-oaut/))
- **SonicWall SMA1000, Movable Type, Rocket Terminal Emulator Web Edition:** CISA added flaws in all three to its exploited list, with a December 31 federal deadline (three CVEs, none needing a login). Apply each vendor's mitigations to internet-facing instances first, then check for prior compromise. Stop using any product without available mitigations. ([full story](/wire/2026/12/29/0250-cisa-adds-sonicwall-sma1000-movable-type-rocket-flaws-to-kev/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 30:** Adobe Experience Manager (CVE-2025-54249), Grafana (CVE-2025-4123), Liferay Portal and DXP (CVE-2024-25608), Google Chromium (CVE-2024-3157)
- **Thursday, December 31:** Rocket Software Rocket Terminal Emulator (CVE-2026-155261), SonicWall SMA1000 Appliances (CVE-2026-152654), Six Apart Movable Type (CVE-2026-139968)
- **Friday, January 1:** Acronis Backup (2 flaws)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-90436**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-90436) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-90436)

## Sources

The reporting this post draws on:

- [HaloPSA urges self-hosted users to go offline amid zero-day attacks](https://www.bleepingcomputer.com/news/security/halopsa-urges-self-hosted-users-to-go-offline-amid-zero-day-attacks/) (Bleeping Computer)
- [CISA Adds Three Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server](https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html) (The Hacker News)
- [PaperCut NG/MF Security Bulletin (29 Dec 2026)](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/) (papercut.com)
- [Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation](https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html) (The Hacker News)
- [Public "Halo2Shell" Exploit Gives Unauthenticated Attackers SYSTEM Access on HaloPSA Servers](https://www.huntress.com/blog/halo2shell-halopsa) (Huntress)
- [PaperCut Ships Urgent Patches After Attackers Chain Up to 4 Flaws for Remote Code Execution](https://thehackernews.com/2026/12/papercut-ships-urgent-patches-after.html) (The Hacker News)
- [Citrix discloses breach, urges customers to rotate credentials](https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/) (Bleeping Computer)

*Patching closes the door. It doesn't tell you who already came in.*

## Related

- [HaloPSA no-login Exploit Chain Is Public, self-hosted Fixes Are Out](/field-notes/2026/12/28/field-note/)
- [Warn Staff About FaceStealer's Fake audio-fix Video Call Lure](/field-notes/2026/12/27/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*