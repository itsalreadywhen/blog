---
layout: field_note
title: "SharePoint RCE CVE-2026-58644 Under Attack With a July 19 Deadline"
date: 2026-07-17
summary: "A critical SharePoint RCE (CVE-2026-58644) is under active exploitation with a CISA July 19 deadline, while CISA also flags two exploited Fortinet FortiSandbox flaws."
description: "A critical SharePoint RCE (CVE-2026-58644) is under active exploitation with a CISA July 19 deadline, while CISA also flags two exploited Fortinet FortiSandbox flaws."
---

## Today's Field Note
Two edge-facing platforms are burning at once. Microsoft SharePoint Server has CVE-2026-58644, a critical deserialization RCE (CVSS 9.8) that CISA added to the KEV catalog with an FCEB patch deadline of July 19, and it was exploited soon after disclosure. On the network side, CISA ordered agencies to patch two actively exploited Fortinet FortiSandbox flaws by Sunday. SharePoint remains a favorite because it sits internet-facing, holds sensitive documents, and organizations are chronically slow to patch it (see the ToolShell mess). The clock CISA set for federal agencies is the clock you should be running against too, deadlines are not a suggestion when a public exploit is already in play.

## Today's Action
- Patch SharePoint Server for CVE-2026-58644 now. If you cannot patch today, restrict external access and rotate machine keys.
- Hunt SharePoint for post-exploitation: unexpected w3wp.exe child processes, new .aspx files in LAYOUTS, and outbound connections from the SharePoint host.
- Apply Fortinet FortiSandbox updates for the two KEV-listed flaws before Sunday, then audit management interface exposure.
- Pull FortiSandbox and SharePoint logs for signs of authenticated access from unfamiliar accounts or IPs predating the patch.
- Confirm your SharePoint instances are actually in your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/). The one you forgot about is the one that gets hit.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-58644**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-58644) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-58644)

## Sources

The reporting this post draws on:

- [CISA Adds Exploited SharePoint RCE Zero-Day CVE-2026-58644 to KEV](https://thehackernews.com/2026/07/cisa-adds-exploited-sharepoint-rce-zero.html) (The Hacker News)

*Patch by Sunday, or explain by Monday.*

## Related

- [FortiMail Zero-Day CVE-2026-104286 Exploited and Added to KEV](/field-notes/2026/10/02/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)
- [Warlock Ransomware Hits Critical Infrastructure via SharePoint](/field-notes/2026/10/03/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*