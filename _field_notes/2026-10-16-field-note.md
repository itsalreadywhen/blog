---
layout: field_note
title: "Armory Castle Exploited a BeyondTrust Zero-Day Since August"
date: 2026-10-16
summary: "Armory Castle exploited BeyondTrust Remote Support zero-day CVE-2026-102764 since August, and attackers are actively backdooring Nextcloud servers via Collabora RCE CVE-2026-110447."
description: "Armory Castle exploited BeyondTrust Remote Support zero-day CVE-2026-102764 since August, and attackers are actively backdooring Nextcloud servers via Collabora RCE CVE-2026-110447."
---

## Today's Field Note
Two items demand your attention before the end of the day. BeyondTrust confirmed CVE-2026-102764 (CVSS 9.3), an improper origin validation flaw in Remote Support (the product formerly known as Bomgar), which the China-nexus group Armory Castle (UNC5221/Warp Panda) has been running as a zero-day since late August. They are not smashing and grabbing: custom tooling, log deletion, artifact cleanup. Assume your window of visibility was already small. Separately, attackers are actively exploiting CVE-2026-110447 in the Collabora Online CODE Server app for Nextcloud to drop backdoors, and privileged remote-support and file-sync boxes are exactly where adversaries like to live quietly.

## Today's Action
- Patch BeyondTrust Remote Support immediately per the vendor advisory for CVE-2026-102764. Prioritize internet-facing appliances.
- Hunt for Armory Castle activity on RS hosts: look for deleted or gapped logs, unexpected outbound connections, and unknown binaries. Assume patching does not equal eviction.
- Rotate credentials and secrets accessible to any BeyondTrust appliance you cannot prove was clean, vaulted ones included, and assume its session recordings were seen.
- Update the Collabora Online (richdocumentscode) app on all Nextcloud instances to the fixed release for CVE-2026-110447, then check for web shells and unexpected cron entries.
- Pull privileged remote-access and file-sync systems off direct internet exposure where possible, and tighten allowlists on the rest.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-102764**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-102764) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-102764)
- **CVE-2026-110447**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-110447) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-110447)

## Sources

The reporting this post draws on:

- [China-Linked Hackers Exploited BeyondTrust Zero-Day to Take Over Remote Support Servers](https://thehackernews.com/2026/10/china-linked-hackers-exploited.html) (The Hacker News)
- [CISA Urges Patching Critical Vulnerability in BeyondTrust Remote Support](https://www.cisa.gov/news-events/alerts/2026/10/16/cisa-urges-patching-critical-vulnerability-beyondtrust-remote-support) (CISA Advisories)
- [Hackers exploit Collabora RCE flaw to backdoor Nextcloud servers](https://www.bleepingcomputer.com/news/security/hackers-exploit-collabora-rce-flaw-to-backdoor-nextcloud-servers/) (Bleeping Computer)
- [Chinese APT Exploited BeyondTrust Vulnerability as Zero-Day](https://www.securityweek.com/chinese-apt-exploited-beyondtrust-vulnerability-as-zero-day/) (SecurityWeek)

*Patch the box, then assume someone already had the keys.*

## Related

- [Armory Castle Exploited a vCenter Zero-Day Since September](/field-notes/2026/11/20/field-note/)
- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)
- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*