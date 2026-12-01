---
layout: field_note
title: "SharePoint Machine-Key Theft Means Patching Alone Won't Evict Attackers"
date: 2026-07-22
summary: "SharePoint CVE-2026-50522 and the wp2shell WordPress flaws are under active exploitation with machine-key theft and rapid webshell deployment, both post-patch persistence problems."
description: "SharePoint CVE-2026-50522 and the wp2shell WordPress flaws are under active exploitation with machine-key theft and rapid webshell deployment, both post-patch persistence problems."
---

## Today's Field Note
Two live fires today, both of the "patching is not the finish line" variety. Microsoft SharePoint CVE-2026-50522 (CVSS 9.8, unauthenticated deserialization RCE, credited to DEVCORE) is being exploited in the wild following a public PoC, and watchTowr confirms attackers are pulling machine keys, which means they keep their access even after you patch. This is the fourth SharePoint bug burned in a month, so treat your servers as suspect, not clean. Meanwhile the wp2shell chain (CVE-2026-63030 and CVE-2026-60137) in WordPress Core is being exploited within hours of the fix dropping, dropping webshells and rogue plugins that outlive the update. In both cases the update stops the bleeding but does nothing about the intruder already inside.

## Today's Action
- Patch SharePoint against CVE-2026-50522 now, then rotate ASP.NET machine keys and restart IIS. A patch alone leaves stolen keys valid.
- Hunt SharePoint for unexpected .aspx files, w3wp child processes, and post-exploitation persistence. Assume compromise on any internet-facing instance.
- Patch WordPress Core against CVE-2026-63030 and CVE-2026-60137, then audit for unknown plugins, modified core files, and dropped webshells.
- Review outbound traffic and admin account changes on both platforms for signs the intruder already moved.
- Take internet-facing SharePoint offline until patched and keys rotated if you cannot do it same-day.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-50522**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-50522) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-50522)
- **CVE-2026-60137**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-60137) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-60137)
- **CVE-2026-63030**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63030) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63030)

## Sources

The reporting this post draws on:

- [Critical SharePoint RCE CVE-2026-50522 Under Active Exploitation After Public PoC](https://thehackernews.com/2026/07/critical-sharepoint-rce-cve-2026-50522.html) (The Hacker News)
- [Fourth SharePoint Vulnerability Exploited in Past Month’s Wave of Attacks](https://www.securityweek.com/fourth-sharepoint-vulnerability-exploited-in-past-months-wave-of-attacks/) (SecurityWeek)
- [WordPress wp2shell Exploitation Grows as Public Exploit Fuels Mass Scanning](https://thehackernews.com/2026/07/wordpress-wp2shell-exploitation-grows.html) (The Hacker News)
- [Critical SharePoint RCE flaw exploited to steal machine keys](https://www.bleepingcomputer.com/news/security/critical-sharepoint-rce-flaw-exploited-to-steal-machine-keys/) (Bleeping Computer)

*Patch the hole, then go find who already walked through it.*

## Related

- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)
- [FortiMail Zero-Day CVE-2026-104286 Exploited and Added to KEV](/field-notes/2026/10/02/field-note/)
- [Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware](/field-notes/2026/07/21/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*