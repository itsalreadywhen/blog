---
layout: field_note
title: "Lazarus Burns a Windows Zero-Day Against Defense Firms"
date: 2026-08-13
summary: "Lazarus is burning a Windows zero-day (CVE-2026-68820) against defense firms while SharePoint (CVE-2026-55040) falls to public PoC exploitation."
description: "Lazarus is burning a Windows zero-day (CVE-2026-68820) against defense firms while SharePoint (CVE-2026-55040) falls to public PoC exploitation."
---

## Today's Field Note
Two active-exploitation stories worth your morning. Lazarus Group is using a Windows privilege-escalation zero-day (CVE-2026-68820) in fresh Operation Dream Job activity, per Check Point, dropping a new backdoor on defense and aerospace targets across France, Germany, Brazil, and India. It was patched this Patch Tuesday, so the window to close it is now. Separately, CVE-2026-55040 (CVSS 9.1), the SharePoint auth-bypass Microsoft fixed back in July, is now being exploited in the wild after a public PoC dropped, exactly the outcome CISA warned about. If you deferred either patch, that decision has expired. Also keep an eye on CVE-2026-59310, the critical vCenter directory-traversal RCE now drawing attacker interest.

## Today's Action
- Deploy this month's Windows cumulative update to patch CVE-2026-68820; prioritize defense, aerospace, and any internet-adjacent workstations.
- Apply the July SharePoint update for CVE-2026-55040 to all on-prem Server and Subscription Edition instances; audit auth logs for anomalous access since the PoC dropped.
- Hunt for Operation Dream Job indicators (spearphish-to-job-lure delivery, unexpected SYSTEM shells, new backdoor persistence) using Check Point's published IOCs.
- Patch vCenter for CVE-2026-59310 and confirm management interfaces are off the public internet.
- For SharePoint, if patching lags, restrict external access and rotate machine keys after remediation.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-55040**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-55040) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-55040)
- **CVE-2026-59310**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-59310) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-59310)
- **CVE-2026-68820**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-68820) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-68820)

## Sources

The reporting this post draws on:

- [Attackers Exploit SharePoint Authentication Bypass After Public PoC Release](https://thehackernews.com/2026/08/attackers-exploit-sharepoint.html) (The Hacker News)
- [Critical VMware vCenter RCE flaw exploited for reverse SSH access](https://www.bleepingcomputer.com/news/security/critical-vmware-vcenter-rce-flaw-exploited-for-reverse-ssh-access/) (Bleeping Computer)
- [Attackers Exploit VMware vCenter Vulnerability to Gain Persistent Remote Access](https://thehackernews.com/2026/08/attackers-exploit-vmware-vcenter.html) (The Hacker News)
- [Lazarus Exploits Windows Zero-Day to Gain SYSTEM Access and Deploy Backdoor](https://thehackernews.com/2026/08/lazarus-exploits-windows-zero-day-to.html) (The Hacker News)

*Nobody defers a patch on purpose. They just run out of tomorrows.*

## Related

- [SIM Cards, Gym Bots, and a Polish Turbine That Stopped Turning](/2026/08/16/issue-009/)
- [vCenter and Cisco ASA Exploited as Patch Tuesday Fixes a Windows Zero-Day](/field-notes/2026/08/12/field-note/)
- [China-Nexus APT Drops Babuk-Derived Ransomware via vCenter](/field-notes/2026/08/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*