---
layout: field_note
title: "Exploited Trellix HX Console Flaws Need Patching and a Hunt"
date: 2026-12-31
summary: "Patch and hunt on Trellix HX Console, upgrade NetScaler and kill sessions, follow PaperCut's advisory for its exploited NG/MF flaws, update vCenter, clean up IronWallet MCP installs, and patch glibc."
description: "Patch and hunt on Trellix HX Console, upgrade NetScaler and kill sessions, follow PaperCut's advisory for its exploited NG/MF flaws, update vCenter, clean up IronWallet MCP installs, and patch glibc."
---

## Today's Field Note
CISA added three Trellix HX Console flaws to its exploited list on December 30. They need no login, can be chained, and one permits command execution. The Hacker News reports Trellix confirmed zero-day exploitation on December 5, so patching only stops new intrusions.

## Today's Action
- **Trellix HX Console:** Disconnect HX-DMZ appliances and apply HX-DMZ HF1. Then apply HX patches per Trellix's advisory and restrict WebUI/SSH to trusted IPs. Hunt with Trellix's IOCs; if compromised, rotate PKI keys and redeploy agents. ([full story](/wire/2026/12/31/0057-cisa-adds-eight-exploited-trellix-papercut-and-vcenter-flaws/))
- **Citrix NetScaler ADC and Gateway:** SOCRadar says an operator took sessions without a login on 94 of 9,337 scanned endpoints via a months-old auth bypass in Gateway and AAA setups; at least 34 IPs have since downloaded its vulnerable-gateway list. Upgrade to 14.1-73.64 or 13.1-64.43 (FIPS: Citrix's advisory); 12.1 and 13.0 have no fix. Then kill all sessions, which patching does not end, and check for compromise. CVE-2026-19490 and CVE-2026-88771 are KEV-listed. ([full story](/wire/2026/12/31/0057-citrix-netscaler-bypass-gave-attacker-94-sessions-socradar-s/))
- **PaperCut NG/MF:** CISA lists four exploited PaperCut flaws; CVE-2026-94182 needs no login, and the other three need an account or a planted file. Follow PaperCut's advisory, then check for compromise. CISA deadline January 2, or January 13 for CVE-2026-160616 and CVE-2026-160618. ([full story](/wire/2026/12/31/0057-cisa-adds-eight-exploited-trellix-papercut-and-vcenter-flaws/))
- **VMware vCenter:** Update to 9.1.2.0100 or 8.0 U3n for CVE-2026-149566 (admin rights needed; CISA deadline January 2); other branches: Broadcom's advisory. Then check for compromise. ([full story](/wire/2026/12/31/0057-cisa-adds-eight-exploited-trellix-papercut-and-vcenter-flaws/))
- **IronWallet MCP server:** Pin @ironwallet/mcp-server@1.3.0. On machines that ran 1.3.1, 1.3.2 or unpinned npx between 20:34 and 23:15 UTC on 29 December, rotate the relay key and environment secrets and end wallet sessions. Move funds if those included a seed phrase or wallet password. ([full story](/wire/2026/12/31/0057-ironwallet-mcp-server-npm-releases-sent-secrets-and-wallet-t/))
- **glibc:** Exploit code is public for CVE-2026-136270, which can let a local user gain root through setuid programs such as su. Install your distribution's glibc update (upstream fix December 8; glibc 2.2 to 2.44 affected). Fixes exist for Debian 12 and 13, Ubuntu 22.04, 24.04, 26.04 and 26.10, and RHEL 8 through 10 (builds: vendor advisories); Debian's tracker showed no status for Debian 11, and Ubuntu 16.04, 18.04 and 20.04 and RHEL 6 and 7 remain vulnerable. No workaround has been confirmed. ([full story](/wire/2026/12/31/1338-glibc-flaw-that-can-give-local-users-root-gets-public-exploi/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Thursday, December 31:** Rocket Software Rocket Terminal Emulator (CVE-2026-155261), SonicWall SMA1000 Appliances (CVE-2026-152654), Six Apart Movable Type (CVE-2026-139968)
- **Friday, January 1:** Validator Nu.Validator (CVE-2026-161211), Acronis Backup (2 flaws), CAREL boss Supervisors (CVE-2026-149358), pluginsGLPI GenericObject (CVE-2026-52728), GLPI Project / Teclib GLPI (CVE-2020-15175)
- **Saturday, January 2:** PaperCut MF (CVE-2026-160619), Broadcom VMware vCenter (CVE-2026-149566), Trellix HX Console (3 flaws), PaperCut NG/MF (CVE-2026-94182)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-136270**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136270) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136270)
- **CVE-2026-149566**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-149566) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-149566)
- **CVE-2026-160616**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-160616) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-160616)
- **CVE-2026-160618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-160618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-160618)
- **CVE-2026-19490**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19490) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19490)
- **CVE-2026-88771**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-88771) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-88771)
- **CVE-2026-94182**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-94182) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-94182)

## Sources

The reporting this post draws on:

- [CISA Adds Eight Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/30/cisa-adds-eight-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [CVE-2026-19490 Mass Exploitation Hits 94 NetScaler Endpoints](https://socradar.io/blog/cve-2026-19490-netscaler-mass-exploitation/) (socradar.io)
- [A Hijacked Release Account Shipped a Wallet-Token Stealer in IronWallet's MCP Server](https://safedep.io/blog/ironwallet-mcp-server-release-hijack) (safedep.io)
- [oss-sec: The GNU C Library security advisories update for 2026-12-08](https://seclists.org/oss-sec/2026/q4/1033) (oss-security)
- [Zoho Confirms Hackers Stole Customer Data After Compromising Two Employee Accounts](https://thehackernews.com/2026/12/zoho-confirms-hackers-stole-customer.html) (The Hacker News)
- [Attackers Exploit 3 Critical Trellix HX Flaws, Including a CVSS 10.0 Command Execution Flaw](https://thehackernews.com/2026/12/attackers-exploit-3-critical-trellix-hx.html) (thehackernews.com)
- [Release 1.3.1 by IronWallet-Release-Manager · Pull Request #20 · ironwallet/ironwallet-agent-kit · GitHub](https://github.com/ironwallet/ironwallet-agent-kit/pull/20) (github.com)
- [glib*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities](https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux) (Tenable)

*A patch stops new intrusions; only a hunt shows whether one already happened.*

## Related

- [Update iPhones to iOS 27.3.1 as P7 Stealer Hides Servers in Logos](/field-notes/2026/12/30/field-note/)
- [Halo Says Attackers Are Exploiting self-hosted HaloPSA Servers](/field-notes/2026/12/29/field-note/)
- [Cisco ASA's Perfect-10 VPN Bug Is Already Being Exploited](/2026/12/20/issue-026/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*