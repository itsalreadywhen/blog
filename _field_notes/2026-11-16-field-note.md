---
layout: field_note
title: "NoisyTCP: An 11-Year-Old Linux Flaw Remote-Crashes Default Servers"
date: 2026-11-16
summary: "NoisyTCP (11-year-old Linux kernel flaw) lets attackers remote-crash default Nginx/Apache/SSH servers, Kaspersky details a BO Team intrusion that used Log4Shell against vCenter, and the FBI flags the ARTEX AI framework tied to a ConnectWise supply-chain breach."
description: "NoisyTCP (11-year-old Linux kernel flaw) lets attackers remote-crash default Nginx/Apache/SSH servers, Kaspersky details a BO Team intrusion that used Log4Shell against vCenter, and the FBI flags the ARTEX AI framework tied to a ConnectWise supply-chain breach."
---

## Today's Field Note
Three things worth your attention. NoisyTCP is an 11-year-old Linux kernel bug that reaches almost every distro and lets a remote attacker crash servers running Nginx, Apache, and SSH in default configs. No RCE, but a reliable DoS against your front door is still a bad day. Meanwhile Kaspersky detailed how BO Team (aka Black Owl) used Log4Shell on a Russian developer's vCenter in 2025 and walked it all the way to a code-signing server, proving that 2021's headline CVE never actually left. And the FBI is warning that the ARTEX AI pentest framework is automating real intrusions, including a ConnectWise supply-chain breach that reached Microsoft 365 tenants. The tooling is getting faster; your [patch cadence](/rtfm/2026/07/08/patch-cadence-vs-patch-theater/) is not.

## Today's Action
- Apply the NoisyTCP kernel patches as your distros ship them, and prioritize internet-facing Nginx, Apache, and SSH hosts.
- Hunt for Log4Shell (CVE-2021-44228) in VMware vCenter and any Java-stack you assumed was patched; validate, do not trust the [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/).
- Treat code-signing infrastructure as crown-jewel: isolate it, rotate signing keys if BO Team IOCs match, and audit recent signing activity.
- Review ConnectWise and other RMM/supply-chain connectors into your M365 tenant; revoke stale app consents and check sign-in logs.
- Watch for ARTEX-style automated recon in your edge logs: fast, broad, scripted probing is the tell.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2021-44228**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2021-44228) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2021-44228)

## Sources

The reporting this post draws on:

- [BO Team Exploits Log4Shell in VMware vCenter, Compromises Russian Firm's Code-Signing Server](https://thehackernews.com/2026/11/bo-team-exploits-log4shell-in-vmware.html) (The Hacker News)
- [Criminals are using ARTEX AI agents to speed up cyberattacks, FBI warns](https://www.malwarebytes.com/blog/ai/2026/11/criminals-are-using-artex-ai-agents-to-speed-up-cyberattacks-fbi-warns) (Malwarebytes Labs)

*Old bugs don't retire. They just wait for you to forget them.*

## Related

- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)
- [Arista VeloCloud Hit by Its Third Zero-Day in Four Months](/field-notes/2026/10/23/field-note/)
- [ConnectWise Cloud Backup Credential Abuse Hits 173 M365 Tenants](/field-notes/2026/10/17/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*