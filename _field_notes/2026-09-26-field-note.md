---
layout: field_note
title: "Kiteworks Tells Customers to Physically Shut Down Servers"
date: 2026-09-26
summary: "CISA flags actively exploited SharePoint, MikroTik, and WSO2 flaws while Kiteworks tells customers to physically shut down servers over an imminent attack warning."
description: "CISA flags actively exploited SharePoint, MikroTik, and WSO2 flaws while Kiteworks tells customers to physically shut down servers over an imminent attack warning."
---

## Today's Field Note
CISA added several vulnerabilities to KEV this week with confirmed exploitation: CVE-2026-65660 (SharePoint code injection), a MikroTik RouterOS flaw, and CVE-2026-5430 (a critical WSO2 authentication bypass affecting multiple products), alongside an actively exploited Adobe Commerce bug. Separately, Kiteworks (the company formerly known as Accellion, which you may recall from the 2021 mass-exfiltration era) told customers to physically power down servers for a six-to-nine hour window over the weekend after federal intelligence warned of an imminent attack, strongly implying an unpatched zero-day. When a vendor's remediation advice is "turn it off and wait," treat the box as compromised until proven otherwise. The Accellion pattern (file-transfer appliance, targeted campaign, no patch) is not a coincidence anyone should ignore.

## Today's Action
- Patch SharePoint (CVE-2026-65660), WSO2 (CVE-2026-5430), MikroTik RouterOS, and Adobe Commerce now, or pull them off the perimeter if you cannot; CISA KEV deadlines are not suggestions.
- For Kiteworks: follow the shutdown guidance, then hunt before restarting. Review file-access and authentication logs for the exposure window and assume data touched by that appliance is at risk.
- Isolate internet-facing SharePoint and WSO2 instances behind auth or VPN until confirmed patched, and check for rogue admin accounts and webshells.
- Audit MikroTik edge devices for unauthorized config changes, new accounts, and unexpected outbound tunnels.
- Inventory every managed file-transfer and secure file-sharing appliance you run. These remain a repeat target class; know where yours live before someone else does.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-5430**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-5430) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-5430)
- **CVE-2026-65660**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-65660) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-65660)

## Sources

The reporting this post draws on:

- [CISA warns of Sharepoint, WSO2, Adobe Commerce flaws exploited in attacks](https://www.bleepingcomputer.com/news/security/cisa-warns-of-sharepoint-wso2-adobe-commerce-flaws-exploited-in-attacks/) (Bleeping Computer)
- [SharePoint RCE and MikroTik RouterOS Flaws Actively Exploited in the Wild](https://thehackernews.com/2026/09/sharepoint-rce-and-mikrotik-routeros.html) (The Hacker News)
- [WSO2 and Adobe Commerce Flaws Exploited in Attacks, Added to CISA KEV](https://thehackernews.com/2026/09/wso2-and-adobe-commerce-flaws-exploited.html) (The Hacker News)
- [Microsoft SharePoint Flaw CVE-2026-65660 Now Exploited in Attacks](https://www.securityweek.com/microsoft-sharepoint-flaw-cve-2026-65660-now-exploited-in-attacks/) (SecurityWeek)

*Turning it off is not a fix. It is a stay of execution.*

## Related

- [ShinyHunters Hacked Clop's Leak Site and Demanded a Ransom](/2026/09/27/issue-015/)
- [Adobe's StyleSmuggler Magento Zero-Day Is Under Active Exploitation](/field-notes/2026/09/08/field-note/)
- [North Korea Drained $351.6M From Bitget](/field-notes/2026/09/25/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*