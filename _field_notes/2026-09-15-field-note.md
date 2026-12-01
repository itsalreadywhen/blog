---
layout: field_note
title: "Cisco Email Gateway Zero-Day Gives Unauthenticated Root RCE"
date: 2026-09-15
summary: "Cisco's Secure Email Gateway zero-day (CVE-2026-76461) is under active exploitation for unauthenticated root RCE, while a maximum-severity GitLab path traversal (CVE-2026-85706) and China-linked exploitation of Gitea and a Chrome/Windows chain round out today's must-patch list."
description: "Cisco's Secure Email Gateway zero-day (CVE-2026-76461) is under active exploitation for unauthenticated root RCE, while a maximum-severity GitLab path traversal (CVE-2026-85706) and China-linked exploitation of Gitea and a Chrome/Windows chain round out today's must-patch list."
---

## Today's Field Note
Cisco is the fire today. CVE-2026-76461, a 9.8 in Secure Email Gateway's AsyncOS email parsing logic, is being exploited in the wild by unauthenticated attackers for arbitrary command execution as root. Email gateways sit at the perimeter, process untrusted input by design, and give an attacker root on a box that sees every inbound message. Alongside it, GitLab shipped a fix for CVE-2026-85706, a 10.0 path traversal hitting both CE and EE, and China-linked crews are already busy: UTA0560 chaining Chrome and Windows zero-days to drop GRIMWEDGE against NGOs, and Red Heron scanning nearly 1,400 Gitea instances to pop 13 orgs across six countries. The pattern is familiar. Internet-facing infrastructure that parses attacker-controlled input, patched late.

## Today's Action
- Patch Cisco Secure Email Gateway to the fixed AsyncOS build now; treat any unpatched, internet-facing appliance as already compromised and hunt for root-level anomalies.
- Update GitLab CE/EE immediately for CVE-2026-85706 and audit for unexpected file reads or writes outside expected paths.
- Confirm Chrome is on the latest build and September Windows patches are applied to blunt the UTA0560 GRIMWEDGE chain; brief NGO-adjacent users on spear-phishing.
- Inventory internet-facing Gitea instances, patch the known RCE, and check for Red Heron scanning artifacts and unauthorized repo access.
- Pull logs from all four assets going back at least two weeks; the exploitation predates the advisories.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-76461**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-76461) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-76461)
- **CVE-2026-85706**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85706) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85706)

## Sources

The reporting this post draws on:

- [Cisco Secure Email Gateway Flaw Exploited in the Wild, Enables Root Command Execution](https://thehackernews.com/2026/09/cisco-secure-email-gateway-flaw.html) (The Hacker News)
- [Root RCE Zero-Day in Cisco Secure Email Gateway Under Active Exploitation](https://www.securityweek.com/root-rce-zero-day-in-cisco-secure-email-gateway-under-active-exploitation/) (SecurityWeek)
- [Cisco patches Secure Email Gateway zero-day exploited in attacks](https://www.bleepingcomputer.com/news/security/new-cisco-secure-email-zero-day-exploited-to-execute-commands-as-root/) (Bleeping Computer)
- [Red Heron Exploits Gitea RCE to Compromise 13 Organizations Across Six Countries](https://thehackernews.com/2026/09/red-heron-exploits-gitea-rce-to.html) (The Hacker News)

*Perimeter boxes read your mail before you do. So do they.*

## Related

- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)
- [PAN-OS and Cisco Email Gateway Zero-Days Exploited the Same Day](/field-notes/2026/10/15/field-note/)
- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*