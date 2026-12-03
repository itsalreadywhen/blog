---
layout: field_note
title: "NetScaler Exploited Again, and a 16-Year-Old KVM Escape Gets a PoC"
date: 2026-07-07
summary: "NetScaler is under active exploitation again with a public PoC, while BeyondTrust ships critical pre-auth bypass fixes and a 16-year-old KVM escape (Januscape) drops with a working proof-of-concept."
description: "NetScaler is under active exploitation again with a public PoC, while BeyondTrust ships critical pre-auth bypass fixes and a 16-year-old KVM escape (Januscape) drops with a working proof-of-concept."
---

## Today's Field Note
It's a bad week to run edge appliances. Citrix NetScaler is bleeding again: attackers jumped on the latest memory disclosure flaw within hours of a public PoC landing, and if the last CitrixBleed taught us anything, session tokens are already walking out the door. Meanwhile BeyondTrust patched two critical pre-auth bypasses (CVE-2026-40138, CVSS 9.2) in Remote Support and Privileged Remote Access, the exact class of remote-access tooling attackers love because it hands them privileged footholds by design. Underneath all of it sits Januscape (CVE-2026-53359), a 16-year-old use-after-free in Linux KVM's shadow MMU that lets a guest VM escape to the host on both Intel and AMD; the public PoC only panics the host for now, but the researcher claims a working code-execution exploit exists. Patch the edge first, then worry about the hypervisor.

## Today's Action
- Patch NetScaler ADC/Gateway to the fixed build now, then rotate all session tokens and kill active sessions. A patch alone does not evict an attacker who already has valid tokens.
- Apply BeyondTrust's RS/PRA updates for CVE-2026-40138 immediately and audit recent admin sessions for unexpected authentications.
- Inventory KVM hosts and schedule the Januscape (CVE-2026-53359) kernel fix, prioritizing multi-tenant and untrusted-guest environments.
- Hunt NetScaler and BeyondTrust logs for post-exploitation signs (new accounts, unusual config changes, outbound connections) rather than assuming patching closed the window.
- Restrict management interfaces on all three to trusted networks; none of this should be reachable from the open internet.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-40138**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-40138) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-40138)
- **CVE-2026-53359**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-53359) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-53359)

## Sources

The reporting this post draws on:

- [BeyondTrust Patches Critical Auth Bypass Flaws in Remote Support and PRA](https://thehackernews.com/2026/07/beyondtrust-patches-critical-auth.html) (The Hacker News)
- [16-Year-Old Linux KVM Flaw Lets Guest VMs Escape to Host on Intel and AMD x86 Systems](https://thehackernews.com/2026/07/16-year-old-linux-kvm-flaw-lets-guest.html) (The Hacker News)
- [New Januscape Linux flaw allows VM escape on Intel, AMD devices](https://www.bleepingcomputer.com/news/linux/new-januscape-linux-kernel-flaw-allows-vm-escape-on-intel-amd-devices/) (Bleeping Computer)
- [Linux Kernel Vulnerability Allows VM Escape on Intel and AMD Systems](https://www.securityweek.com/linux-kernel-vulnerability-allows-vm-escape-on-intel-and-amd-systems/) (SecurityWeek)

*Patch the door before you inspect the foundation.*

## Related

- [Anubis Affiliates Ride Citrix Bleed 2 Into Ransomware Access](/field-notes/2026/07/03/field-note/)
- [NetScaler Zero-Day and Rejetto HFS Session Forgery Both Exploited](/field-notes/2026/10/05/field-note/)
- [Progress Tells ShareFile Customers to Power Off Their Servers](/2026/07/12/issue-004/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
