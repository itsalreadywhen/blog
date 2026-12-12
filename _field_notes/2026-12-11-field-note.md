---
layout: field_note
title: "NemesIIS ASP.NET Flaw Exploited on Over 2,200 Hosts"
date: 2026-12-11
summary: "NemesIIS (CVE-2026-142748) is under mass exploitation across 2,200+ hosts, alongside a second exploited IIS flaw and an actively exploited FortiManager/FortiAnalyzer auth bypass."
description: "NemesIIS (CVE-2026-142748) is under mass exploitation across 2,200+ hosts, alongside a second exploited IIS flaw and an actively exploited FortiManager/FortiAnalyzer auth bypass."
---

## Today's Field Note
Microsoft IIS is having a week. NemesIIS (CVE-2026-142748, CVSS 9.8) is an unauthenticated code-injection bug in ASP.NET on .NET Framework hosted on IIS, and it reaches default applications. It is now under mass exploitation, with more than 2,200 servers across over 2,000 organizations affected as attackers diversify payloads, and CISA added it to [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) on Dec. 9. Microsoft also shipped an out-of-band fix for a second exploited IIS remote code execution flaw, CVE-2026-105519 (CVSS 8.1), whose exploitation depends on the target application's use of ASP.NET Forms. Separately, Fortinet confirms in-the-wild exploitation of CVE-2026-147577 (CVSS 9.6), an unauthenticated authentication bypass in the FortiManager and FortiAnalyzer admin interface, which means the boxes that manage your firewalls are the ones being opened.

## Today's Action
- **Patch NemesIIS (CVE-2026-142748).** CISA lists affected .NET Framework versions 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8 and 4.8.1. Pull the fixed build for each Windows release from Microsoft's ".NET Framework Remote Code Execution Vulnerability" guidance.
- **Apply Microsoft's out-of-band update for CVE-2026-105519.** Prioritize internet-facing IIS applications using ASP.NET Forms.
- **Hunt on internet-facing IIS servers.** Patching won't remove existing access, so look for new web shells, unexpected child processes of w3wp.exe and outbound connections you can't explain.
- **Patch FortiManager and FortiAnalyzer for CVE-2026-147577.** Upgrade to 7.6.9, 8.0.3 or later. Pull the admin interface off the internet today regardless.
- **Review FortiManager and FortiAnalyzer logs.** Check for unfamiliar admin sessions, configuration pushes you didn't make, and the file /tmp/a_auth_keys.bak, which attackers left on compromised devices.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-105519**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-105519) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-105519)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)
- **CVE-2026-147577**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-147577) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-147577)

## Sources

The reporting this post draws on:

- [Critical ASP.NET NemesIIS Flaw Under Mass Exploitation, Impacting Over 2,200 Hosts](https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-under.html) (The Hacker News)
- [Exploitation of NemesIIS .NET Framework Flaw Surges](https://www.securityweek.com/exploitation-of-nemesiis-net-framework-flaw-surges/) (SecurityWeek)
- [Critical Vulnerability Impacting ASP.NET and .NET Framework Requires Immediate Patching](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching) (CISA Advisories)
- [Microsoft Issues Emergency Patch for Another Actively Exploited IIS RCE Vulnerability](https://thehackernews.com/2026/12/microsoft-releases-emergency-patch-for.html) (The Hacker News)
- [Microsoft releases emergency patch for new IIS zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/microsoft-releases-emergency-patch-for-new-iis-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [Critical Fortinet Flaw Allowing Unauthenticated Code Execution Under Active Exploitation](https://thehackernews.com/2026/12/critical-fortinet-flaw-allowing.html) (The Hacker News)
- [Fortinet warns of critical FortiManager flaw exploited in attacks](https://www.bleepingcomputer.com/news/security/fortinet-warns-of-critical-fortimanager-flaw-exploited-in-attacks/) (Bleeping Computer)
- [CISA Adds Four Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/10/cisa-adds-four-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*Patch Tuesday is a suggestion. Exploitation keeps its own schedule.*

## Related

- [Microsoft NemesIIS Flaw Draws Exploitation Attempts Within Hours](/field-notes/2026/12/09/field-note/)
- [Microsoft NemesIIS, Cisco and F5 Flaws Exploited, Added to KEV](/field-notes/2026/12/10/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*