---
layout: field_note
title: "Azure API Management Flaw Exposed Secrets, Norwegian Energy Firms Hit"
date: 2026-11-24
summary: "An Azure API Management Classic flaw exposed customer secrets, with Norwegian energy firms among the targets, while CISA flagged actively exploited N-able MailAssure and MONAI Label flaws."
description: "An Azure API Management Classic flaw exposed customer secrets, with Norwegian energy firms among the targets, while CISA flagged actively exploited N-able MailAssure and MONAI Label flaws."
---

## Today's Field Note
Two stories today, both already in the wild. Microsoft patched an Azure API Management Classic flaw after an unknown actor was observed hunting access tokens, secrets, and named values inside customer APIM instances. Norway's NSM tied the activity to attacks on Equinor and Skagerak Energi, so if you run APIM Classic, assume your stored secrets were readable. Separately, CISA added two actively exploited bugs to KEV: CVE-2026-134624, a 9.3 SSRF in N-able MailAssure, and the MONAI Label zero-day a China-nexus actor exploited with the Cairn AI tool in about eleven minutes. None of these are theoretical, and the clock on rotation started before you read this.

## Today's Action
- Rotate every secret, access token, and named value stored in Azure APIM Classic tiers, and audit APIM access logs for anomalous reads going back several weeks.
- Migrate off APIM Classic where possible, or restrict the management plane to known IPs.
- N-able has already patched hosted Mail Assure for CVE-2026-134624. If you run it yourself on Local Cloud, get to build 20261121.1943 and review outbound requests for SSRF-driven LDAP or internal callbacks.
- Patch or isolate any MONAI Label deployments; treat medical imaging hosts as exposed and hunt for Cairn-related activity.
- Cross-check KEV additions against your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/) and flag both CVEs for emergency remediation windows.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-134624**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-134624) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-134624)

## Sources

The reporting this post draws on:

- [Hackers Exploit N-able MailAssure Flaw While AI Agents Exploit MONAI Label Zero-Day](https://thehackernews.com/2026/11/hackers-exploit-n-able-mailassure-flaw.html) (The Hacker News)
- [Microsoft Fixes Azure API Management Classic Flaw as Actor Targets Customer Secrets](https://thehackernews.com/2026/11/microsoft-fixes-azure-api-management.html) (The Hacker News)
- [CISA Adds Two Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/23/cisa-adds-two-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [N-able Discloses Critical Mail Assure Vulnerability Found During Breach Investigation](https://thehackernews.com/2026/11/n-able-discloses-critical-mail-assure.html) (The Hacker News)

*You rotate now or you rotate after the disclosure. Same keys, worse week.*

## Related

- [CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day](/field-notes/2026/09/03/field-note/)
- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)
- [Edge Devices Are the New Front Door](/rtfm/2026/12/02/edge-devices-are-the-new-front-door/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*