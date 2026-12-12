---
layout: field_note
title: "Cleverbridge Confirms Stolen Card Data Including CVVs"
date: 2026-11-23
summary: "Active exploitation hits Cisco Expressway (CVE in CISA's KEV), a critical ASP.NET anti-CSRF library, and GL.iNet's cloud, while Cleverbridge confirms stolen card data including CVVs."
description: "Active exploitation hits Cisco Expressway (CVE in CISA's KEV), a critical ASP.NET anti-CSRF library, and GL.iNet's cloud, while Cleverbridge confirms stolen card data including CVVs."
---

## Today's Field Note
Four live fires today. CISA added a critical Cisco Expressway RCE to the KEV catalog after confirming in-the-wild exploitation, which means federal agencies are on the clock and everyone else should be too. Separately, CVE-2026-131914 (CVSS 9.3), an unauthenticated RCE in the legacy Idunno.AntiCsrf.dll ASP.NET library, is being exploited now, and the guidance is blunt: stop using it, there is no clean patch path for a dead dependency. GL.iNet confirmed attackers abused its GoodCloud remote management service to drop backdoors and reverse shells on routers and KVM devices, and Cleverbridge disclosed theft of card numbers and CVVs, so the blast radius extends to anyone who processed payments through them.

## Today's Action
- Patch Cisco Expressway immediately per the vendor advisory, and check KEV due dates; if you cannot patch today, restrict management interface exposure.
- Inventory your .NET apps for Idunno.AntiCsrf.dll (versions 0.9.1.0 and 0.9.1 Beta), rip it out, and replace with a maintained anti-CSRF mechanism.
- Audit GL.iNet devices for unexpected reverse shells, rogue processes, and unknown outbound connections; rotate credentials and confirm GoodCloud access is locked down.
- If you use Cleverbridge for payments, treat affected card data as compromised: find out which of your customers are affected, tell them to replace their cards, and watch for CVV-enabled card-not-present fraud.
- Pull fresh IOCs for all four and sweep logs retroactively as well as going forward.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-131914**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-131914) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-131914)

## Sources

The reporting this post draws on:

- [Hackers Exploit Critical ASP.NET Anti-CSRF Library Flaw Allowing Unauthenticated RCE](https://thehackernews.com/2026/11/hackers-exploit-critical-aspnet-anti.html) (The Hacker News)
- [CISA Adds Four Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/20/cisa-adds-four-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [Hackers Exploited GL.iNet Cloud Flaw to Install Malware on Routers and KVM Devices](https://thehackernews.com/2026/11/hackers-exploited-glinet-cloud-flaw-to.html) (The Hacker News)
- [SAP NetWeaver, Cisco Expressway Flaws Exploited in Attacks](https://www.securityweek.com/sap-netweaver-cisco-expressway-flaws-exploited-in-attacks/) (SecurityWeek)

*The library was abandoned in 2008. The attackers kept up with it.*

## Related

- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)
- [SharePoint RCE Joins KEV as Cisco Confirms Unified CM Exploitation](/field-notes/2026/07/02/field-note/)
- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*