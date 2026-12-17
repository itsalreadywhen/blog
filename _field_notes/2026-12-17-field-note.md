---
layout: field_note
title: "Cisco ASA and FTD Flaw CVE-2026-131524 Exploited in Attacks"
date: 2026-12-17
summary: "Attackers are exploiting a CVSS 10.0 Cisco ASA/FTD VPN flaw, a FortiWeb auth bypass that leaves admin backdoors behind after patching, and two Microsoft IIS flaws already tied to breaches at the DOJ and Trend Micro."
description: "Attackers are exploiting a CVSS 10.0 Cisco ASA/FTD VPN flaw, a FortiWeb auth bypass that leaves admin backdoors behind after patching, and two Microsoft IIS flaws already tied to breaches at the DOJ and Trend Micro."
---

## Today's Field Note
Cisco says attackers are exploiting CVE-2026-131524 (CVSS 10.0) in Secure Firewall ASA and FTD. The bug sits in the VPN web server and lets an unauthenticated attacker run code as root, or crash the device, on any box with remote-access VPN turned on. Fortinet FortiWeb's CVE-2026-142383, a GUI path traversal that grants admin access with no credentials, is being used to plant rogue admin accounts, steal TLS keys and stored credentials, and pivot internally. Those accounts stay put after the patch goes on. On Windows, NemesIIS (CVE-2026-142748) has already been used to breach a Justice Department emergency alert system and a Trend Micro IIS server, where partner portal credentials were stolen. Microsoft also confirms that IIS2Bleed, a recently patched HTTP.sys flaw, is now being exploited.

## Today's Action
- Apply the fixed ASA/FTD release listed in Cisco's advisory for CVE-2026-131524. The vulnerable web server runs only when remote-access VPN is enabled, so weigh disabling it until the upgrade is done. Check for unexplained reloads in the meantime.
- Patch FortiWeb to the build named in Fortinet's advisory for CVE-2026-142383. Then audit every admin account, delete any you can't account for, and pull the management GUI off the internet.
- If a FortiWeb box was exposed, assume its secrets are gone. Rotate the TLS certificates and keys, rotate stored credentials, and review logs from internal applications behind it for access from the appliance.
- Install Microsoft's fixes for NemesIIS and IIS2Bleed as listed in its advisories. Start with internet-facing IIS servers and confirm the patches actually landed on each one.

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

*The attackers have read the advisories. Some of them read the vendor's copy first.*

## Related

- [NemesIIS Attacks Pass 3,200 Servers as Attackers Hunt ASP.NET Keys](/field-notes/2026/12/12/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)
- [NemesIIS Flaw Exploited Against US Government Servers and Etherscan](/field-notes/2026/12/14/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*