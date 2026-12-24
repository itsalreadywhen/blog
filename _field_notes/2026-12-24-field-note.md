---
layout: field_note
title: "Patch Movable Type and Quantum CatDV, four flaws on CISA's KEV"
date: 2026-12-24
summary: "Patch Movable Type and Quantum CatDV Server (exploited, federal deadline December 26), clean up pyxcp installs, check third-party scripts for the QuickFetch skimmer and check Cegid-linked bank accounts."
description: "Patch Movable Type and Quantum CatDV Server (exploited, federal deadline December 26), clean up pyxcp installs, check third-party scripts for the QuickFetch skimmer and check Cegid-linked bank accounts."
---

## Today's Field Note
CISA added four exploited flaws in Movable Type and Quantum CatDV Server to its [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) catalog on December 23, with a federal deadline of December 26. Six Apart said on December 1 that the Movable Type command injection, CVE-2026-125615, was under attack. It needs no login. Copy your web server access logs first, but don't let that delay the upgrade.

## Today's Action
- **Movable Type:** Apply Six Apart's December 1 updates (build list in its advisory), or delete mt-wizard.cgi on every copy, including staging and end-of-life 3.3 to 8.4 installs. Follow Six Apart's advisory for the Data API leak (CVE-2026-144980), and where logs show mt-wizard.cgi requests, treat the server as compromised, rotate every credential stored on it and review published pages. ([full story](/wire/2026/12/24/0009-cisa-adds-four-exploited-movable-type-and-quantum-catdv-flaw/))
- **Quantum CatDV Server:** Upgrade to 10.8.1 and check every account, administrators especially, against your list of legitimate users (CVE-2026-156441). An unknown administrator could have reached the SQL injection (CVE-2026-156442), so review application data for impact instead of only deleting the account. ([full story](/wire/2026/12/24/0009-cisa-adds-four-exploited-movable-type-and-quantum-catdv-flaw/))
- **pyxcp:** Pin 0.31.0 and delete any executable downloaded from the maintainer's GitHub releases, which Socket says still serve Windows malware; machines that ran one are compromised. On hosts that imported 0.31.1 or 0.31.2, remove the pip-cache-upd systemd user service, timer and ~/.local/bin/ binary first, then revoke and reissue every secret. ([full story](/wire/2026/12/24/0009-pyxcp-maintainer-s-github-repos-still-serve-windows-malware/))
- **Websites loading third-party scripts:** Sansec says its QuickFetch group skimmed DigiCert's cart through TransPerfect's OneLink and altered Clarip scripts. It keeps registering new domains, so diff your checkout's scripts and their cloud storage against known-good copies rather than relying on Sansec's indicators; CSP connect-src won't block its WebRTC exfiltration. Remove altered or added files, then rotate storage keys and close public write access. ([full story](/wire/2026/12/24/0858-quickfetch-skimmer-hits-digicert-cart-barnes-noble-script-al/))
- **Cegid CRB and CSB users:** Cegid took both bank-link services offline. Qonto reports low-value testing attempts on a very limited number of its accounts, so check linked accounts for small transactions you don't recognize. ([full story](/wire/2026/12/24/0811-cegid-takes-bank-links-offline-as-qonto-reports-account-test/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Thursday, December 24:** Palo Alto Networks PAN-OS (CVE-2026-0342)
- **Friday, December 25:** Apple iOS and iPadOS (CVE-2026-145459), ServiceNow AI Platform (CVE-2026-138442)
- **Saturday, December 26:** Quantum CatDV (2 flaws), Six Apart Movable Type (2 flaws)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-125615**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-125615)
- **CVE-2026-144980**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-144980) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-144980)
- **CVE-2026-156441**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-156441) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-156441)
- **CVE-2026-156442**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-156442) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-156442)

## Sources

The reporting this post draws on:

- [CISA Adds Four Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/23/cisa-adds-four-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [pyxcp Supply Chain Compromise Uncovers Widespread Malware Distribution Across GitHub](https://socket.dev/blog/pyxcp-compromise?utm_medium=feed) (Socket)
- [Hackers test bank accounts after cyberattack on French accounting software firm](https://therecord.media/hackers-test-bank-accounts-after-cyberattack-on-french-accounting-firm) (The Record)
- [DigiCert, Barnes & Noble sites compromised to steal credit cards](https://www.bleepingcomputer.com/news/security/digicert-barnes-and-noble-sites-compromised-to-steal-credit-cards/) (Bleeping Computer)
- [Movable Type mt-wizard.cgi Flaw Lets Attackers Run OS Commands, Patch Now](https://www.cyberdelegate.com/movable-type-mt-wizard-cgi-flaw-lets-attackers-run-os-commands-patch-now/) (cyberdelegate.com)
- [pyxcp 0.31.1 on PyPI is malicious (import-time download-and-execute dropper) — malicious commits pushed directly to master · Issue #351 · christoph2/pyxcp · GitHub](https://github.com/christoph2/pyxcp/issues/351) (github.com)
- [L’entreprise lyonnaise Cegid touchée par une cyberattaque - Lyon Capitale](https://www.lyoncapitale.fr/actualite/lentreprise-lyonnaise-cegid-touchee-par-une-cyberattaque) (lyoncapitale.fr)
- [QuickFetch supply chain attacks hit DigiCert and Barnes & Noble](https://sansec.io/research/quickfetch-supply-chain-attacks) (sansec.io)

*Merry Christmas. The deadline is the 26th.*

## Related

- [Trellix HX Appliances Under zero-day Attack: Patch, Then Hunt](/field-notes/2026/12/23/field-note/)
- [Rotate Credentials Shared with Ivanti's Cloud ITSM Today](/field-notes/2026/12/22/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*