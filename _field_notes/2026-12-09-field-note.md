---
layout: field_note
title: "Microsoft NemesIIS Flaw Draws Exploitation Attempts Within Hours"
date: 2026-12-09
summary: "Microsoft's NemesIIS ASP.NET flaw (CVE-2026-142748) drew exploitation attempts within hours of disclosure, and an Exchange OWA zero-day remains unpatched after December's Patch Tuesday."
description: "Microsoft's NemesIIS ASP.NET flaw (CVE-2026-142748) drew exploitation attempts within hours of disclosure, and an Exchange OWA zero-day remains unpatched after December's Patch Tuesday."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first named the wrong Exchange mitigation. The one to confirm is from May.*

## Today's Field Note
Microsoft fixed CVE-2026-142748 ("NemesIIS," CVSS 9.8) in December's Patch Tuesday. It is an unauthenticated remote code execution bug in classic ASP.NET on IIS servers with ASP.NET enabled, triggered by a single HTTP request. Full technical details followed, and exploitation attempts appeared in the wild within hours. The blast radius covers whatever runs on that stack, including Exchange, RD Web Access and Citrix remote access portals, which tend to sit on the internet by design. Microsoft also warned that attackers are exploiting a critical Outlook Web Access bug to read or send mail from vulnerable Exchange Server mailboxes. December's patches do not fix it.

## Today's Action
- Install the December 8 .NET Framework updates (3.5 and 4.6.2 to 4.8.1 on Windows 10, 11 and Server 2016 to 2025) on every IIS host with ASP.NET enabled, then restart. Start with internet-facing Exchange, RD Web Access and Citrix. Confirm the build against Microsoft's advisory and check that the framework component packages installed, not only the offering KB. Update third-party ASP.NET apps too. No Server 2012 update has been found.
- Inventory classic ASP.NET servers. Can't patch one today? Set Switch.System.IO.UseLegacyPathHandling to false, add Microsoft's Azure WAF rules or Akamai Rapid Rule 3000993 as stopgaps, or take it off the internet.
- Hunt IIS logs since disclosure for odd unauthenticated requests to ASP.NET endpoints, new w3wp.exe child processes and new web shells.
- For the Exchange OWA zero-day, no patch or fixed version exists, and Exchange 2016 and 2019 will never get one. Confirm each server has Microsoft's re-enabled May mitigation. Admins were told to remove it after the July update, and if it was also blocked, it won't come back on its own. Restrict OWA (VPN or allowlist) where the business can tolerate it.
- Audit mailboxes for unexpected sent items, new inbox rules and unusual OWA sessions.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)

## Sources

The reporting this post draws on:

- [Microsoft ‘NemesIIS’ Vulnerability Exploited Within Hours of Disclosure](https://www.securityweek.com/microsoft-nemesiis-vulnerability-exploited-within-hours-of-disclosure/) (SecurityWeek)
- [Critical ASP.NET NemesIIS Flaw Draws Exploitation Attempts Just Hours After Disclosure](https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-draws.html) (The Hacker News)
- [NemesIIS flaw exposes Microsoft IIS servers to zero-click attacks](https://www.bleepingcomputer.com/news/security/nemesiis-flaw-exposes-microsoft-iis-servers-to-zero-click-attacks/) (Bleeping Computer)
- [Microsoft Patches Critical ASP.NET Flaw (9.8) Enabling Unauthenticated RCE via One HTTP Request](https://thehackernews.com/2026/12/critical-microsoft-aspnet-flaw-enables.html) (The Hacker News)
- [Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day](https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day/) (Krebs on Security)
- [Microsoft’s December Patches Fix 1,300 Flaws but Not the Exchange Zero-Day](https://www.securityweek.com/microsofts-december-patches-fix-1300-flaws-but-not-the-exchange-zero-day/) (SecurityWeek)

*The patch shipped yesterday, the PoC shipped yesterday, so the attackers started yesterday too.*

## Related

- [Exchange Server SE Zero-Day CVE-2026-145693 Under Active Attack](/field-notes/2026/12/08/field-note/)
- [Brotli Bug Forces Emergency Patches Across PHP, Node.js and .NET](/field-notes/2026/10/27/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*