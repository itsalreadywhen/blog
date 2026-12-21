---
layout: field_note
title: "Keycloak Brokering Flaw Suspected in Attacks; Update to 26.8.3"
date: 2026-12-21
summary: "Update Keycloak to 26.8.3 if you broker external identity providers, rotate CI secrets exposed to fork pull request builds December 18 to 20, then patch Samba and VMware."
description: "Update Keycloak to 26.8.3 if you broker external identity providers, rotate CI secrets exposed to fork pull request builds December 18 to 20, then patch Samba and VMware."
---

## Today's Field Note
Incident responders suspect a Keycloak authentication bypass, CVE-2026-127227 (9.6), of giving attackers initial access, and a proof-of-concept is public. On unpatched deployments, anyone with a valid account at an external identity provider configured in Keycloak can log in as any local user, realm administrators included, without their password or MFA. Keycloak's limited logging has kept investigators from confirming the flaw was used, so save what records exist before you patch. Reminder: the federal deadline for Mitel's eight exploited MiCollab flaws is today.

## Today's Action
- **Keycloak:** Export each realm's events and identity provider configuration, then upgrade: upstream to 26.8.3; Red Hat builds (Keycloak 26.4 and 26.6, Single Sign-On 7.6) per Red Hat's advisory. Treat any realm with an identity provider (master included) as exposed. After patching, sign out its sessions, check admins and role assignments against a known-good list, and enable user and admin event saving. ([full story](/wire/2026/12/21/0436-keycloak-flaw-suspected-in-attacks-lets-brokered-users-log-i/))
- **CI and preview builds:** If your CI, Vercel or Netlify previews built a fork pull request December 18 to 20, rotate every secret those builds could read. Enable Vercel Git Fork Protection, review Netlify untrusted deploys, keep secrets from fork code. ([full story](/wire/2026/12/21/1404-gemini-cli-other-open-source-builds-ran-attacker-code-from-u/))
- **Developers using AI coding agents:** JFrog ties about 4,980 skills.sh skills to a Windows infostealer campaign. If anyone installed skills from its surge.sh sites or "-kit" repositories, isolate Windows machines with dxgibudget.exe or icmhost.exe under %LOCALAPPDATA%, then change saved passwords and end sessions from a clean device. ([full story](/wire/2026/12/21/1404-fake-ai-agent-skills-on-skills-sh-push-windows-infostealer-j/))
- **Samba:** Upgrade to 4.25.4, 4.24.11 or 4.23.15, or apply the posted patches for 15 CVEs, some exploitable without a login. If you suspect exploitation, reset affected passwords, domain controller machine passwords and krbtgt (twice). ([full story](/wire/2026/12/21/0130-samba-fixes-flaws-allowing-domain-takeover-some-without-a-lo/))
- **VMware:** Patch ESX 9.1.x.x to ESXi-9.1.2.0-25946735, 9.0.x.x to ESXi-9.0.2.0200-25953133, 8.0 to ESXi80U3m-25926933, VCF 5.x to 5.2.5, and other products per Broadcom's advisory; vCenter to 9.1.2.0100, 9.0.2.0400 or 8.0 U3n, restricting backup repository writes. Workstation and Fusion: see Broadcom's advisory. Disabling 3D graphics may reduce exposure but needs guest reboots. ([full story](/wire/2026/12/21/0130-broadcom-patches-vmware-esx-workstation-and-fusion-guest-to/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Monday, December 21:** Mitel MiCollab (7 flaws), Mitel MiCollab and MiVoice (CVE-2026-146868)
- **Wednesday, December 23:** F5 AI Guardrails and Red Team (CVE-2026-144435), Meta Platforms WhatsApp (CVE-2026-23871)
- **Thursday, December 24:** Palo Alto Networks PAN-OS (CVE-2026-0342)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-127227**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-127227) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-127227)

## Sources

The reporting this post draws on:

- [Critical Keycloak flaw reportedly exploited to hijack accounts](https://www.bleepingcomputer.com/news/security/critical-keycloak-flaw-reportedly-exploited-to-hijack-accounts/) (Bleeping Computer)
- [Nearly 5,000 Fake AI Agent Skills Flood skills.sh Rankings to Spread a Windows Infostealer](https://thehackernews.com/2026/12/nearly-5000-fake-ai-agent-skills-flood.html) (The Hacker News)
- [Attackers Run Malicious Code in Gemini CLI and Other Builds via Unmerged Pull Requests](https://thehackernews.com/2026/12/attackers-run-malicious-code-in-gemini.html) (The Hacker News)
- [Support Content Notification - Support Portal - Broadcom support portal](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39937) (support.broadcom.com)
- [Samba 4.25.4 - Release Notes](https://www.samba.org/samba/history/samba-4.25.4.html) (samba.org)
- [Twenty Pull Requests, Eleven Projects: How One Account Ran Code in gemini-cli's CI and in Vercel and Netlify Preview Builds - StepSecurity](https://www.stepsecurity.io/blog/massimotest2028-pull-request-ci-attack) (stepsecurity.io)
- [Critical VMware Flaws Could Enable VM Escape and Arbitrary Code Execution on Hosts](https://thehackernews.com/2026/12/four-critical-vmware-flaws-could-enable.html) (The Hacker News)
- [Gemini CLI, Supabase, MUI and nodejs.org Leaked Secrets Through Pull Requests](https://safedep.io/blog/fork-pull-request-secret-theft-gemini-cli-supabase) (safedep.io)

*Turn on event logging today. You can't export what was never saved.*

## Related

- [PingAM Remediation Published; ServiceNow Sandbox Escape Exploited](/field-notes/2026/12/20/field-note/)
- [1Password Confirms a GitHub-Based Backend Breach](/field-notes/2026/11/26/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*