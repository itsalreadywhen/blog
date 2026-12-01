---
layout: field_note
title: "Drupal RCE Lands in KEV With a Three-Day Patch Deadline"
date: 2026-11-25
summary: "Drupal RCE is in active exploitation and on CISA KEV with a three-day patch deadline, while attackers chained Palo Alto's Fragnesia flaw to root firewalls."
description: "Drupal RCE is in active exploitation and on CISA KEV with a three-day patch deadline, while attackers chained Palo Alto's Fragnesia flaw to root firewalls."
---

## Today's Field Note
Two edge-facing problems are live right now. The Drupal security team confirms active exploitation of a critical RCE (the Anthropic-scanner find) since at least Thursday, CISA has added it to KEV, and federal agencies are on a three-day clock. Separately, Palo Alto Networks patched Fragnesia after a China-linked group chained it with PHP2Shell to root firewalls across 25 servers in AI-assisted attacks. Both target the gear that sits in front of everything else, which is exactly where you cannot afford an unauthenticated foothold. [Patch cadence](/rtfm/2026/07/08/patch-cadence-vs-patch-theater/) here is measured in hours, not maintenance windows.

## Today's Action
- Patch Drupal core to the fixed release now and treat any unpatched public site as already touched. Review logs back to Thursday.
- Apply the Palo Alto Networks Fragnesia fix on all PAN-OS firewalls and audit for PHP2Shell artifacts and unexpected root shells.
- Pull both CVEs against your KEV-tracking process; the federal three-day deadline is a reasonable bar for everyone.
- For compromised-suspect Drupal hosts, hunt for webshells, new admin users, and modified cron entries; closing the patch gap is only half the job.
- Rotate any credentials or API keys reachable from an exposed firewall or CMS host before you call it closed.

## Sources

The reporting this post draws on:

- [Palo Alto Networks warns of Fragnesia flaw exploited in PAN-OS attacks](https://www.bleepingcomputer.com/news/security/palo-alto-networks-warns-of-fragnesia-flaw-exploited-in-pan-os-attacks/) (Bleeping Computer)
- [Palo Alto Networks Patches Fragnesia Flaw Used to Root Firewalls](https://www.securityweek.com/palo-alto-networks-patches-fragnesia-flaw-used-to-root-firewalls/) (SecurityWeek)

*It's not if the edge gets hit. It's whether you noticed before CISA did.*

## Related

- [1Password Confirms a GitHub-Based Backend Breach](/field-notes/2026/11/26/field-note/)
- [PAN-OS and Cisco Email Gateway Zero-Days Exploited the Same Day](/field-notes/2026/10/15/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*