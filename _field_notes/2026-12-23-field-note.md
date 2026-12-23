---
layout: field_note
title: "Trellix HX Appliances Under zero-day Attack: Patch, Then Hunt"
date: 2026-12-23
summary: "Patch and hunt on Trellix HX appliances, remove secrets Storm-3429 added in Entra ID beyond Ivanti credentials, update iPhones and iPads to iOS 27.3.1 and iPadOS 27.3.1, and purge pymilvus 3.0.6."
description: "Patch and hunt on Trellix HX appliances, remove secrets Storm-3429 added in Entra ID beyond Ivanti credentials, update iPhones and iPads to iOS 27.3.1 and iPadOS 27.3.1, and purge pymilvus 3.0.6."
---

## Today's Field Note
Trellix confirmed zero-day exploitation of its HX endpoint security appliances on December 5, and the Canadian Centre for Cyber Security warned about the attacks on December 22. The flaw lets attackers take over internet-facing appliances without logging in, so patch and hunt there first. Microsoft also says Storm-3429 added secrets and certificates to other Entra ID apps. Rotating only the stolen Ivanti credentials can leave it a way back in.

## Today's Action
- **Trellix HX:** Fixes are out. Apply them per Trellix's advisory, manually where auto-update missed, and disconnect HX-DMZ for Hotfix 1. Unpatched? Proxy only agent traffic, blocking /femex/. Hunt with Trellix's on-request indicators and check, or an offline disk image, since on-box checks may not be reliable on a compromised appliance; trust clean results only after reboot. Any hit: rotate PKI keys, redeploy agents. ([full story](/wire/2026/12/23/0703-trellix-hx-appliances-hit-by-zero-day-attacks-canada-warns/))
- **Ivanti cloud ITSM customers (Entra ID):** Microsoft says Storm-3429 also took Azure storage keys and Kubernetes credentials in some tenants; rotate them. Preserve Entra ID and mailbox logs from December 17 now. Remove unauthorized secrets and certificates added since then, replace every credential supplied to Ivanti and delete the old ones, and rotate searched-mailbox secrets. ([full story](/wire/2026/12/23/1146-storm-3429-signed-in-with-app-secrets-it-added-microsoft-say/))
- **iPhones and iPads:** Update iPhones and iPads to iOS 27.3.1 and iPadOS 27.3.1; CISA added the flaw to its exploited list December 22, federal deadline December 25. ([full story](/wire/2026/12/23/0011-cisa-describes-apple-ios-backup-flaw-as-sql-injection-in-mob/))
- **ServiceNow (all instances):** ServiceNow says it detected limited exploitation; CISA added the flaw to its exploited list December 22, federal deadline December 25. Review logs for compromise on every instance, hosted included. Self-hosted and partner-managed instances still need the fixed release in advisory KB3241765 for CVE-2026-138442. ([full story](/wire/2026/12/23/0011-servicenow-sandbox-escape-draws-cisa-patch-and-forensics-ord/))
- **PyMilvus:** Remove pymilvus 3.0.6 from environments, caches, mirrors and images, and pin 3.0.5. Socket says a bug appears to stop it sending anything, but rotate credentials on any system that imported it. ([full story](/wire/2026/12/23/0011-malicious-pymilvus-release-on-pypi-tried-to-steal-developer/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 23:** F5 AI Guardrails and Red Team (CVE-2026-144435), Meta Platforms WhatsApp (CVE-2026-23871)
- **Thursday, December 24:** Palo Alto Networks PAN-OS (CVE-2026-0342)
- **Friday, December 25:** Apple iOS and iPadOS (CVE-2026-145459), ServiceNow AI Platform (CVE-2026-138442)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-138442**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-138442) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-138442)

## Sources

The reporting this post draws on:

- [Critical Trellix Vulnerabilities Linked to Zero-Day Attacks](https://www.securityweek.com/critical-trellix-vulnerabilities-linked-to-zero-day-attacks/) (securityweek.com)
- [Hackers Behind Ivanti Breach Signed In to Microsoft Tenants Using App Secrets They Created](https://thehackernews.com/2026/12/hackers-behind-ivanti-breach-signed-in.html) (The Hacker News)
- [Hackers breach Microsoft Cloud Partner environments at Dicker Data](https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/) (Bleeping Computer)
- [Advisory](https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765) (support.servicenow.com)
- [PyMilvus Supply Chain Attack Targets Cloud and AI Developer Credentials](https://socket.dev/blog/pymilvus-compromise?utm_medium=feed) (Socket)
- [Trellix HX Console RCE Exploited as Zero-Day (CVE-2026-13403)](https://blog.ostorlab.co/trellix-hx-console-rce-cve-2026-13403.html) (blog.ostorlab.co)
- [Storm-3429 uses AOFs and targets Ivanti integration credentials for Microsoft Graph reconnaissance and mailbox access](https://www.microsoft.com/en-us/security/blog/2026/12/22/storm-3429-aofs-targets-ivanti-integration-credentials-microsoft-graph-reconnaissance-mailbox-access/) (Microsoft Security Blog)
- [Cyber Security Incident Update](https://www.dickerdata.com.au/blog/cyber-security-incident-update) (dickerdata.com.au)

*Changing the locks helps less when the intruder cut spare keys.*

## Related

- [Rotate Credentials Shared with Ivanti's Cloud ITSM Today](/field-notes/2026/12/22/field-note/)
- [Keycloak Brokering Flaw Suspected in Attacks; Update to 26.8.3](/field-notes/2026/12/21/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*