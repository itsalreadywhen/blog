---
layout: field_note
title: "Two Unpatched NetScaler RCE Zero-Days Under Active Exploitation"
date: 2026-09-27
summary: "Two unpatched Citrix NetScaler RCE zero-days are under active exploitation, SharePoint CVE-2026-65660 hit CISA's KEV, and ShinyHunters found a WAF bypass for the PeopleSoft flaw."
description: "Two unpatched Citrix NetScaler RCE zero-days are under active exploitation, SharePoint CVE-2026-65660 hit CISA's KEV, and ShinyHunters found a WAF bypass for the PeopleSoft flaw."
---

## Today's Field Note
Three things demand your attention, and none of them are optional. watchTowr flagged two unpatched Citrix NetScaler ADC and Gateway RCE zero-days under active exploitation, with no Citrix confirmation and no fix, which is why some admins are already pulling appliances offline rather than pray. Separately, CISA added SharePoint CVE-2026-65660 to KEV with a September 28 federal deadline, meaning it is confirmed in-the-wild and your clock is nearly out. And ShinyHunters, ever resourceful, is using a simple URL-encoding trick to slip past the WAF rules everyone deployed to mitigate Oracle PeopleSoft CVE-2026-35273, so your "compensating control" has already been compensated for. The pattern here is familiar: the mitigations you leaned on are the ones getting bypassed.

## Today's Action
- Treat internet-facing Citrix NetScaler ADC and Gateway as compromised until proven otherwise; consider taking them offline or fronting them with access controls, and hunt for post-exploitation artifacts and webshells now.
- Patch SharePoint against CVE-2026-65660 today, ahead of the September 28 KEV deadline, and review SharePoint logs for exploitation indicators.
- Do not rely on your WAF rule for PeopleSoft CVE-2026-35273; apply the actual Oracle patch and add detection for URL-encoded variants of the exploit path.
- Rotate NetScaler session secrets and credentials, and terminate active sessions once you have contained the appliances.
- Watch vendor advisories for the Citrix zero-days and stage patches so you can deploy the moment they ship.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-35273**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-35273) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-35273)
- **CVE-2026-65660**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-65660) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-65660)

## Sources

The reporting this post draws on:

- [ShinyHunters uses WAF bypass trick in Oracle PeopleSoft attacks](https://www.bleepingcomputer.com/news/security/shinyhunters-uses-waf-bypass-trick-in-oracle-peoplesoft-attacks/) (Bleeping Computer)
- [Google Warns of ShinyHunters’ Fresh Oracle PeopleSoft Campaign](https://www.securityweek.com/google-warns-of-shinyhunters-fresh-oracle-peoplesoft-campaign/) (SecurityWeek)
- [Microsoft SharePoint Flaw CVE-2026-65660 Now Exploited in Attacks](https://www.securityweek.com/microsoft-sharepoint-flaw-cve-2026-65660-now-exploited-in-attacks/) (SecurityWeek)
- [Attackers Bypass WAFs to Exploit Oracle PeopleSoft Flaw and Deploy Web Shells](https://thehackernews.com/2026/09/attackers-bypass-wafs-to-exploit-oracle.html) (The Hacker News)

*Nobody ever got breached by the vulnerability they patched.*

## Related

- [ShinyHunters Retools Its Oracle PeopleSoft Exploit](/field-notes/2026/09/28/field-note/)
- [ShinyHunters Hacked Clop, Then Robbed the Ransoms Twice](/2026/09/27/issue-015/)
- [CISA Sets a Saturday Deadline for Exploited NetScaler CVE-2026-8452](/field-notes/2026/08/27/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*