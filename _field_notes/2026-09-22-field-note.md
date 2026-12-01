---
layout: field_note
title: "Microsoft-Signed Driver Weaponized to Kill EDR Before Rapuncel Stealer"
date: 2026-09-22
summary: "Zyxel and Veeam flaws are under active exploitation, and a Microsoft-signed driver is being weaponized to disable EDR before deploying the Rapuncel stealer."
description: "Zyxel and Veeam flaws are under active exploitation, and a Microsoft-signed driver is being weaponized to disable EDR before deploying the Rapuncel stealer."
---

## Today's Field Note
CISA added Zyxel GS1900 switch flaw CVE-2026-7273 (stack overflow, arbitrary OS command execution) to the KEV catalog alongside an actively exploited Veeam bug, with a Thursday deadline for federal agencies. Meanwhile a fake LastPass Authenticator installer on GitHub drops a kernel driver signed through Microsoft's own hardware-compatibility program, disables 145 security products, and runs the Rapuncel infostealer. The signed-driver angle is the part worth losing sleep over: it sailed past VirusTotal with zero detections and impersonates at least 40 brands, so your EDR being on is not the same as your EDR being alive. Separately, WordPress patched Click2Shell (CSRF to RCE) and Comment2Shell (CVE-2026-93485), both with public PoCs, in versions 7.1.x. None of this is exotic. All of it is being used now.

## Today's Action
- Patch Zyxel GS1900 switches for CVE-2026-7273 and the exploited Veeam flaw immediately, not by Thursday.
- Update WordPress Core to 7.1.1 or later to close Click2Shell and Comment2Shell (CVE-2026-93485); assume the PoCs are already in scanners.
- Hunt for the malicious signed driver used by the Rapuncel campaign, and add its hash and the impersonated LastPass installer to blocklists.
- Verify EDR agents are actually reporting and heartbeating (installed is not the same as working), and alert on driver-load and service-stop events on endpoints.
- Block cross-org sideloading of "authenticator" and "installer" binaries from GitHub via app allowlisting.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-7273**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-7273) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-7273)
- **CVE-2026-93485**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-93485) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-93485)

## Sources

The reporting this post draws on:

- [WordPress Comment2Shell Flaw Can Turn Anonymous Comment XSS Into RCE via Admin Session](https://thehackernews.com/2026/09/wordpress-comment2shell-flaw-can-turn.html) (The Hacker News)
- [Zyxel and Veeam Flaws Under Active Exploitation With Command and SYSTEM Access](https://thehackernews.com/2026/09/zyxel-and-veeam-flaws-under-active.html) (The Hacker News)
- [Fake LastPass Authenticator Installer Abuses Microsoft-Signed Driver to Kill Antivirus and EDR](https://thehackernews.com/2026/09/fake-lastpass-authenticator-installer.html) (The Hacker News)
- [Fake LastPass Installers Push Kernel-Level EDR Killer, ‘Rapuncel’ Stealer](https://www.securityweek.com/fake-lastpass-installers-push-kernel-level-edr-killer-rapuncel-stealer/) (SecurityWeek)

*Signed drivers do not mean signed off. Check the pulse, not the icon.*

## Related

- [The 11-byte packet that freezes an OpenSSL server for good](/2026/07/19/issue-005/)
- [Zyxel's GS1900 Patch Didn't Close the Exploited Zero-Day](/field-notes/2026/11/05/field-note/)
- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*