---
layout: field_note
title: "Bricksforge and SonicWall Max-Severity Flaws Exploited Within Days"
date: 2026-10-12
summary: "Two maximum-severity flaws (Bricksforge CVE-2026-85097 and SonicWall CVE-2026-102255) are under active exploitation, both days after disclosure."
description: "Two maximum-severity flaws (Bricksforge CVE-2026-85097 and SonicWall CVE-2026-102255) are under active exploitation, both days after disclosure."
---

## Today's Field Note
Two critical flaws jumped straight from disclosure to active exploitation, and neither waited for you to finish your coffee. Patchstack confirms attackers are hitting CVE-2026-85097, a CVSS 10.0 bug in the Bricksforge WordPress plugin that hands unauthenticated users arbitrary PHP execution, which means full site takeover with no credentials required. Meanwhile SonicWall's CVE-2026-102255, a pre-auth SSRF, is being exploited within days of its advisory, continuing the firm's long streak of edge devices being first through the door. WordPress plugins and perimeter appliances remain the two softest targets in most environments, and both are lit up right now. This is a patch-today situation, not a next-maintenance-window one.

## Today's Action
- Update the Bricksforge plugin to the patched release immediately, or deactivate and remove it if you cannot patch now.
- Audit WordPress upload directories and webroots for unexpected PHP files and recently modified timestamps tied to CVE-2026-85097.
- Apply SonicWall's fix for CVE-2026-102255 and restrict management interfaces to trusted IPs only.
- Review SonicWall and firewall logs for anomalous outbound requests consistent with SSRF probing of internal services and metadata endpoints.
- Rotate credentials and API keys reachable from any appliance or site you cannot confirm was patched before exploitation began.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-102255**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-102255) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-102255)
- **CVE-2026-85097**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85097) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85097)

## Sources

The reporting this post draws on:

- [Attackers Exploit CVSS 10.0 Bricksforge WordPress Flaw Enabling Unauthenticated RCE](https://thehackernews.com/2026/10/attackers-exploit-cvss-100-bricksforge.html) (The Hacker News)
- [Bricksforge WordPress Plugin Vulnerability Exploited in the Wild](https://www.securityweek.com/bricksforge-wordpress-plugin-vulnerability-exploited-in-the-wild/) (SecurityWeek)
- [Critical SonicWall Vulnerability Exploited Days After Disclosure](https://www.securityweek.com/critical-sonicwall-vulnerability-exploited-days-after-disclosure/) (SecurityWeek)
- [Critical SonicWall SMA 1000 Flaw Targeted in 135 Exploitation Attempts After Patch](https://thehackernews.com/2026/10/critical-sonicwall-sma-1000-flaw.html) (The Hacker News)

*You didn't get owned at disclosure. You got owned three days later, while you were "evaluating."*

## Related

- [CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day](/field-notes/2026/09/03/field-note/)
- [FortiBleed Attackers Lock Admins Out of FortiGate VPNs](/field-notes/2026/10/08/field-note/)
- [Anthropic Killed Claude's Internet After It Attacked Real Websites](/2026/10/11/issue-017/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*