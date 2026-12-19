---
layout: field_note
title: "Drupal RCE Lands in KEV With a Three-Day Patch Deadline"
date: 2026-11-25
summary: "Drupal RCE is in active exploitation and on CISA KEV with a three-day patch deadline, while attackers chained PHP2Shell with the Fragnesia Linux kernel flaw to root Palo Alto firewalls."
description: "Drupal RCE is in active exploitation and on CISA KEV with a three-day patch deadline, while attackers chained PHP2Shell with the Fragnesia Linux kernel flaw to root Palo Alto firewalls."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first called Fragnesia a Palo Alto flaw. It is a Linux kernel flaw that attackers chained with PHP2Shell.*

## Today's Field Note
Two edge-facing problems are live right now. The Drupal security team confirms active exploitation of a critical RCE, CVE-2026-132165 (the Anthropic-scanner find), since at least Thursday, CISA has added it to KEV, and federal agencies are on a three-day clock. Separately, Palo Alto Networks patched Fragnesia after a China-linked group chained it with PHP2Shell to root 24 firewalls and a management server in AI-assisted attacks. Both target the gear that sits in front of everything else, which is exactly where you cannot afford an unauthenticated foothold. [Patch cadence](/rtfm/2026/07/08/patch-cadence-vs-patch-theater/) here is measured in hours, not maintenance windows.

## Today's Action
- Patch Drupal core to the fixed release now and treat any unpatched public site as already touched. Review logs back to Thursday.
- Confirm PAN-OS is on a PHP2Shell-fixed build with the management interface off the internet, then apply the Fragnesia fix. Audit for PHP2Shell artifacts and unexpected root shells.
- Pull both CVEs against your KEV-tracking process; the federal three-day deadline is a reasonable bar for everyone.
- For compromised-suspect Drupal hosts, hunt for webshells, new admin users, and modified cron entries; closing the patch gap is only half the job.
- Rotate any credentials or API keys reachable from an exposed firewall or CMS host before you call it closed.

## Sources

The reporting this post draws on:

- [Palo Alto Networks warns of Fragnesia flaw exploited in PAN-OS attacks](https://www.bleepingcomputer.com/news/security/palo-alto-networks-warns-of-fragnesia-flaw-exploited-in-pan-os-attacks/) (Bleeping Computer)
- [Palo Alto Networks Patches Fragnesia Flaw Used to Root Firewalls](https://www.securityweek.com/palo-alto-networks-patches-fragnesia-flaw-used-to-root-firewalls/) (SecurityWeek)

*The edge got hit. Try to notice before CISA does.*

## Related

- [1Password Confirms a GitHub-Based Backend Breach](/field-notes/2026/11/26/field-note/)
- [PAN-OS and Cisco Email Gateway Flaws Both Confirmed Exploited](/field-notes/2026/10/15/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*