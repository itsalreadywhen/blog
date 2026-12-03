---
layout: field_note
title: "Critical Windows IKE RCE Under Active Exploitation"
date: 2026-08-19
summary: "CISA flags active exploitation of a critical Windows IKE RCE while Clop's Windchill web shell and MLflow SSRF attacks show the mass-exploitation crews are already inside."
description: "CISA flags active exploitation of a critical Windows IKE RCE while Clop's Windchill web shell and MLflow SSRF attacks show the mass-exploitation crews are already inside."
---

## Today's Field Note
CISA added a critical Windows IKE Service Extensions RCE to the KEV list, and it is being exploited now, which means the IPsec stack you assumed was boring is a live entry point. Meanwhile Clop is running true to form: ReliaQuest and BleepingComputer both confirm a purpose-built JSP web shell for PTC Windchill and FlexPLM that decrypts stored credentials, maps vaults, and stages files for extortion. On the AI/ML side, watchTowr and VulnCheck report active scanning and exploitation of an MLflow SSRF flaw being used to lift cloud credentials, so your data-science sandbox is now a cloud-takeover vector. None of these are theoretical. All three have attackers on the keyboard today.

## Today's Action
- Patch the Windows IKE Extensions RCE across all IPsec/VPN endpoints per CISA KEV timelines; if you cannot patch immediately, restrict IKE (UDP 500/4500) exposure at the edge.
- Hunt PTC Windchill and FlexPLM servers for unexpected JSP files, then rotate every credential those systems could decrypt or reach.
- Update MLflow and place it behind authentication; audit outbound requests from MLflow hosts and rotate any cloud keys or instance-metadata-derived credentials it could touch.
- Push Chrome (two critical buffer overflows) and Apple iOS/iPadOS/macOS Tahoe (image-processing RCE) updates to managed fleets now, not next cycle.
- If you run self-managed GitLab, track CVE-2026-19478; detection is hard, so prioritize upgrading over hoping to spot the zero-click.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-19478**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19478) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19478)

## Sources

The reporting this post draws on:

- [Critical GitLab Flaw Exploited Shortly After Disclosure](https://www.securityweek.com/critical-gitlab-flaw-exploited-shortly-after-disclosure/) (SecurityWeek)
- [Critical GitLab Zero-Click Flaw Poses Mitigation Challenges](https://www.darkreading.com/application-security/critical-gitlab-zero-click-flaw-mitigation-challenges) (Dark Reading)
- [Critical macOS, SharePoint, vCenter, and Microsoft IKE Flaws Under Active Exploitation](https://thehackernews.com/2026/08/critical-macos-sharepoint-vcenter-and.html) (The Hacker News)
- [Cl0p Ransomware Group Names Over 40 Victims of PTC Windchill Campaign](https://www.securityweek.com/cl0p-ransomware-group-names-over-40-victims-of-ptc-windchill-campaign/) (SecurityWeek)

*The stack you called boring is the one they logged into first.*

## Related

- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)
- [Max-Severity Entra ID RCE Is Under Active Exploitation](/field-notes/2026/08/21/field-note/)
- [Zimbra and GitLab Exploited While NetScaler's Bypass Waits Its Turn](/field-notes/2026/08/20/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*