---
layout: field_note
title: "FortiBleed Attackers Lock Admins Out of FortiGate VPNs"
date: 2026-10-08
summary: "FortiBleed attackers are actively locking admins out of FortiGate VPNs, SonicWall shipped a CVSS 10.0 pre-auth fix for SMA1000, and LMCache has an unpatched RCE with no fix available."
description: "FortiBleed attackers are actively locking admins out of FortiGate VPNs, SonicWall shipped a CVSS 10.0 pre-auth fix for SMA1000, and LMCache has an unpatched RCE with no fix available."
---

## Today's Field Note
The FBI is confirming what the telemetry already showed: FortiBleed operators are inside exposed FortiGate SSL VPNs, creating accounts and deleting legitimate ones to lock admins out of their own gear. If you run Fortinet edge and you are waiting for a maintenance window, you have already lost that argument. Meanwhile SonicWall patched a pre-auth SSRF in SMA1000 rated CVSS 10.0 (no confirmed exploitation yet, but that is a before, not a never), and LMCache (the cache layer in front of vLLM and friends) has an unauthenticated RCE over its ZeroMQ multiprocess mode with no fixed version shipped. The last one matters because nobody treats their LLM accelerator as attack surface, which is exactly why it is attack surface.

## Today's Action
- Audit FortiGate admin and local user accounts now for unknown additions or deletions, and pull SSL VPN auth logs for the last 30 days. Assume compromise on anything internet-facing and unpatched.
- Rotate FortiGate admin credentials and VPN secrets, enforce MFA on admin access, and restrict management interfaces to known IPs.
- Apply the SonicWall SMA1000 hotfixes covering the CVSS 10.0 SSRF and the three accompanying flaws before weekend drift sets in.
- For LMCache: pull multiprocess mode off any network-reachable interface, bind ZeroMQ to localhost only, and firewall the cache server until a fix lands.
- Confirm your edge devices actually log somewhere you can read them, off the box, where an attacker cannot wipe them.

## Sources

The reporting this post draws on:

- [FBI: Ongoing FortiBleed attacks lock out FortiGate VPN admins](https://www.bleepingcomputer.com/news/security/fbi-ongoing-fortibleed-attacks-lock-out-fortigate-vpn-admins/) (Bleeping Computer)
- [SonicWall Patches CVSS 10.0 Pre-Authentication SSRF Flaw in SMA1000 Appliances](https://thehackernews.com/2026/10/sonicwall-patches-cvss-100-pre.html) (The Hacker News)
- [FBI Warns FortiBleed Remains Active After Amassing 86,644 Fortinet Device Credentials](https://thehackernews.com/2026/10/fbi-warns-fortibleed-remains-active.html) (The Hacker News)
- [Max severity SonicWall SMA1000 flaw now exploited in attacks](https://www.bleepingcomputer.com/news/security/max-severity-sonicwall-sma1000-flaw-now-exploited-in-attacks/) (Bleeping Computer)

*Patch the box before someone else changes the locks.*

## Related

- [Anthropic Killed Claude's Internet After It Attacked Real Websites](/2026/10/11/issue-017/)
- [Gunra Ransomware Chains Fortinet and Schneider Bugs Against Infrastructure](/field-notes/2026/08/11/field-note/)
- [SonicWall SMA1000 Zero-Days Chained for Unauthenticated RCE](/field-notes/2026/09/02/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*