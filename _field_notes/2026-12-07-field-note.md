---
layout: field_note
title: "Exchange OWA Zero-Day CVE-2026-145693 Exploited With No Patch Yet"
date: 2026-12-07
summary: "Microsoft confirms an unpatched, actively exploited Exchange OWA zero-day, CISA adds an exploited Azure API Management flaw to KEV, and PingIDM flaws are under attack."
description: "Microsoft confirms an unpatched, actively exploited Exchange OWA zero-day, CISA adds an exploited Azure API Management flaw to KEV, and PingIDM flaws are under attack."
---

## Today's Field Note

On Sunday, Microsoft confirmed that attackers are exploiting CVE-2026-145693 (CVSS 9.3). The flaw is a cross-site scripting bug in Outlook Web Access on on-premises Exchange Server, and no patch exists yet. A crafted email runs JavaScript in the reader's webmail session once it is opened and certain interaction conditions are met. That lets an unauthenticated attacker read the victim's mail or send mail as them. Separately, CISA added Azure API Management flaw CVE-2026-139934 to KEV after attackers used it to steal API credentials, and Ping Identity's PingIDM has critical flaws under active exploitation that allow privilege escalation and arbitrary script execution on the IDM server. Mail, API gateway and identity platform all made the exploited list within days of each other, which counts as busy even now.

## Today's Action

- **Exchange (CVE-2026-145693):** No fixed build exists yet. Confirm the Exchange Emergency Mitigation Service applied the mitigation on SE servers with June 2026 or later patches. Elsewhere, run the latest Exchange on-premises Mitigation Tool from an elevated Exchange Management Shell. It does not cover IE or Edge IE mode, and Exchange 2016 and 2019 will never be patched.
- **Exchange follow-up:** Review mailbox audit logs for unexpected sent items, new inbox rules and unusual OWA sessions, starting with executives and finance.
- **Azure APIM (CVE-2026-139934):** Microsoft fixed the platform on November 19, so there is no version to install. Rotate secrets stored in APIM and Key Vault secrets it references, unless rotated after the Service Health notices. Set Enable Management REST API to No on every Classic instance.
- **PingIDM:** Upgrade to 8.1.2, 8.0.3 or 7.5.4 and apply the required configuration update. Restrict admin access to the IDM server and check for unexpected scripts or privilege changes.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-139934**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-139934) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-139934)
- **CVE-2026-145693**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-145693) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-145693)

## Sources

The reporting this post draws on:

- [CISA Adds Exploited Azure API Management Vulnerability to KEV](https://www.securityweek.com/cisa-adds-exploited-azure-api-management-vulnerability-to-kev/) (SecurityWeek)
- [Critical PingIDM Vulnerabilities Exploited in Attacks](https://www.securityweek.com/critical-pingidm-vulnerabilities-exploited-in-attacks/) (SecurityWeek)
- [CISA warns of actively exploited Microsoft Azure vulnerability](https://www.bleepingcomputer.com/news/security/cisa-warns-of-actively-exploited-microsoft-azure-vulnerability/) (Bleeping Computer)
- [Microsoft warns of Exchange Server zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/microsoft-warns-of-exchange-server-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [Microsoft Warns of Exploited Exchange Zero-Day](https://www.securityweek.com/microsoft-warns-of-exploited-exchange-zero-day/) (SecurityWeek)
- [New Microsoft Exchange Zero-Day CVE-2026-145693 Under Active Attack with No Patch Available](https://thehackernews.com/2026/12/new-microsoft-exchange-zero-day-cve.html) (The Hacker News)

*No patch, active exploitation, Sunday disclosure. The usual Exchange rate.*

## Related

- [Veeam Service Provider Console Flaws Exploited in the Wild](/field-notes/2026/12/05/field-note/)
- [Chrome Gives P-256 Certificate Authorities Until March 2027](/2026/12/06/issue-024/)
- [Azure API Management Flaw Exposed Secrets, Norwegian Energy Firms Hit](/field-notes/2026/11/24/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*