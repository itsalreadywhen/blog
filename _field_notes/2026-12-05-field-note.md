---
layout: field_note
title: "Veeam Service Provider Console Flaws Exploited in the Wild"
date: 2026-12-05
summary: "Veeam Service Provider Console flaws, a JetBrains TeamCity bug and three PingIDM and Azure API Management flaws are all under active exploitation, putting backup, build and identity infrastructure in play at once."
description: "Veeam Service Provider Console flaws, a JetBrains TeamCity bug and three PingIDM and Azure API Management flaws are all under active exploitation, putting backup, build and identity infrastructure in play at once."
---

## Today's Field Note
Attackers are working through the infrastructure that holds everything else together. The Canadian Centre for Cyber Security reports active exploitation of two Veeam Service Provider Console flaws, including CVE-2026-58072 (CVSS 9.0, arbitrary file write on the management server), which Veeam patched in August. JetBrains TeamCity On-Premises is being hit through CVE-2026-136858 to hijack build agents, and an owned build agent can sign and ship whatever the attacker likes. CISA also added three flaws in Ping Identity PingIDM and Microsoft Azure API Management to KEV, including CVE-2026-80325 (CVSS 9.3), with a December 7 deadline for federal agencies. Backups, builds and identity are the three places you least want a stranger, and all three are under attack this week.

## Today's Action
- **Veeam SPC:** Upgrade to 9.3.0.35057 or later. The fix has been out since August, so treat unpatched consoles as possibly compromised and check for unexpected files and new accounts.
- **TeamCity On-Premises:** Update to 2026.1.7, 2026.2.3 or 2026.3. If you can't, install JetBrains' security patch plugin (2021.2 and later, no restart) and restrict /app/agents and its subpaths to legitimate agent IPs. Check teamcity-server.log for "different authorization token" and audit agent registrations and recent artifacts.
- **PingIDM:** For CVE-2026-80325, new installs of 8.1.2, 8.0.3 and 7.5.4 are unaffected by default, but upgrading to them requires a configuration update. No fixed version is given for the second PingIDM flaw; check Ping Identity's advisory.
- **Azure API Management:** Microsoft fixed the Classic tier flaw on its side on November 19, with nothing to install. Rotate APIM credentials and secrets plus the Key Vault secrets APIM references. Don't wait for December 7 if you're not federal.
- **Exposure check:** Keep SPC, TeamCity and PingIDM admin interfaces off the internet, restricted to admin networks or VPN.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-136858**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136858) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136858)
- **CVE-2026-58072**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-58072) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-58072)
- **CVE-2026-80325**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-80325) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-80325)

## Sources

The reporting this post draws on:

- [Hackers Exploit 10 Veeam and OpenEMR Vulnerabilities in Active Cyberattacks](https://thehackernews.com/2026/12/hackers-exploit-10-veeam-and-openemr.html) (The Hacker News)
- [CISA Warns of 3 Critical PingIDM and Azure API Management Flaws Under Active Exploitation](https://thehackernews.com/2026/12/cisa-warns-of-3-critical-pingidm-and.html) (The Hacker News)
- [Critical JetBrains TeamCity flaw exploited to hijack build agents](https://www.bleepingcomputer.com/news/security/critical-jetbrains-teamcity-flaw-exploited-to-hijack-build-agents/) (Bleeping Computer)

*The patch was ready in August. The attackers just got here first.*

## Related

- [TeamCity, Acronis and Veeam Flaws All Under Active Exploitation](/field-notes/2026/12/04/field-note/)
- [Azure API Management Classic Exploited at Norwegian Energy Firms](/field-notes/2026/11/24/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*