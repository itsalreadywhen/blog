---
layout: field_note
title: "CISA Warns of Active PLC Attacks on U.S. Water Utilities"
date: 2026-08-01
summary: "CISA warns of active PLC attacks on U.S. water utilities, Adform's ad script was poisoned to swap crypto wallet addresses, and Adobe patched a CVSS 10.0 auth flaw in Campaign Classic."
description: "CISA warns of active PLC attacks on U.S. water utilities, Adform's ad script was poisoned to swap crypto wallet addresses, and Adobe patched a CVSS 10.0 auth flaw in Campaign Classic."
---

## Today's Field Note
Three items worth your attention. CISA is warning of a real uptick in attacks on internet-exposed PLCs across U.S. water and wastewater systems, and Minnesota is investigating incidents officials are tying to Iranian actors with a track record here. This is the same default-credential, exposed-HMI story we keep telling, except the targets treat water. Separately, ad-tech firm Adform got its JavaScript poisoned on July 27 in a clipboard-swap supply chain attack that rewrote copied crypto wallet addresses on any site loading the script, a reminder that third-party JS is code you run without reading. And Adobe patched CVE-2026-48449, a CVSS 10.0 incorrect-authorization flaw in Campaign Classic allowing code execution without user interaction, so treat any internet-facing ACC instance as urgent.

## Today's Action
- Inventory internet-exposed PLCs and HMIs in OT (water utilities especially), pull them off the public internet or behind VPN, and kill default and shared credentials per CISA's guidance.
- Patch Adobe Campaign Classic now for CVE-2026-48449, prioritizing any internet-reachable ACC instance, and review authorization logs for anomalous access.
- If you loaded Adform's ad script on July 27, notify users who may have copied wallet addresses, and audit any crypto transactions from that window.
- Add Subresource Integrity (SRI) or CSP controls on third-party scripts, particularly ad-tech, so a poisoned file cannot silently execute.
- Watch for Iranian-nexus OT TTPs in water-sector telemetry and enable alerting on unauthorized PLC logic changes.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-48449**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48449) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48449)

## Sources

The reporting this post draws on:

- [Adobe Campaign Classic CVSS 10.0 Flaw Could Run Code Without User Interaction](https://thehackernews.com/2026/08/adobe-campaign-classic-cvss-100-flaw.html) (The Hacker News)
- [Cyberattacks on Minnesota Water Systems Investigated as Officials Warn About Iranian Hackers](https://www.securityweek.com/cyberattacks-on-minnesota-water-systems-investigated-as-officials-warn-about-iranian-hackers/) (SecurityWeek)

*The pipes were exposed long before the water got dirty.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [Iran-Linked Actors Hit 30-Plus Minnesota Water Systems](/field-notes/2026/07/31/field-note/)
- [Attackers Tampered With OT Settings at Colorado Water Utilities](/field-notes/2026/09/21/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*