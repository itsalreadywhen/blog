---
layout: field_note
title: "Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware"
date: 2026-07-21
summary: "Three flaws are under active exploitation this week: WordPress wp2shell (CVE-2026-63030 + CVE-2026-60137), ServiceNow AI Platform CVE-2026-6875, and the Palo Alto GlobalProtect bypass now driving Qilin ransomware."
description: "Three flaws are under active exploitation this week: WordPress wp2shell (CVE-2026-63030 + CVE-2026-60137), ServiceNow AI Platform CVE-2026-6875, and the Palo Alto GlobalProtect bypass now driving Qilin ransomware."
---

## Today's Field Note
The theme today is speed. WordPress wp2shell (CVE-2026-63030 chained with CVE-2026-60137) went from disclosure to mass exploitation in roughly three days, and with millions of sites in scope, "later" is not a plan. ServiceNow's CVE-2026-6875 (CVSS 9.5, unauthenticated RCE via sandbox escape) is following the same curve, in-the-wild exploitation confirmed by Defused Cyber days after patches shipped. Meanwhile Qilin has adopted the critical PAN-OS GlobalProtect auth bypass, so your edge VPN is now a ransomware on-ramp per Arctic Wolf. None of these are theoretical, and all three sit on internet-facing surfaces that attackers scan by default.

## Today's Action
- Patch WordPress plugin/core to close CVE-2026-63030 and CVE-2026-60137 now, then hunt for web shells and unexpected admin users on any site not patched before the weekend.
- Apply the ServiceNow fix for CVE-2026-6875 and audit AI Platform access logs for anomalous script execution since disclosure.
- Confirm PAN-OS GlobalProtect is patched against the auth bypass, and check for Qilin precursors (new accounts, lateral movement, staged encryptors) if your appliance was exposed.
- Pull edge appliances off the open internet where you can; management interfaces on VPN gear should not be reachable from anywhere.
- Prioritize by exposure, not CVSS alone: internet-facing WordPress, ServiceNow, and Palo Alto instances go to the front of the queue today.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-60137**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-60137) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-60137)
- **CVE-2026-63030**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63030) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63030)
- **CVE-2026-6875**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-6875) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-6875)

## Sources

The reporting this post draws on:

- [Critical ServiceNow AI Platform Flaw Exploited for Unauthenticated Code Execution](https://thehackernews.com/2026/07/critical-servicenow-ai-platform-flaw.html) (The Hacker News)
- [Critical Palo Alto VPN bug now exploited by Qilin ransomware gang](https://www.bleepingcomputer.com/news/security/critical-globalprotect-vpn-bug-now-exploited-in-ransomware-attacks/) (Bleeping Computer)
- [Palo Alto Networks to Acquire Observability Platform Provider Embrace](https://www.securityweek.com/palo-alto-networks-to-acquire-observability-platform-provider-embrace/) (SecurityWeek)
- [WordPress wp2shell Exploitation Grows as Public Exploit Fuels Mass Scanning](https://thehackernews.com/2026/07/wordpress-wp2shell-exploitation-grows.html) (The Hacker News)

*Disclosure is the starting gun, not the deadline. Move accordingly.*

## Related

- [Qilin and INC Exploit a Palo Alto Flaw to Bypass MFA](/field-notes/2026/10/21/field-note/)
- [ServiceNow and WordPress Exploited as an NGINX RCE Lands](/field-notes/2026/07/20/field-note/)
- [Chick-fil-A Accounts Drained as WordPress and SharePoint Stay Unpatched](/2026/07/26/issue-006/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*