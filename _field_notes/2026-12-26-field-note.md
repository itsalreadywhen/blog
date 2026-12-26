---
layout: field_note
title: "Frappe Cloud Breach: Rotate Every Site's Secrets Today"
date: 2026-12-26
summary: "Frappe Cloud customers should revoke and rotate every site secret now, then plan around the Blackboard LMS outage, update Apple devices for the AirDrop flaw, install Ubuntu's anacron fixes and block internet access to PaperCut NG/MF servers."
description: "Frappe Cloud customers should revoke and rotate every site secret now, then plan around the Blackboard LMS outage, update Apple devices for the AirDrop flaw, install Ubuntu's anacron fixes and block internet access to PaperCut NG/MF servers."
---

## Today's Field Note
Frappe says an attacker used software flaws on December 23 to reach Frappe Cloud servers and customer sites. It tells customers to treat every site as affected: passwords, API secrets, config credentials, encryption_key and GitHub tokens may be exposed. That comes first because the fix is yours to do. Blackboard LMS is also offline, and Blackboard says it will return only when it is confident the service is safe.

## Today's Action
- **Frappe Cloud:** Revoke credentials at each provider, AI keys first, and remove unknown API keys and Server Scripts. Rotate GitHub tokens, stored passwords (never db_password) and all user logins. With email working, change the encryption key, which resets API secrets and two-factor (brief maintenance, and connected apps stop), then add new secrets. ([full story](/wire/2026/12/26/0005-frappe-says-attacker-harvested-secrets-across-frappe-cloud-s/))
- **Blackboard LMS (universities):** Plan for it staying down. Offer course materials and lecture recordings through another channel and follow Blackboard's updates. ([full story](/wire/2026/12/26/1346-blackboard-pulls-its-lms-offline-while-it-investigates-secur/))
- **Apple devices:** Calif says the certificate flaw Apple fixed December 21 (CVE-2026-114015) also lets a nearby attacker skip the AirDrop prompt, even under Contacts Only, unless Lockdown Mode is on. Update iPhones to iOS 27.3.1, or 18.7.13 if older, and other Apple Account devices per Apple's security releases page. Calif says updating misses stolen device keys, and AirDrop Receiving Off helps there and on unpatched devices. Calif claims an unfixed bug does the same on 27.3.1; decline unexpected requests, even from familiar names. ([full story](/wire/2026/12/25/1851-ios-certificate-flaw-lets-nearby-attackers-skip-airdrop-prom/))
- **anacron (Ubuntu, Debian):** Ubuntu fixes have shipped. Install 2.3-50ubuntu1.1 on Ubuntu 26.10 (Stonking) or 2.3-53.1ubuntu1 on Tenacious. On Debian, move any 2.3-46 through 2.3-53 install to 2.3-53.1 (CVE-2026-159651). Then look for /tmp/anacron- files of exactly 4096 bytes (not yet fired) or larger (fired). ([full story](/wire/2026/12/25/1716-ubuntu-ships-reverted-anacron-builds-for-stonking-and-tenaci/))
- **PaperCut NG/MF:** PaperCut says attackers are exploiting chained flaws in internet-facing NG/MF servers, and recently updated releases remain vulnerable. Block internet access to NG/MF servers, including via reverse proxies, and check for compromise. Install 26.0.8 or 25.0.15 when released December 28 at 23:00 UTC; version 24 or earlier must upgrade to 26 first.

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Saturday, December 26:** Quantum CatDV (2 flaws), Six Apart Movable Type (2 flaws)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-114015**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-114015) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-114015)
- **CVE-2026-159651**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-159651) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-159651)

## Sources

The reporting this post draws on:

- [Bug #2194102 “backdoor shipped in stonking and tenacious” : Bugs : anacron package : Ubuntu](https://bugs.launchpad.net/ubuntu/+source/anacron/+bug/2194102) (bugs.launchpad.net)
- [About the security content of iOS 27.3.1 and iPadOS 27.3.1 - Apple Support](https://support.apple.com/en-us/150281) (support.apple.com)
- [Gen Blogs](https://www.gendigital.com/blog/insights/research/lazarus-blindingcan-attack-chain) (gendigital.com)
- [CI Secrets Exposed at Frappe and cBioPortal](https://safedep.io/blog/frappe-cbioportal-ci-secrets) (safedep.io)
- [Blackboard takes its learning platform offline worldwide over security incident, cutting off universities](https://databreaches.net/2026/12/26/blackboard-takes-its-learning-platform-offline-worldwide-over-security-incident-cutting-off-universities/) (DataBreaches.net)
- [Re: backdoor in upstream anacron since Dec 2025](https://seclists.org/oss-sec/2026/q4/1327) (oss-security)
- [iOS Certificate Flaw Could Let Nearby Attackers Force iPhones to Open AirDrop PDFs Without a Tap](https://thehackernews.com/2026/12/researchers-exploit-ios-certificate.html) (The Hacker News)
- [Security Incident 2026-12-23](https://docs.frappe.io/cloud/security-incident-2026-12-23) (docs.frappe.io)

*Rotate first. Wonder later.*

## Related

- [Rotate Credentials Shared with Ivanti's Cloud ITSM Today](/field-notes/2026/12/22/field-note/)
- [WhatsApp to Force iPhone Updates as Web-Based iOS Malware Spreads](/field-notes/2026/12/02/field-note/)
- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*