---
layout: field_note
title: "NemesIIS Flaw Exploited Against US Government Servers and Etherscan"
date: 2026-12-14
summary: "NemesIIS is being exploited against US government servers and, with IIS2Bleed, Etherscan; a patched Vite bug is delivering an AI-coding-tool token stealer; and tampered Mailbird Next 4.38.2 installers shipped from official channels."
description: "NemesIIS is being exploited against US government servers and, with IIS2Bleed, Etherscan; a patched Vite bug is delivering an AI-coding-tool token stealer; and tampered Mailbird Next 4.38.2 installers shipped from official channels."
---

## Today's Field Note
NemesIIS (CVE-2026-142748, ASP.NET) has moved from disclosure to webshells. A Chinese-speaking actor likely used it to compromise US government servers, ransomware groups have started exploiting it too, and Etherscan says some of its servers were breached through NemesIIS and IIS2Bleed (CVE-2026-145705, IIS). Developers have their own problem: attackers are exploiting CVE-2026-140097, a recently patched critical Vite flaw (CVSS 9.1), to drop an implant that steals credentials and tokens for Claude Code, OpenAI Codex, Google Antigravity and Gemini CLI. Meanwhile, some official Mailbird Next installers and in-app updates for Windows were modified to carry malware. Genuine and tampered builds share version 4.38.2, so the version number alone proves nothing.

## Today's Action
- Apply Microsoft's fixes for CVE-2026-142748 and CVE-2026-145705 per its security advisories and restart. Then confirm they actually installed, since Microsoft is investigating December update failures on some PCs.
- Hunt IIS and ASP.NET hosts, internet-facing first, for webshells and unexpected files in web roots, then rotate machine keys. A patch does not evict anyone already inside.
- Upgrade Vite to the fixed release named in the Vite advisory for CVE-2026-140097 and keep dev servers off the network. If an exposed one was compromised, shut it down, purge the attacker's SSH key, replace yours, revoke AI tool sessions and rotate every secret it held.
- Update Mailbird Next on Windows to 4.39.1 or later, which detects and removes the malware; never reinstall 4.38.2. Block bleakmidnight[.]com for all apps. If the update alerts, treat the host as possibly accessed: change passwords from another device and reinstall Windows.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-140097**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-140097) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-140097)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)
- **CVE-2026-145705**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-145705) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-145705)

## Sources

The reporting this post draws on:

- [Microsoft says December security updates may fail on some PCs](https://www.bleepingcomputer.com/news/microsoft/microsoft-says-december-windows-updates-may-fail-on-some-pcs/) (Bleeping Computer)
- [US Government Servers Hacked via NemesIIS Flaw in AI-Driven Attacks](https://www.securityweek.com/us-government-servers-hacked-via-nemesiis-flaw-in-ai-driven-attacks/) (SecurityWeek)
- [Malware Found in Official Mailbird Email Client Installers and In-App Updates for Windows](https://thehackernews.com/2026/12/malware-found-in-official-mailbird.html) (The Hacker News)
- [Etherscan Says Attackers Exploited ASP.NET and IIS Flaws to Breach Some Servers](https://thehackernews.com/2026/12/etherscan-says-attackers-exploited.html) (The Hacker News)
- [Attackers Exploit Critical Vite Bug to Plant Backdoor Targeting Claude Code and Codex](https://thehackernews.com/2026/12/attackers-exploit-critical-vite-bug-to.html) (The Hacker News)

*Same version number, different software. Only the installer has a hash.*

## Related

- [NemesIIS Attacks Pass 3,200 Servers as Attackers Hunt ASP.NET Keys](/field-notes/2026/12/12/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)
- [NemesIIS ASP.NET Flaw Exploited on Over 2,200 Hosts](/field-notes/2026/12/11/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*