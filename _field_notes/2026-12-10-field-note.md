---
layout: field_note
title: "Microsoft NemesIIS, Cisco and F5 Flaws Exploited, Added to KEV"
date: 2026-12-10
summary: "Microsoft's NemesIIS flaw, a Cisco Secure Email Gateway root-level bug, and two F5 vulnerabilities are all under active exploitation and now sit in CISA's KEV catalog."
description: "Microsoft's NemesIIS flaw, a Cisco Secure Email Gateway root-level bug, and two F5 vulnerabilities are all under active exploitation and now sit in CISA's KEV catalog."
---

## Today's Field Note
CISA added six flaws to its [KEV](/rtfm/2026/12/09/vulnerability-prioritization-beyond-cvss/) catalog. Three of the entries share an unwelcome trait: they sit on internet-facing systems, and attackers reached them before most change windows did. NemesIIS (CVE-2026-142748) is a critical code execution flaw that touches Microsoft's IIS and ASP.NET stack, and it was under widespread exploitation within hours of Tuesday's patches. Cisco disclosed another exploited Secure Email Gateway bug, CVE-2026-131530, a code injection in the AsyncOS Anti-Spam engine that gives unauthenticated remote attackers root. F5 confirmed exploitation of two more the day it shipped the fixes: CVE-2026-145717, unauthenticated code execution in BIG-IP APM where a VDI profile is configured, and CVE-2026-144435, an SSRF in AI Guardrails and AI Red Team that needs admin access and a non-default setting.

## Today's Action
- Apply Microsoft's .NET Framework updates for CVE-2026-142748 to every IIS and ASP.NET host, internet-facing first, then restart. The advisory linked from the NVD record lists the fixed builds. Until patched, use WAF mitigations or restrict access to your organization's IP range.
- Update the Cisco Secure Email Gateway Anti-Spam engine to 3.13.3-118 or later for CVE-2026-131530. No restart is needed, and no workarounds exist. Restrict appliance access and review off-box logs for unexpected command execution. If Cisco contacted you, renew credentials and cryptographic materials.
- Patch F5 BIG-IP APM for CVE-2026-145717: Hotfix-BIGIP-21.1.0.4.0.48.3-ENG.iso (21.1.0), Hotfix-BIGIP-17.5.1.11.0.177.12-ENG.iso or Hotfix-BIGIP-17.5.1.10.0.104.35-ENG.iso (17.5.0 to 17.5.1), Hotfix-BIGIP-17.1.3.7.0.57.4-ENG.iso or Hotfix-BIGIP-17.1.3.6.0.17.20-ENG.iso (17.1.0 to 17.1.3). Restrict APM exposure until then.
- On F5 AI Guardrails and AI Red Team, disable `CAI_MODERATOR_ALLOW_WORKFLOW_PRIVATE_URL` if you don't need it, then update to 10.160.5.1 for CVE-2026-144435.
- Treat exposed, unpatched assets as possibly compromised. Hunt for web shells, new accounts and outbound connections before closing the ticket.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-131530**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-131530) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-131530)
- **CVE-2026-142748**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-142748) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-142748)
- **CVE-2026-144435**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-144435) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-144435)
- **CVE-2026-145717**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-145717) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-145717)

## Sources

The reporting this post draws on:

- [F5 Patches Exploited BIG-IP APM, AI Security Vulnerabilities](https://www.securityweek.com/f5-patches-exploited-big-ip-apm-ai-security-vulnerabilities/) (SecurityWeek)
- [Cisco warns of new Secure Email Gateway zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/cisco-warns-of-new-secure-email-gateway-zero-day-exploited-in-attacks/) (Bleeping Computer)
- [Cisco Warns of Another Exploited Secure Email Gateway Vulnerability](https://www.securityweek.com/cisco-warns-of-another-exploited-secure-email-gateway-vulnerability/) (SecurityWeek)
- [Critical NemesIIS Microsoft flaw now widely exploited in attacks](https://www.bleepingcomputer.com/news/security/critical-nemesiis-microsoft-flaw-now-widely-exploited-in-attacks/) (Bleeping Computer)
- [F5 Warns of Two Actively Exploited Flaws, Including Critical BIG-IP RCE Vulnerability](https://thehackernews.com/2026/12/f5-warns-of-two-actively-exploited.html) (The Hacker News)
- [Hackers Exploit Cisco Secure Email Gateway Flaw That Can Grant Full Root Access](https://thehackernews.com/2026/12/hackers-exploit-cisco-secure-email.html) (The Hacker News)
- [Critical Microsoft 'NemesIIS' Flaw Under Active Exploitation](https://www.darkreading.com/vulnerabilities-threats/critical-microsoft-nemesiis-flaw-active-exploitation) (Dark Reading)
- [CISA Adds Six Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/09/cisa-adds-six-known-exploited-vulnerabilities-catalog) (CISA Advisories)

*Patch Tuesday has become a race, and the attackers started at the same moment you did.*

## Related

- [Microsoft NemesIIS Flaw Draws Exploitation Attempts Within Hours](/field-notes/2026/12/09/field-note/)
- [Cisco Email Gateway Zero-Day Gives Unauthenticated Root RCE](/field-notes/2026/09/15/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*