---
layout: field_note
title: "Gunra Ransomware Chains Fortinet and Schneider Bugs Against Infrastructure"
date: 2026-08-11
summary: "SonicWall SMA1000 flaws are under active ransomware exploitation, Gunra ransomware is chaining Fortinet and Schneider Electric bugs against critical infrastructure, and a maximum-severity Metabase SQL zero-day still has no CVE."
description: "SonicWall SMA1000 flaws are under active ransomware exploitation, Gunra ransomware is chaining Fortinet and Schneider Electric bugs against critical infrastructure, and a maximum-severity Metabase SQL zero-day still has no CVE."
---

## Today's Field Note
Three items rose above the noise, and all three are already being used against people, not theorized about. CISA confirms ransomware crews are exploiting two SonicWall SMA1000 flaws, including a maximum-severity SSRF (CVE-2025-23006), which means your remote-access appliance is now the front door. Separately, US and South Korean agencies flagged Gunra ransomware hitting healthcare, finance, and government by chaining known Fortinet and Schneider Electric vulnerabilities, the usual story of unpatched edge gear becoming a beachhead. And Metabase has a maximum-severity SQL zero-day granting remote admin access with no CVE assigned yet, so your detection tooling has nothing to key on and the blast radius reaches every downstream data source it touches.

## Today's Action
- Patch SonicWall SMA1000 appliances against CVE-2025-23006 immediately, and hunt for SSRF indicators and unexpected outbound requests from the device.
- Cross-check your Fortinet and Schneider Electric inventory against the Gunra advisory and confirm the referenced CVEs are actually remediated. Scheduled is not remediated.
- Restrict Metabase to internal networks or behind VPN until a fix lands; assume the admin console is reachable equals compromised, and rotate any database credentials it holds.
- Pull logs for anomalous admin activity across all three (new accounts, off-hours queries, config changes) rather than trusting that patching alone closes the loop.
- Prioritize edge and remote-access gear in your patch queue this week over internal, less-exposed systems.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2025-23006**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2025-23006) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2025-23006)

## Sources

The reporting this post draws on:

- [Gunra Ransomware Exploits Fortinet and Schneider Electric Flaws to Breach Networks](https://thehackernews.com/2026/08/gunra-ransomware-exploits-fortinet-and.html) (The Hacker News)
- [US and South Korea warn of Gunra ransomware targeting govt agencies](https://www.bleepingcomputer.com/news/security/us-warns-of-gunra-ransomware-attacks-against-government-critical-infrastructure/) (Bleeping Computer)
- [Gunra Ransomware Gang Exploits Fortinet Flaws, Bypasses MFA](https://www.darkreading.com/cyberattacks-data-breaches/gunra-ransomware-gang-fortinet-flaws-bypasses-mfa) (Dark Reading)
- [CISA: SonicWall SMA1000 flaws now exploited by ransomware gangs](https://www.bleepingcomputer.com/news/security/cisa-sonicwall-sma1000-flaws-now-exploited-by-ransomware-gangs/) (Bleeping Computer)

*Nobody breaks down the door when you leave the appliance unlocked.*

## Related

- [WordPress wp2shell Gets a PoC as Inc Ransomware Chains SonicWall Bugs](/field-notes/2026/07/18/field-note/)
- [Anthropic Killed Claude's Internet After It Attacked Real Websites](/2026/10/11/issue-017/)
- [Two SonicWall SMA1000 Zero-Days Hit as Microsoft Ships 570+ Patches](/field-notes/2026/07/15/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*