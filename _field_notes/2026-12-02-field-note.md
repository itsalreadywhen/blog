---
layout: field_note
title: "WhatsApp to Force iPhone Updates as Web-Based iOS Malware Spreads"
date: 2026-12-02
summary: "WhatsApp will force iPhone updates over active web-based iOS malware, HPE patches maximum-severity hardcoded credentials in Networking Central On-Premises, and an 18-year-old EDK II flaw (CVE-2026-97631) threatens Secure Boot."
description: "WhatsApp will force iPhone updates over active web-based iOS malware, HPE patches maximum-severity hardcoded credentials in Networking Central On-Premises, and an 18-year-old EDK II flaw (CVE-2026-97631) threatens Secure Boot."
---

## Today's Field Note
WhatsApp will force iPhone users on vulnerable iOS versions to update over the coming weeks, and Telegram is echoing the warning, after malware began compromising older iPhones through nothing more than a visit to a malicious website. When a messaging app has to do Apple's patch enforcement for it, the exposed population is large and the exploitation is real. Separately, HPE patched 21 flaws in Networking Central On-Premises (COP), two of them maximum-severity hardcoded credentials. Bugs like that rarely stay quiet for long once the diff is public. And CVE-2026-97631, an 18-year-old bug in EDK II's network-boot code found independently by Google and Anthropic models, lets an attacker on the network crash a machine while it network-boots or, if they know its firmware build, run code before the OS loads. It was used to get past Secure Boot in the lab.

## Today's Action
- Pull iOS version inventory from your MDM today. Enforce a minimum OS version and block noncompliant devices from email, SSO and VPN until they update.
- Treat older iPhones belonging to executives, admins and other high-value staff as potentially compromised. Update first, then review recent account activity.
- Patch HPE Networking Central On-Premises now. Until you can, restrict its management interface to a dedicated admin network and review logins for unfamiliar sessions.
- Inventory systems that use PXE or HTTP network boot, then track OEM firmware updates for CVE-2026-97631. Disable network boot wherever it isn't needed.
- Isolate provisioning and imaging VLANs so that "reach the machine while it boots" requires more than any foothold on the LAN.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-97631**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-97631) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-97631)

## Sources

The reporting this post draws on:

- [Telegram, WhatsApp Urge Users to Immediately Update Older iPhones](https://www.securityweek.com/telegram-whatsapp-urge-users-to-immediately-update-older-iphones/) (SecurityWeek)
- [WhatsApp to Force iPhone Users to Update iOS as Website-Based Malware Attacks Spread](https://thehackernews.com/2026/12/whatsapp-to-force-iphone-users-to.html) (The Hacker News)
- [HPE warns of hardcoded credentials in Networking COP platform](https://www.bleepingcomputer.com/news/security/hpe-warns-admins-of-networking-cop-hardcoded-credentials/) (Bleeping Computer)
- [Google and Anthropic AI Found an 18-Year-Old UEFI Flaw That Can Bypass Secure Boot](https://thehackernews.com/2026/12/google-and-anthropic-ai-found-18-year.html) (The Hacker News)

*The exploit only needed a link. Your patch cycle needs a deadline.*

## Related

- [N-central Zero-Days and an Apache HTTP/2 RCE Demand Action Today](/field-notes/2026/11/12/field-note/)
- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)
- [Privileged Access Management Beyond the Vault](/rtfm/2026/10/28/privileged-access-management-beyond-the-vault/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*