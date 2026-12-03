---
layout: field_note
title: "F5, Check Point and Arista All Patch Exploited Zero-Days"
date: 2026-09-23
summary: "F5, Check Point, and Arista are all patching zero-days under active exploitation, and your perimeter security appliances are the target."
description: "F5, Check Point, and Arista are all patching zero-days under active exploitation, and your perimeter security appliances are the target."
---

## Today's Field Note
Three network edge vendors dropped zero-day fixes on the same day, and all three are being exploited right now. F5's CVE-2026-94127 gives unauthenticated RCE on BIG-IP APM boxes configured as OAuth authorization servers, which means the thing issuing your access tokens is the thing getting owned. Check Point's CVE-2026-93616 lets an attacker run scripts on the Security Management Server (the box that controls your firewall policies) without logging in, exploited in targeted attacks since July 23. Arista is separately urging immediate patching of an exploited VCO zero-day for privileged internal access. The pattern is old and tired: the appliances you bought to defend the perimeter are the perimeter's softest entry point, and attackers know your patch cycle for them is slow.

## Today's Action
- Patch F5 BIG-IP for CVE-2026-94127 now if APM runs as an OAuth authorization server; F5 shipped engineering hotfixes. Rotate any tokens that box issued.
- Apply Check Point's emergency hotfix for CVE-2026-93616 on Security Management Servers, then audit for unauthorized script execution since July 23.
- Patch Arista VCO against the exploited zero-day and restrict management-plane access to known admin sources.
- Pull management interfaces of all three off any internet-facing or broadly reachable network segment.
- Hunt logs on these appliances for anomalous auth events and outbound connections as well as confirming the patch landed.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-93616**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-93616) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-93616)
- **CVE-2026-94127**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-94127) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-94127)

## Sources

The reporting this post draws on:

- [F5 Patches Critical BIG-IP APM Zero-Day Exploited for Unauthenticated RCE on OAuth Servers](https://thehackernews.com/2026/09/f5-patches-critical-big-ip-apm-zero-day.html) (The Hacker News)
- [Check Point Warns of Management Server Zero-Day Exploited in Targeted Attacks](https://thehackernews.com/2026/09/check-point-warns-of-management-server.html) (The Hacker News)
- [Check Point Patches Exploited Management Server Zero-Day](https://www.securityweek.com/check-point-patches-exploited-management-server-zero-day/) (SecurityWeek)
- [F5 patches BIG-IP APM zero-day flaw exploited in RCE attacks](https://www.bleepingcomputer.com/news/security/f5-warns-of-big-ip-apm-remote-code-execution-zero-day-exploited-in-attacks/) (Bleeping Computer)

*The castle wall was always the door.*

## Related

- [ShinyHunters Hacked Clop, Then Robbed the Ransoms Twice](/2026/09/27/issue-015/)
- [N-central and F5 BIG-IP APM Exploited as Chrome Patches a Zero-Day](/field-notes/2026/09/09/field-note/)
- [Arista VeloCloud Hit by Its Third SQLi Zero-Day in Four Months](/field-notes/2026/10/23/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*