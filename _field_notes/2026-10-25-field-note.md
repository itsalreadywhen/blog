---
layout: field_note
title: "BlackX UEFI Bootkit Uses Baton Drop to Bypass Secure Boot"
date: 2026-10-25
summary: "A new UEFI bootkit called BlackX exploited the old Baton Drop (CVE-2022-21894) flaw to bypass Secure Boot in an espionage campaign uncovered in early 2026."
description: "A new UEFI bootkit called BlackX exploited the old Baton Drop (CVE-2022-21894) flaw to bypass Secure Boot in an espionage campaign uncovered in early 2026."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first implied that installing the Secure Boot updates was enough. The revocations have to be triggered by hand.*

## Today's Field Note
BlackX is a fresh UEFI bootkit caught in an espionage campaign in early 2026, and it is not using anything new to get in. It rides Baton Drop (CVE-2022-21894), a Secure Boot bypass that Microsoft patched back in 2022, which means the vulnerable bootloaders are still trusted on machines that never applied the revocations. Once resident, BlackX loads a malicious driver built to interfere with Kaspersky and Avast protections, giving attackers persistence that loads before Windows and sits below your EDR. The lesson is boring and familiar: a four-year-old bug is still good enough when nobody updated the DBX. Firmware-level persistence is expensive to detect after the fact, so the cheap win is denying the entry point now.

## Today's Action
- Follow KB5025885 and trigger the Secure Boot revocations by hand for Baton Drop (CVE-2022-21894). Installing the updates does not do it; every BlackX victim was fully patched.
- Confirm Secure Boot is actually enabled and enforcing across your fleet (present in firmware is not enough), and flag any machines where it is disabled.
- Hunt for tampering with Kaspersky and Avast agents: unexpected service stops, driver load failures, or missing telemetry are your early signals.
- Pull firmware and boot integrity measurements where you have TPM attestation, and compare against known-good baselines for high-value hosts.
- Prioritize remediation on endpoints that have never received post-2022 DBX updates, since those are the ones still trusting the old boot managers.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2022-21894**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2022-21894) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2022-21894)

## Sources

The reporting this post draws on:

- [BlackX UEFI bootkit exploits Baton Drop flaw to bypass Secure Boot](https://www.bleepingcomputer.com/news/security/blackx-uefi-bootkit-exploits-baton-drop-flaw-to-bypass-secure-boot/) (Bleeping Computer)

*The vulnerability was patched in 2022. The revocation, apparently, was optional.*

## Related

- [North Korea's TraderTraitor Pulls Off a $6.43 Billion Binance Heist](/2026/11/01/issue-019/)
- [Russia's Laundry Bear Used a Zimbra Zero-Click to Loot Mailboxes](/field-notes/2026/07/24/field-note/)
- [CISA Confirms Attacks on vCenter, Expressway, Roller and NetWeaver](/field-notes/2026/11/21/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*