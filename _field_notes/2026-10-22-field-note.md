---
layout: field_note
title: "PHP2Shell Under Active Exploitation as LiteLLM's Pipeline Is Hijacked"
date: 2026-10-22
summary: "PHP2Shell (CVE-2026-109618/109619), in the PHP core that runs ~70% of websites, is drawing exploitation attempts at scale, GitLab ships a CVSS 10.0 unauthenticated RCE fix, and LiteLLM's pipeline was compromised to push a credential-stealing package."
description: "PHP2Shell (CVE-2026-109618/109619), in the PHP core that runs ~70% of websites, is drawing exploitation attempts at scale, GitLab ships a CVSS 10.0 unauthenticated RCE fix, and LiteLLM's pipeline was compromised to push a credential-stealing package."
---

## Today's Field Note
Three things are on fire today, and PHP2Shell is the biggest. CVE-2026-109618 and CVE-2026-109619 hit the PHP core that roughly 70% of the web runs, working exploits are public, and exploitation started October 17 (four days before disclosure), caught in Amazon's MadPot honeypot from a commercial anonymization network. Patches are out, mass scanning followed within hours, and expect a lot of 404s today as admins pull sites offline to patch. Separately, GitLab shipped a CVSS 10.0 unauthenticated RCE affecting every self-managed version back to 7.0 (2014), and the October 12 fix only covered 19.2+, so a second bump is required even if you patched nine days ago. And LiteLLM 1.107.0 was compromised on PyPI and Docker Hub with a credential stealer and backdoor, likely via a leaked GitHub token in AI gateway logs.

## Today's Action
- Patch PHP now to the fixed releases for CVE-2026-109618 and CVE-2026-109619; if you cannot patch immediately, take exposed apps offline rather than leave them reachable.
- Grep web and WAF logs back to October 17 for exploitation attempts; assume targeted probing, beyond background scanning, on anything internet-facing.
- Update self-managed GitLab to the new fixed versions one patch above the October 12 release; patching on the 12th is not sufficient.
- Pull LiteLLM 1.107.0 from your environments (PyPI and Docker), rotate any credentials that touched those hosts, and audit GitHub tokens exposed in AI gateway or LLM logs.
- Treat Plex (Plex2Shell, now on CISA's radar) as next in line and confirm Plex Media Server is patched.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-109618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109618)
- **CVE-2026-109619**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109619) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109619)

## Sources

The reporting this post draws on:

- [PHP2Shell: Mass Exploitation Looms for Leaked Critical PHP Flaws](https://www.securityweek.com/php2shell-mass-exploitation-looms-for-leaked-critical-php-flaws/) (SecurityWeek)
- [PHP ships emergency patches for critical PHP2Shell flaws](https://www.bleepingcomputer.com/news/security/php-ships-emergency-patches-for-critical-php2shell-flaws/) (Bleeping Computer)
- [PHP2Shell Patches Land as First Exploitation Attempts Hit Sensors](https://www.securityweek.com/php2shell-patches-land-as-first-exploitation-attempts-hit-sensors/) (SecurityWeek)
- [PHP2Shell Exploit Attempts Hit Millions as Attackers Try to Deploy Mirai Malware](https://thehackernews.com/2026/10/php2shell-exploit-attempts-hit-millions.html) (The Hacker News)

*Patch the thing everyone runs first. Then do the other two before lunch.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [Arista VeloCloud Hit by Its Third Zero-Day in Four Months](/field-notes/2026/10/23/field-note/)
- [Gheist Campaign Strip-Mines GitHub Secrets From Actions Logs](/field-notes/2026/10/26/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*