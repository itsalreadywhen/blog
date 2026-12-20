---
layout: field_note
title: "Mitel Confirms Eight MiCollab and MiVoice Flaws Exploited in Attacks"
date: 2026-12-19
summary: "Mitel confirms exploitation of eight MiCollab and MiVoice flaws, CISA adds two exploited Acronis cPanel/WHM plugin bugs to KEV, and an unhardened PingAM flaw is under attack."
description: "Mitel confirms exploitation of eight MiCollab and MiVoice flaws, CISA adds two exploited Acronis cPanel/WHM plugin bugs to KEV, and an unhardened PingAM flaw is under attack."
last_modified_at: 2026-12-20 18:30:18 +00:00
---

*Correction, December 20: This note first said no fix was publicly confirmed for the exploited PingAM flaw and gave no patch step. Ping's advisory SECADV202609 (login required) lists fixed versions for PingAM 8.1.1 and earlier: apply them, and review accounts whose usernames match or imitate reserved identities. The note also said Mitel's CVE-2026-146888 needs no login without saying an attacker must know an active conference call identifier.*

*Updated December 19: added Mitel's warning that its hardening script affects service, which product each Mitel flaw affects, and the Acronis update needed before either fix.*

## Today's Field Note
Mitel has confirmed that attackers are exploiting eight vulnerabilities in MiCollab and MiVoice Business Solution Virtual Instance (MiVB SVI). The list includes command injection, SQL injection, hard-coded credentials and a privilege escalation, with CVE-2026-146868 at CVSS 9.9 and CVE-2026-146888, which needs no login but requires knowing an active conference call identifier, at 9.0. All eight affect MiCollab; only CVE-2026-146868 also affects MiVB SVI. CISA added all eight to [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) alongside two Acronis Backup plugin flaws for cPanel and WHM on Linux, CVE-2026-152070 (improper authorization) and CVE-2026-152079 (OS command injection), also under active exploitation. Both allow local privilege escalation on shared hosting servers, where one box serves many customers. Meanwhile, a critical improper validation flaw in self-hosted PingAM, CVE-2026-133146, is being exploited against default, unhardened installs to gain elevated access. Unified communications, backup tooling and identity providers rarely get patched quickly, which is presumably why all three are being exploited.

## Today's Action
- **Mitel MiCollab and MiVB SVI:** Update MiCollab to 10.3 HF1 (10.3.0.105) and MiVB SVI to R2.1.0.9-6 or later (CVE-2026-146857, -146859, -146868, -146879, -146888, -155111, -155112, -155117). Then weigh Mitel's hardening script, which closes off exposed interfaces but, Mitel warns, affects service: plan for that before you run it. Close AWV on ports 80 and 443. The federal deadline is December 21.
- **Acronis Backup plugin for cPanel/WHM:** Install 1.9.3 HF5 or later on every Linux server running it, downgrading from 1.9.4 first. HF5 and HF6 both need Cyber Cloud and the agent updated to C26.11 beforehand.
- **Self-hosted PingAM:** Apply the fixes in Ping's advisory SECADV202609 (login required); 8.1.1 and earlier are affected. Until then, stop exposing self-service registration in the top-level realm, review accounts whose usernames match or imitate reserved identities, and review admin and token activity for unexplained privilege changes.
- **Hunt:** On Mitel and cPanel hosts, look for unexpected child processes from web services, new files in web paths such as /home/e-smith/awc/slides/, and new local accounts.
- **Exposure:** Confirm none of these interfaces face the internet. If they do, assume they've been probed and check the logs.

## Resources

Official NVD records for the main CVEs above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-146857**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-146857) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-146857)
- **CVE-2026-146868**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-146868) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-146868)
- **CVE-2026-146888**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-146888) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-146888)
- **CVE-2026-152070**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-152070) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-152070)
- **CVE-2026-152079**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-152079) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-152079)

## Sources

The reporting this post draws on:

- [Hackers Exploit Two Acronis Backup Plugin Flaws Threatening Linux Hosting Servers](https://thehackernews.com/2026/12/hackers-exploit-two-acronis-backup.html) (The Hacker News)
- [Hackers Exploit Eight Mitel MiCollab and MiVoice Flaws, Including Critical RCE Bugs](https://thehackernews.com/2026/12/hackers-exploit-eight-mitel-micollab.html) (The Hacker News)
- [Mitel Product Security Advisory MISA-2026-0015](https://www.mitel.com/support/security-advisories/mitel-product-security-advisory-misa-2026-0015) (Mitel)
- [CISA Adds 10 Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog) (CISA Advisories)
- [Critical Ping Identity Vulnerability Exploited in Attacks](https://www.securityweek.com/critical-ping-identity-vulnerability-exploited-in-attacks/) (SecurityWeek)

*Your phone system and your backup plugin both run commands now. Make sure neither takes them from strangers.*

## Related

- [TeamCity, Acronis and Veeam Flaws All Under Active Exploitation](/field-notes/2026/12/04/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [SAP NetWeaver CVSS 10 Flaw Exploited as vCenter Bug Hits CISA KEV](/field-notes/2026/12/16/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*