---
layout: field_note
title: "Fire Ant Is Inside Cisco IOS XR Routers and TACACS Servers"
date: 2026-08-31
summary: "Fire Ant is inside Cisco IOS XR routers and TACACS servers, and PaperCut shipped a second emergency patch for two actively exploited CVEs."
description: "Fire Ant is inside Cisco IOS XR routers and TACACS servers, and PaperCut shipped a second emergency patch for two actively exploited CVEs."
---

## Today's Field Note
Two items worth your attention while everyone else argues about the DoJ's "targeted vs victim" wording. First, Sygnia says China-nexus Fire Ant has moved off VMware hypervisors and into Cisco IOS XR routers, TACACS servers, and Linux management hosts, the exact layer that authenticates and logs everything else, and they are blinding those logs on the way through. If they own your TACACS and your routers, your detection stack is reporting what they want it to report. Second, PaperCut's actively exploited flaws now have IDs (CVE-2026-82078 and CVE-2026-81578) and a second emergency patch, which means the first one did not fully close it. Neither of these waits for your change window.

## Today's Action
- Patch PaperCut NG/MF now to the latest build covering CVE-2026-82078 and CVE-2026-81578, and treat any internet-facing instance as suspect pending review.
- Audit Cisco IOS XR devices and TACACS servers for unexpected config changes, new local accounts, and gaps in logging that suggest tampering.
- Pull router and TACACS logs off-box to a location the network gear cannot rewrite, then compare against on-device records for silence.
- Rotate TACACS shared secrets and device admin credentials, and restrict management-plane access to a hardened jump path.
- Hunt Linux management hosts for persistence and lateral movement rather than assuming the routers were the only foothold.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-81578**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-81578) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-81578)
- **CVE-2026-82078**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-82078) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-82078)

## Sources

The reporting this post draws on:

- [PaperCut Exploitation Escalates to Active Intrusions](https://www.securityweek.com/papercut-exploitation-escalates-to-active-intrusions/) (SecurityWeek)
- [China-Linked Fire Ant Hijacks Cisco Routers to Steal Credentials and Blind Security Logs](https://thehackernews.com/2026/08/china-linked-fire-ant-hijacks-cisco.html) (The Hacker News)
- [More Details Emerge on Exploited PaperCut Vulnerabilities](https://www.securityweek.com/more-details-emerge-on-exploited-papercut-vulnerabilities/) (SecurityWeek)

*Own the routers, own the truth. Verify from somewhere they can't reach.*

## Related

- [NetScaler Bypass and a PaperCut RCE Chain Are Hitting Schools](/field-notes/2026/09/05/field-note/)
- [PaperCut Zero-Days Hit KEV as Artifactory Bypass Is Exploited](/field-notes/2026/09/01/field-note/)
- [The 11-byte packet that freezes an OpenSSL server for good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*