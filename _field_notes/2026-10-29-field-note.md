---
layout: field_note
title: "Second Cisco ASA/FTD VPN Zero-Day Under Active Exploitation"
date: 2026-10-29
summary: "Active exploitation of a second Cisco ASA/FTD VPN zero-day, Palo Alto PHP2Shell management-interface attacks, and Volt Typhoon's Silent Train network driving multiple zero-day campaigns dominate today."
description: "Active exploitation of a second Cisco ASA/FTD VPN zero-day, Palo Alto PHP2Shell management-interface attacks, and Volt Typhoon's Silent Train network driving multiple zero-day campaigns dominate today."
---

## Today's Field Note
Edge devices are the front line again, and today it is a pile-up. Attackers are hitting a second Cisco ASA/FTD Remote Access SSL VPN zero-day since August, this one letting unauthenticated attackers force a reload (read: denial of service, and likely a precursor to worse). Palo Alto confirmed active exploitation of the PHP2Shell flaws against internet-exposed management interfaces, with one chain rooting 25 servers and breaching a US government-affiliated network. Underneath it all, Lumen and Cisco Talos tied Volt Typhoon's "Silent Train" network to four zero-day campaigns, including KeyDrift malware stealing SD-WAN encryption keys via the February Catalyst flaw. The through-line is simple: your perimeter management planes are being treated as the actual target, not the moat.

## Today's Action
- Audit every Cisco ASA/FTD running Remote Access SSL VPN; apply Cisco's latest fixes immediately and disable the web VPN service where it is not required.
- Pull Palo Alto management interfaces off the public internet now, restrict to a jump host or management VLAN, and verify PHP2Shell patches are applied.
- Confirm Cisco Catalyst SD-WAN is patched against the February flaw; if it was exposed historically, assume KeyDrift may have touched it and rotate SD-WAN encryption keys.
- Hunt for Volt Typhoon living-off-the-land and Silent Train infrastructure: check SOHO/IoT egress patterns and anomalous management-plane logins against Lumen's IOCs.
- Treat any unexplained firewall reload as a signal, not a glitch, and preserve logs before they roll.

## Sources

The reporting this post draws on:

- [Cisco SD-WAN Zero-Day Exploitation Tied to Volt Typhoon’s ‘Silent Train’ Network](https://www.securityweek.com/cisco-sd-wan-zero-day-exploitation-tied-to-volt-typhoons-silent-train-network/) (SecurityWeek)
- [Cisco Patches Actively Exploited ASA and FTD VPN Flaw That Can Crash Firewalls](https://thehackernews.com/2026/10/cisco-patches-actively-exploited-asa.html) (The Hacker News)
- [Volt Typhoon Used Covert Silent Train Network in Four Zero-Day Exploitation Campaigns](https://thehackernews.com/2026/10/volt-typhoon-used-covert-silent-train.html) (The Hacker News)
- [PHP2Shell Attacks Root Palo Alto Firewalls but Fail Against WordPress](https://www.securityweek.com/php2shell-attacks-root-palo-alto-firewalls-but-fail-against-wordpress/) (SecurityWeek)

*The moat was never the point. They came for the gatehouse.*

## Related

- [PAN-OS and Cisco Email Gateway Zero-Days Exploited the Same Day](/field-notes/2026/10/15/field-note/)
- [vCenter and Cisco ASA Exploited as Patch Tuesday Fixes a Windows Zero-Day](/field-notes/2026/08/12/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*