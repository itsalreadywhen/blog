---
layout: field_note
title: "NemesIIS Attacks Pass 3,200 Servers as Attackers Hunt ASP.NET Keys"
date: 2026-12-12
summary: "NemesIIS exploitation of ASP.NET on IIS has passed 3,200 servers with attackers stealing machine keys, CISA has added the Vite flaw CVE-2026-140097 to KEV after Havoc deployments, and attackers are probing HTTP.sys IIS2Bleed."
description: "NemesIIS exploitation of ASP.NET on IIS has passed 3,200 servers with attackers stealing machine keys, CISA has added the Vite flaw CVE-2026-140097 to KEV after Havoc deployments, and attackers are probing HTTP.sys IIS2Bleed."
---

## Today's Field Note
NemesIIS (CVE-2026-142748) is an unauthenticated RCE in ASP.NET on .NET Framework hosted on IIS, and it now has a companion bug, CVE-2026-105519, in the [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) catalog. Attacks have hit over 3,200 servers. Microsoft says one crew used the ARTEX AI framework to search compromised hosts for machine keys and database credentials. On one server, the first command came about a second after the server compiled the attackers' code, and the searching ran for 21 minutes. If those keys leave the building, patching closes the door but leaves the attacker a copy of the key. Separately, CISA added Vite CVE-2026-140097 (CVSS 9.1) to KEV after attackers used it to deliver a Rust loader for Havoc C2. Honeypots are also seeing probes for HTTP.sys IIS2Bleed (CVE-2026-145705).

## Today's Action
- Install Tuesday's .NET Framework update (CVE-2026-142748) and Thursday's separate IIS update (CVE-2026-105519) on every IIS/ASP.NET host, default apps included, then reboot. The sources give no build numbers. The advisory linked from the NVD record lists the fixed builds.
- Rotate ASP.NET machine keys and any database or application secrets on servers that were exposed before patching. Treat them as stolen. Microsoft says patching alone does not remove access gained with stolen keys.
- Hunt IIS logs and EDR for unexpected compilation activity and for w3wp.exe spawning shells or reading config files, especially in short bursts.
- Apply Microsoft's December 2026 Patch Tuesday Windows update for IIS2Bleed (CVE-2026-145705), internet-facing IIS servers first. The sources give no build number. The advisory linked from the NVD record lists the fixed builds.
- Upgrade Vite to 6.4.6, 7.3.8, 8.1.7, 8.2.5 or 8.3.7, and vite-plus to 1.5.1, for CVE-2026-140097. Only dev servers exposed with --host or server.host are affected, so drop those settings, pull dev servers off the internet, and sweep build hosts for Havoc beacons.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-105519**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-105519) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-105519)
- **CVE-2026-140097**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-140097) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-140097)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)
- **CVE-2026-145705**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-145705) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-145705)

## Sources

The reporting this post draws on:

- [NemesIIS Hackers Use ARTEX AI to Hunt for ASP.NET Keys That Could Preserve Post-Patch Access](https://thehackernews.com/2026/12/nemesiis-hackers-use-artex-ai-to-hunt.html) (The Hacker News)
- [NemesIIS Exploitation Surges as Attackers Hunt for ASP.NET Keys](https://www.darkreading.com/vulnerabilities-threats/nemesiis-exploitation-surges-attackers-asp-net-keys) (Dark Reading)
- [Hackers Exploit Critical Vite Flaw to Deploy Havoc via Shellcode Hidden in Battery Chemistry Data](https://thehackernews.com/2026/12/hackers-exploit-critical-vite-flaw-to.html) (The Hacker News)
- [Hackers Begin Probing Microsoft IIS2Bleed Flaw as NemesIIS Attacks Hit Over 3,200 Servers](https://thehackernews.com/2026/12/hackers-begin-probing-microsoft.html) (The Hacker News)
- [CISA Adds One Known Exploited Vulnerability to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/11/cisa-adds-one-known-exploited-vulnerability-catalog) (CISA Advisories)
- [Critical Vulnerabilities Impacting ASP.NET and .NET Framework Require Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching) (CISA Advisories)

*The patch was Tuesday. The keys left Monday.*

## Related

- [NemesIIS ASP.NET Flaw Exploited on over 2,200 Hosts](/field-notes/2026/12/11/field-note/)
- [Microsoft NemesIIS Flaw Draws Exploitation Attempts Within Hours](/field-notes/2026/12/09/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*