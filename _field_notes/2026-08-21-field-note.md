---
layout: field_note
title: "Max-Severity Entra ID RCE Is Under Active Exploitation"
date: 2026-08-21
summary: "Max-severity Entra ID RCE (CVE-2026-69836) and GitLab CVE-2026-19478 are both under active exploitation, while a poisoned arrayref Rust crate slips build-time malware into the supply chain."
description: "Max-severity Entra ID RCE (CVE-2026-69836) and GitLab CVE-2026-19478 are both under active exploitation, while a poisoned arrayref Rust crate slips build-time malware into the supply chain."
---

## Today's Field Note
Two active-exploitation items land on the same day, and they both hit trust anchors. Microsoft's Entra ID flaw (CVE-2026-69836, CVSS 10.0) is a remote code execution bug in the identity layer that everything downstream leans on. Microsoft says it patched the service side and no customer action is required, which is technically true and operationally insufficient: if it touched your tenant during the exposure window, you want to know. Meanwhile GitLab's CVE-2026-19478 (CVSS 9.4) went from disclosure to in-the-wild exploitation in days per watchTowr, letting unauthenticated attackers rewrite or delete public projects. And North Korean actors quietly poisoned the arrayref Rust crate (plus internment and append-only-vec), executing malware at compile time across packages with hundreds of millions of downloads.

## Today's Action
- Patch self-managed GitLab to the fixed release for CVE-2026-19478 now, and audit public projects for unauthorized modification or deletion.
- Review Entra ID sign-in and audit logs for anomalous activity during the exposure window; hunt for unexpected service principals, app registrations, and token grants despite Microsoft's "no action" line.
- Pin and audit Rust dependencies: block arrayref 0.3.10, internment 0.8.7, and append-only-vec 0.1.9, and scan CI build logs for outbound fetches during compilation.
- Rotate any developer credentials or secrets exposed on machines that built with the poisoned crates.
- Confirm your GitLab and Entra instances are logging to somewhere attackers cannot reach, then set alerts on the above indicators.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-19478**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19478) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19478)
- **CVE-2026-69836**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-69836) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-69836)

## Sources

The reporting this post draws on:

- [GitLab CVE-2026-19478 Comes Under Active Exploitation Within Days of Disclosure](https://thehackernews.com/2026/08/gitlab-cve-2026-19478-comes-under.html) (The Hacker News)
- [Microsoft Entra ID Flaw (CVSS 10.0) Exploited in Wild, Allows Remote Code Execution](https://thehackernews.com/2026/08/microsoft-entra-id-flaw-cvss-100.html) (The Hacker News)
- [Rust Supply Chain Attack Linked to North Korean Hackers](https://www.securityweek.com/rust-supply-chain-attack-linked-to-north-korean-hackers/) (SecurityWeek)
- [Critical GitLab Flaw Exploited Shortly After Disclosure](https://www.securityweek.com/critical-gitlab-flaw-exploited-shortly-after-disclosure/) (SecurityWeek)

*Vendors patched the server. Your logs are still your problem.*

## Related

- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)
- [Critical Windows IKE RCE Under Active Exploitation](/field-notes/2026/08/19/field-note/)
- [Linux Kernel Root Flaw Gets a Fix as North Korean npm Typosquats Spread](/field-notes/2026/07/04/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*