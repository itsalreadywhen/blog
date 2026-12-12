---
layout: field_note
title: "Microsoft Fixes an Exploited Outlook Zero-Day Among 1,000-Plus Patches"
date: 2026-11-11
summary: "CISA adds actively exploited Cisco BroadWorks and Openwave flaws to KEV, Xen Orchestra auth bypass is under attack, and Microsoft fixes an exploited Outlook zero-day in another 1,000-plus patch drop."
description: "CISA adds actively exploited Cisco BroadWorks and Openwave flaws to KEV, Xen Orchestra auth bypass is under attack, and Microsoft fixes an exploited Outlook zero-day in another 1,000-plus patch drop."
---

## Today's Field Note
Three things are already in motion. CISA added CVE-2026-20320 (Cisco BroadWorks, XXE, CVSS 7.5) and CVE-2026-111793 (Openwave Webtop Media Transcoder) to the KEV catalog with confirmed exploitation, both leaking config and sensitive data. Separately, Vates VMS confirmed active exploitation of a Xen Orchestra auth bypass (VSA-2026-062, no CVE yet) where REST cookie parsing turns `authenticationToken=j:%7B%7D` into an empty object and hands over admin, which means full takeover of XCP-ng virtualization hosts. Finally, Microsoft's November Patch Tuesday is the usual firehose (over 1,200 flaws) but the one that counts is the exploited Outlook zero-day CVE-2026-124194, which can expose NTLMv2 hashes. Prioritize the exploited handful and ignore the volume theater.

## Today's Action
- Patch Cisco BroadWorks for CVE-2026-20320 and Openwave Webtop for CVE-2026-111793 now; both are confirmed in-the-wild and KEV-listed. Treat exposed instances as suspect and hunt for config/data exfil.
- Update Xen Orchestra immediately per VSA-2026-062; if internet-facing, assume compromise, pull it behind VPN, rotate admin credentials, and review XCP-ng host access logs.
- Deploy the Outlook fix for CVE-2026-124194 first from this Patch Tuesday, then block outbound SMB/NTLM at the egress to blunt NTLMv2 hash leakage.
- Upgrade Git to 2.56.1 (or the backported 2.50.2 through 2.55.1) for CVE-2026-111760 on any build box or developer host that runs recursive clones.
- Rotate stored AI provider and cloud API keys if you use Railway or Fireworks AI; both confirmed secret theft, and Railway reported roughly $740K in fraudulent usage.

*The patch notes are a novel. The exploit list is a sticky note. Start there.*

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-111760**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111760) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111760)
- **CVE-2026-111793**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111793) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111793)
- **CVE-2026-124194**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-124194) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-124194)
- **CVE-2026-20320**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-20320) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-20320)

## Sources

The reporting this post draws on:

- [Cisco BroadWorks and Openwave Flaws Actively Exploited Despite Available Patches](https://thehackernews.com/2026/11/cisco-broadworks-and-openwave-flaws.html) (The Hacker News)
- [Threat Actors Exploit Openwave, Cisco BroadWorks Vulnerabilities](https://www.securityweek.com/threat-actors-exploit-openwave-cisco-broadworks-vulnerabilities/) (SecurityWeek)
- [Git Patches Flaw That Lets Malicious Repositories Execute Code During Recursive Clones](https://thehackernews.com/2026/11/git-patches-flaw-that-lets-malicious.html) (The Hacker News)
- [Exploited Outlook Zero-Day Among 1,094 Flaws Patched by Microsoft](https://www.securityweek.com/exploited-outlook-zero-day-among-1094-flaws-patched-by-microsoft/) (SecurityWeek)

## Related

- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)
- [Cisco ISE Zero-Day Scores a Perfect 10 as Orkes Conductor Is Exploited](/field-notes/2026/09/19/field-note/)
- [Tailscale Patches Wormable Root-Access SSH Flaws](/field-notes/2026/10/28/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*