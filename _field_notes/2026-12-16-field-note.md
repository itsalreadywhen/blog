---
layout: field_note
title: "SAP NetWeaver CVSS 10 Flaw Exploited as vCenter Bug Hits CISA KEV"
date: 2026-12-16
summary: "Attackers are exploiting a CVSS 10.0 SAP NetWeaver flaw against privileged accounts, and CISA has added actively exploited VMware vCenter and ONLYOFFICE bugs to KEV."
description: "Attackers are exploiting a CVSS 10.0 SAP NetWeaver flaw against privileged accounts, and CISA has added actively exploited VMware vCenter and ONLYOFFICE bugs to KEV."
---

## Today's Field Note
Attackers are exploiting CVE-2026-120017, a CVSS 10.0 missing-authentication bug in SAP NetWeaver AS ABAP and ABAP Platform, and Onapsis reports they are going after privileged accounts. SAP shipped the fix last month, so every system still exposed has been sitting on an available patch since then. On Tuesday CISA added Broadcom VMware vCenter Server's CVE-2026-123903 (CVSS 9.8, improper authentication) and ONLYOFFICE Workspace's CVE-2026-142119 to its [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) catalog. For the vCenter bug, one actor cloned public PoC code and began exploiting it on November 29, five days after disclosure. The ONLYOFFICE flaw was exploited as a zero-day and lets remote, unauthenticated attackers execute arbitrary commands on Mono deployments.

## Today's Action
- Apply SAP's fix for CVE-2026-120017 to every NetWeaver AS ABAP and ABAP Platform system. Pull the specific security note from SAP's advisory for last month's patch release. Not using SAML 2.0 SSO? Keep SAML endpoints off the internet.
- Review SAP privileged accounts for new users, unexpected role or password changes, and logons from unfamiliar sources. Assume a compromise until you rule one out on any system that was unpatched.
- Patch vCenter Server to 9.1.2, 9.0.2.0300 or 8.0 U3m (other products: see Broadcom's advisory) and firewall the appliance. Patching won't remove a planted admin: hunt Administrators for strangers like svcmon; if found, reset all credentials and secrets and rotate the STS signing certificate.
- Upgrade ONLYOFFICE Workspace to 12.9.0. If you can't, take it off the internet or set enableViewStateMac="true" in WebStudio/Web.config with a unique machineKey, then restart. Hunt for webshells under /var/www/onlyoffice/.
- Treat both KEV CVEs and the unlisted SAP flaw as KEV-priority so they don't wait for the next scheduled cycle.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-120017**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-120017) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-120017)
- **CVE-2026-123903**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123903) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123903)
- **CVE-2026-142119**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142119) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142119)

## Sources

The reporting this post draws on:

- [Max-Severity SAP NetWeaver Vulnerability Exploited in Attacks](https://www.securityweek.com/max-severity-sap-netweaver-vulnerability-exploited-in-attacks/) (SecurityWeek)
- [Hackers Exploit CVSS 10.0 SAP NetWeaver Flaw to Target Privileged Accounts](https://thehackernews.com/2026/12/hackers-exploit-cvss-100-sap-netweaver.html) (The Hacker News)
- [CISA Urges Immediate Patching of OnlyOffice Flaw Exploited as Zero-Day](https://www.securityweek.com/cisa-urges-immediate-patching-of-onlyoffice-flaw-exploited-as-zero-day/) (SecurityWeek)
- [Critical VMware vCenter Flaw Exploited in AI-Assisted Attack](https://www.securityweek.com/critical-vmware-vcenter-flaw-exploited-in-ai-assisted-attack/) (SecurityWeek)
- [CISA Flags Critical VMware vCenter and ONLYOFFICE Flaws Exploited in Real-World Attacks](https://thehackernews.com/2026/12/cisa-flags-critical-vmware-vcenter-and.html) (The Hacker News)
- [CISA Adds Two Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/15/cisa-adds-two-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*The patch from last month still works this month.*

## Related

- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)
- [Max-Severity Oracle WebLogic Flaw Exploited in the Wild](/field-notes/2026/08/25/field-note/)
- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*