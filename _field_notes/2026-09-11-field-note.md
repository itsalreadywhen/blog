---
layout: field_note
title: "Russian Actor Used AI Agents to Compromise 395 Organizations"
date: 2026-09-11
summary: "Cisco FMC CVE-2026-20079 (CVSS 10.0) and PaperCut NG/MF flaws are under active exploitation, with three threat clusters hitting FMC and a Russian actor using AI agents to compromise 395 organizations."
description: "Cisco FMC CVE-2026-20079 (CVSS 10.0) and PaperCut NG/MF flaws are under active exploitation, with three threat clusters hitting FMC and a Russian actor using AI agents to compromise 395 organizations."
---

## Today's Field Note
Two edge appliances are on fire today, and both were already patched, which means the only people getting hit are the ones who waited. Cisco confirmed three separate clusters (ransomware and state-sponsored) exploiting FMC bugs CVE-2026-20079, a CVSS 10.0 unauthenticated auth bypass in the web UI, to steal credentials and drop Qilin ransomware. Meanwhile a Russian-speaking actor pointed hundreds of AI agents at PaperCut NG/MF, building and testing exploits at machine speed and reaching 395 organizations; PaperCut just replaced its emergency patches with proper maintenance releases (26.0.5, 25.0.13, 24.1.10). The AI angle is not marketing this time, it is throughput. The takeaway is the boring one you already know: internet-facing management planes are the front door, and patch latency is the whole game.

## Today's Action
- Patch Cisco FMC now for CVE-2026-20079 and the paired flaw, then hunt for credential theft and Qilin indicators on any FMC exposed since disclosure.
- Update PaperCut NG/MF to 26.0.5, 25.0.13, or 24.1.10 (the emergency patches are superseded) and check server logs for unexpected admin activity.
- Pull FMC and PaperCut web interfaces off the public internet or put them behind VPN/allowlist. There is no reason these should be reachable.
- Assume compromise on any of these that sat unpatched: rotate device and service credentials, review admin accounts for additions.
- Cross-check your exposure against Wiz's JFrog Artifactory chain and the Cisco/PaperCut IOCs while you are in there.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-20079**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-20079) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-20079)

## Sources

The reporting this post draws on:

- [Cisco FMC Flaws Exploited to Steal Credentials and Deploy Qilin Ransomware](https://thehackernews.com/2026/09/cisco-fmc-flaws-exploited-to-steal.html) (The Hacker News)
- [Organizations Warned of Cisco Secure FMC Exploitation](https://www.securityweek.com/organizations-warned-of-cisco-secure-fmc-exploitation/) (SecurityWeek)
- [CISA Flags Exploited Cisco, Citrix, Fortinet Flaws, Sets Sept. 12 Federal Patch Deadline](https://thehackernews.com/2026/09/cisa-flags-exploited-cisco-citrix.html) (The Hacker News)
- [Attackers Chain JFrog Artifactory Flaws to Gain Admin Control and Plant Backdoors](https://thehackernews.com/2026/09/attackers-chain-jfrog-artifactory-flaws.html) (The Hacker News)

*Patched last week is not patched today if you never installed it.*

## Related

- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [PaperCut Zero-Days Hit KEV as Artifactory Bypass Is Exploited](/field-notes/2026/09/01/field-note/)
- [ScreenConnect Flaw Spreads Worm-Like Under Active Exploitation](/field-notes/2026/09/14/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*