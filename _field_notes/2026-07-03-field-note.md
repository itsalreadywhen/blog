---
layout: field_note
title: "Anubis Affiliates Ride Citrix Bleed 2 Into Ransomware Access"
date: 2026-07-03
summary: "Anubis affiliates are exploiting Citrix Bleed 2 (CVE-2025-5777) for ransomware access while FortiBleed actors monetize thousands of compromised Fortinet firewalls with a Nextcloud zero-day."
description: "Anubis affiliates are exploiting Citrix Bleed 2 (CVE-2025-5777) for ransomware access while FortiBleed actors monetize thousands of compromised Fortinet firewalls with a Nextcloud zero-day."
---

## Today's Field Note
Citrix is the story again, and it is the same story it always is. Anubis ransomware affiliates are exploiting Citrix Bleed 2 (CVE-2025-5777) for initial access, pairing memory disclosure with legitimate RMM tooling and hands-on-keyboard lateral movement. Separately, a fresh CitrixBleed variant on NetScaler is being exploited immediately after disclosure using public PoC code that pulls arbitrary memory from HTTP responses. On the perimeter's other flank, the FortiBleed crew has parked in thousands of Fortinet firewalls and is now selling that access to Inc and Lynx, stacking on a Nextcloud zero-day for good measure. If your edge is Citrix or Fortinet, assume someone is already reading your memory.

## Today's Action
- Patch NetScaler ADC/Gateway for CVE-2025-5777 and the newly disclosed variant now, then terminate all active sessions to kill tokens grabbed before you patched.
- Hunt for FortiBleed indicators on Fortinet firewalls: unexpected admin sessions, config changes, and new local accounts. Rotate all firewall and VPN credentials.
- Audit RMM tooling (AnyDesk, ScreenConnect, Atera, and similar) for unauthorized installs, a known Anubis pattern.
- Patch your Nextcloud instances and review logs for anomalous access tied to the zero-day being chained by these actors.
- Treat any Citrix or Fortinet box that was exposed pre-patch as compromised until proven otherwise, and check for staged exfil.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2025-5777**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2025-5777) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2025-5777)

## Sources

The reporting this post draws on:

- [Ransomware Groups Turn to Citrix Bleed 2, BYOVD, and Supply Chain Credentials](https://thehackernews.com/2026/07/ransomware-groups-turn-to-citrix-bleed.html) (The Hacker News)
- [FortiBleed Credential Theft Linked to INC and Lynx Ransomware Operations](https://thehackernews.com/2026/07/fortibleed-credential-theft-linked-to.html) (The Hacker News)

*Your edge device is not a perimeter. It is a doorway with your name on the deed.*

## Related

- [Medtronic Notifies 3.8 Million as Citrix Bleed 2 Feeds Ransomware](/2026/07/05/issue-003/)
- [NetScaler Exploited Again, and a 16-Year-Old KVM Escape Gets a PoC](/field-notes/2026/07/07/field-note/)
- [WordPress wp2shell Gets a PoC as Inc Ransomware Chains SonicWall Bugs](/field-notes/2026/07/18/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
