---
layout: field_note
title: "N-central and F5 BIG-IP APM Exploited as Chrome Patches a Zero-Day"
date: 2026-09-09
summary: "N-able N-central (CVE-2026-86218) and F5 BIG-IP APM are under active exploitation, while a Chrome V8 zero-day (CVE-2026-87491) rounds out today's high-signal patch-now list."
description: "N-able N-central (CVE-2026-86218) and F5 BIG-IP APM are under active exploitation, while a Chrome V8 zero-day (CVE-2026-87491) rounds out today's high-signal patch-now list."
---

## Today's Field Note
CISA added N-able N-central CVE-2026-86218 (CVSS 10.0, pre-auth RCE) to the KEV catalog with an FCEB deadline of September 11, which means it is already being used against RMM tooling that sits above your entire estate. Separately, Sophos confirmed active break-ins at F5 BIG-IP APM appliances where attackers inject a fileless PHP web shell straight into Apache's in-memory copy of the appliance's own scripts, so disk scans come back clean and a Linux rootkit hides the rest. And Google shipped Chrome 153 to fix CVE-2026-87491, an exploited out-of-bounds write in V8, the seventh Chrome zero-day this year. Microsoft's record 974-CVE Patch Tuesday and SAP's CVSS 10.0 OVERPASS kernel flaw (CVE-2026-44756) matter, but the three above are where attackers already are today.

## Today's Action
- Patch N-able N-central to the fixed build now; if you run it as an MSP or internally, treat any delay past the September 11 KEV deadline as an active incident, not a maintenance window.
- On F5 BIG-IP APM, assume disk scans lie: hunt in memory and process space for injected PHP and the Linux rootkit per Sophos's indicators, and rotate any credentials or sessions those appliances brokered.
- Push Chrome 153 (and Chromium-based browsers) across the fleet to close CVE-2026-87491, then force a restart so the update actually lands.
- Prioritize Microsoft's two exploited privilege-escalation zero-days and the ~20 wormable CVEs out of the 974 first; do not try to eat the whole batch at once.
- Schedule SAP CVE-2026-44756 (OVERPASS, CVSS 10.0) for your next controlled window since it is unauthenticated RCE, even without confirmed exploitation yet.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-44756**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-44756) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-44756)
- **CVE-2026-86218**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-86218) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-86218)
- **CVE-2026-87491**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-87491) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-87491)

## Sources

The reporting this post draws on:

- [Chrome V8 Zero-Day Exploited in the Wild Enables Code Execution Inside Sandbox](https://thehackernews.com/2026/09/chrome-v8-zero-day-exploited-in-wild.html) (The Hacker News)
- [F5 BIG-IP APM Malware Injects a PHP Web Shell Into Memory, Evading Disk Scans](https://thehackernews.com/2026/09/f5-big-ip-apm-malware-injects-php-web.html) (The Hacker News)
- [SAP Patches CVSS 10.0 Kernel Flaw Enabling Unauthenticated Remote Code Execution](https://thehackernews.com/2026/09/sap-patches-cvss-100-kernel-flaw.html) (The Hacker News)
- [N-able N-central Pre-Auth RCE Flaw Exploited in the Wild](https://thehackernews.com/2026/09/n-able-n-central-pre-auth-rce-flaw.html) (The Hacker News)

*You didn't get to pick which fire started first. Move.*

## Related

- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [N-central Zero-Days and an Apache HTTP/2 RCE Demand Action Today](/field-notes/2026/11/12/field-note/)
- [ConnectWise Cloud Backup Credential Abuse Hits 173 M365 Tenants](/field-notes/2026/10/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*