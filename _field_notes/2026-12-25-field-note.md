---
layout: field_note
title: "PaperCut NG/MF Under Active Attack: Pull Servers off the Internet"
date: 2026-12-25
summary: "Pull PaperCut NG/MF servers off the internet until the December 28 fixes are installed, hunt NemesIIS web shells, check for the anacron backdoor, and pause Adoptium apt installs."
description: "Pull PaperCut NG/MF servers off the internet until the December 28 fixes are installed, hunt NemesIIS web shells, check for the anacron backdoor, and pause Adoptium apt installs."
---

## Today's Field Note
PaperCut said on December 24 that attackers are exploiting chained flaws in internet-facing NG/MF servers. It also said recently updated releases remain vulnerable. Fixes are not due until December 28, so blocking untrusted access is the only control available today. Meanwhile, hunt for NemesIIS web shells and check Debian-family hosts for the anacron backdoor.

## Today's Action
- **PaperCut NG/MF:** Block internet access to every server, including via reverse proxies and port forwarding, keep untrusted internal networks off them, and check for compromise, such as stray plugins in server/lib-ext/. Wipe and rebuild compromised servers from clean backups. On December 28 at 23:00 UTC, install 26.0.8 or 25.0.15 for your branch; version 24 or earlier must upgrade to 26, then 26.0.8. ([full story](/wire/2026/12/24/1850-papercut-warns-of-active-attacks-on-internet-facing-ng-mf-se/))
- **Internet-facing ASP.NET servers:** The no-login NemesIIS .NET Framework flaw (CVE-2026-142748) has been on CISA's exploited list since December 9. Check for web shells, follow Microsoft's advisory, then restart IIS application pools to clear in-memory loaders. ([full story](/wire/2026/12/25/0010-artex-ai-agents-attacked-or-probed-51-us-government-bodies/))
- **anacron (Debian, Ubuntu, Kali):** Researchers said on December 24 that versions 2.3-46 through 2.3-53 and Ubuntu's 2.3-50ubuntu1 carry a backdoor that runs a matching /tmp file as root. On Debian unstable or testing, update to 2.3-53.1. Elsewhere, remove anacron if you don't need it until a fixed build ships. Look for /tmp/anacron- files of exactly 4096 bytes (not yet fired) or larger (fired). (full stories: [1](/wire/2026/12/24/2044-debian-s-anacron-package-hid-a-backdoor-able-to-run-code-as/), [2](/wire/2026/12/25/0010-anacron-backdoor-trigger-file-grows-past-4-kb-once-fired-res/))
- **Adoptium Temurin:** Pause apt installs and upgrades from packages.adoptium.net, including adoptium-ca-certificates, until Adoptium confirms a repository review. If you fetched Temurin 17.0.21.1+2 Linux x64 through the marketplace on December 24, verify its SHA-256 and GPG signature. ([full story](/wire/2026/12/25/0706-adoptium-bot-accounts-leak-signing-key-temurin-listing-re-si/))
- **Samba and Windows SMB:** Before updating Samba to 4.25.3, 4.24.10 or 4.23.14, make sure AES-128-GMAC is not the only configured signing algorithm (CVE-2026-126983). As of December 25, Microsoft was developing a Windows patch and was not aware of exploitation. Until it ships, require SMB encryption on Windows, which cuts off pre-SMB 3.0 clients. ([full story](/wire/2026/12/25/1331-microsoft-says-windows-shares-samba-s-smb-signing-flaw/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Friday, December 25:** Apple iOS and iPadOS (CVE-2026-145459), ServiceNow AI Platform (CVE-2026-138442)
- **Saturday, December 26:** Quantum CatDV (2 flaws), Six Apart Movable Type (2 flaws)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-126983**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-126983) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-126983)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)

## Sources

The reporting this post draws on:

- [PaperCut Warns of AI-Generated Attacks Targeting Internet-Facing NG/MF Servers](https://thehackernews.com/2026/12/papercut-warns-of-ai-generated-attacks.html) (The Hacker News)
- [backdoor in upstream anacron since Dec 2025](https://seclists.org/oss-sec/2026/q4/1312) (oss-security)
- [Re: backdoor in upstream anacron since Dec 2025](https://seclists.org/oss-sec/2026/q4/1324) (oss-security)
- [ARTEX Agents Against U.S. Government Networks](https://socradar.io/research/artex-agents-us-government-networks/) (socradar.io)
- [Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL](https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html) (The Hacker News)
- [In Other News: RSA Quantum Research, Polish Energy Firms Hacked, Unpatched Windows SMB Flaw](https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/) (securityweek.com)
- [Active exploitation of zero-day vulnerabilities in NG/MF servers](https://fieldeffect.com/blog/active-exploitation-of-zero-day-vulnerabilities-in-ngmf-servers) (fieldeffect.com)
- [anacron - Debian Package Tracker](https://tracker.debian.org/pkg/anacron) (tracker.debian.org)

*Merry Christmas. Keep the print servers off the internet.*

## Related

- [Patch Movable Type and Quantum CatDV, four flaws on CISA's KEV](/field-notes/2026/12/24/field-note/)
- [NemesIIS Worm Hunts Unpatched Microsoft IIS Servers on Its Own](/field-notes/2026/12/15/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*