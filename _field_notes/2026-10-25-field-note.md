---
layout: field_note
title: "BlackX UEFI Bootkit Uses Baton Drop to Bypass Secure Boot"
date: 2026-10-25
summary: "A new UEFI bootkit called BlackX is exploiting the old Baton Drop (CVE-2022-21894) flaw to bypass Secure Boot in an active espionage campaign."
description: "A new UEFI bootkit called BlackX is exploiting the old Baton Drop (CVE-2022-21894) flaw to bypass Secure Boot in an active espionage campaign."
---

## Today's Field Note
BlackX is a fresh UEFI bootkit caught in an espionage campaign in early 2026, and it is not using anything new to get in. It rides Baton Drop (CVE-2022-21894), a Secure Boot bypass that Microsoft patched back in 2022, which means the vulnerable bootloaders are still trusted on machines that never applied the revocations. Once resident, BlackX loads a malicious driver built to interfere with Kaspersky and Avast protections, giving attackers persistence that survives reinstalls and sits below your EDR. The lesson is boring and familiar: a four-year-old bug is still good enough when nobody updated the DBX. Firmware-level persistence is expensive to detect after the fact, so the cheap win is denying the entry point now.

## Today's Action
- Apply the Secure Boot DBX revocation updates (KB5025885 and the subsequent rollups) to revoke the vulnerable bootloaders abused by Baton Drop (CVE-2022-21894).
- Confirm Secure Boot is actually enabled and enforcing across your fleet (present in firmware is not enough), and flag any machines where it is disabled.
- Hunt for tampering with Kaspersky and Avast agents: unexpected service stops, driver load failures, or missing telemetry are your early signals.
- Pull firmware and boot integrity measurements where you have TPM attestation, and compare against known-good baselines for high-value hosts.
- Prioritize remediation on endpoints that have never received post-2022 DBX updates, since those are the ones still trusting the old shim.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2022-21894**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2022-21894) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2022-21894)

## Sources

The reporting this post draws on:

- [BlackX UEFI bootkit exploits Baton Drop flaw to bypass Secure Boot](https://www.bleepingcomputer.com/news/security/blackx-uefi-bootkit-exploits-baton-drop-flaw-to-bypass-secure-boot/) (Bleeping Computer)

*The vulnerability was patched in 2022. The patch, apparently, was optional.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [PHP Ships Only Mitigations for an Unpatched RCE](/field-notes/2026/10/24/field-note/)
- [Encryption in Transit and at Rest — Where Programs Still Skip It](/rtfm/2026/10/21/encryption-in-transit-and-at-rest-where-programs-still-skip-it/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*