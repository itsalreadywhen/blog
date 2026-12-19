---
layout: field_note
title: "Cisco ASA and FTD Flaw CVE-2026-131524 Exploited in Attacks"
date: 2026-12-17
summary: "Attackers are exploiting a CVSS 10.0 Cisco ASA/FTD VPN flaw, a FortiWeb auth bypass that leaves admin backdoors behind after patching, and two Microsoft IIS flaws, one tied to breaches at the DOJ and Trend Micro."
description: "Attackers are exploiting a CVSS 10.0 Cisco ASA/FTD VPN flaw, a FortiWeb auth bypass that leaves admin backdoors behind after patching, and two Microsoft IIS flaws, one tied to breaches at the DOJ and Trend Micro."
last_modified_at: 2026-12-18 20:00:00 +00:00
---

*Correction, December 18: This note first tied both Microsoft flaws to the Justice Department and Trend Micro breaches. Only NemesIIS is linked to them, and the Justice Department link is reported, not confirmed.*

## Today's Field Note
Cisco says attackers are exploiting CVE-2026-131524 (CVSS 10.0) in Secure Firewall ASA and FTD. The bug sits in the VPN web server and lets an unauthenticated attacker run code as root, or crash the device, on affected releases with SSL VPN or IKEv2 remote-access VPN client services enabled. Fortinet FortiWeb's CVE-2026-142383, a GUI path traversal that grants admin access with no credentials, is being used to plant rogue admin accounts, steal TLS keys and stored credentials, and pivot internally. Those accounts stay put after the patch goes on. On Windows, NemesIIS (CVE-2026-142748) has reportedly been used to breach a Justice Department emergency alert system and a Trend Micro IIS server, where partner portal credentials were stolen. Microsoft also confirms that IIS2Bleed, a recently patched HTTP.sys flaw, is now being exploited.

## Today's Action
- Upgrade ASA/FTD using Cisco's Software Checker, ideally to a release that also fixes four newer SSL VPN flaws. No workaround exists; consider disabling those VPN features meanwhile. Updating won't evict intruders, so review exposed boxes.
- Patch FortiWeb to 8.0.6, 7.6.10, 7.4.14 or 7.2.13, delete admin accounts you can't explain, and pull management access, SSH included, off the internet.
- If a FortiWeb box was exposed, assume its secrets are gone: reissue TLS certificates, rotate stored credentials, and check for config changes exposing internal apps, and logins to them.
- Install Microsoft's December 8 fixes for NemesIIS and IIS2Bleed, internet-facing IIS first, and confirm they landed; until then, disabling HTTP/2 and HTTP/3 in http.sys is the IIS2Bleed workaround.
- Patching doesn't invalidate stolen ASP.NET machineKeys; rotate them (Exchange SE has Reset-ExchangeAspNetKeys.ps1) and check exposed IIS servers for webshells.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-131524**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-131524) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-131524)
- **CVE-2026-142383**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142383) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142383)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)

## Sources

The reporting this post draws on:

- [Microsoft: Windows IIS2Bleed flaw now exploited in attacks](https://www.bleepingcomputer.com/news/microsoft/microsoft-flags-windows-iis2bleed-flaw-as-actively-exploited/) (Bleeping Computer)
- [Code Execution Flaw in Cisco Firewalls Exploited in Attacks](https://www.securityweek.com/code-execution-flaw-in-cisco-firewalls-exploited-in-attacks/) (SecurityWeek)
- [Hackers Exploit Critical FortiWeb Flaw to Plant Admin Backdoors that Survive Patching](https://thehackernews.com/2026/12/hackers-exploit-critical-fortiweb-flaw.html) (The Hacker News)
- [US Justice Department confirms cyberattack amid AI hacking wave](https://www.bleepingcomputer.com/news/security/us-justice-department-confirms-cyberattack-amid-ai-hacking-wave/) (Bleeping Computer)
- [Hackers exploit critical FortiWeb flaw to create rogue admin accounts](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/) (Bleeping Computer)
- [Cisco warns of max severity ASA, FTD firewall flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/cisco-warns-of-max-severity-asa-ftd-firewall-flaw-exploited-in-attacks/) (Bleeping Computer)
- [Cisco Discloses Actively Exploited CVSS 10.0 VPN RCE Flaw in ASA and FTD Firewalls](https://thehackernews.com/2026/12/cisco-discloses-actively-exploited-cvss.html) (The Hacker News)
- [Recently Patched FortiWeb Vulnerability Comes Under Attack](https://www.securityweek.com/recently-patched-fortiweb-vulnerability-comes-under-attack/) (SecurityWeek)

*The attackers have read the advisories. Cisco's arrived three months after its fix.*

## Related

- [NemesIIS Attacks Pass 3,200 Servers as Attackers Hunt ASP.NET Keys](/field-notes/2026/12/12/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)
- [NemesIIS Flaw Exploited Against US Government Servers and Etherscan](/field-notes/2026/12/14/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*