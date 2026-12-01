---
layout: field_note
title: "WSO2 JWT Bypass Lets Attackers Forge Admin Tokens"
date: 2026-09-16
summary: "WSO2 API Manager JWT bypass (CVE-2026-5430) is under active exploitation with forged admin tokens, while attackers plant PHP web shells via a WooCommerce plugin flaw and Google patches an actively exploited Pixel modem zero-day."
description: "WSO2 API Manager JWT bypass (CVE-2026-5430) is under active exploitation with forged admin tokens, while attackers plant PHP web shells via a WooCommerce plugin flaw and Google patches an actively exploited Pixel modem zero-day."
---

## Today's Field Note
Three things are actually burning today, so ignore the AI conference noise. CVE-2026-5430, a CVSS 9.8 JWT signature bypass in WSO2 API Manager, is being exploited in the wild with forged admin tokens, per watchTowr, which means full account takeover on anything internet-facing. Wordfence is separately watching unauthenticated attackers upload PHP backdoors through WooCommerce Wholesale Lead Capture (6,000+ installs), a straight path to RCE on your storefront. And Google's September Pixel patch closes 110 bugs including a modem zero-day already used in limited, targeted attacks, which is the kind of thing that lands on executives and journalists first, not everyone. Patch the perimeter stuff before you touch anything else.

## Today's Action
- Patch WSO2 API Manager now, then hunt for forged JWTs and anomalous admin sessions in logs going back weeks, since exploitation predates disclosure.
- Update or remove WooCommerce Wholesale Lead Capture, and scan web roots for freshly dropped PHP files and unexpected uploads.
- Push the September 2026 update to all Pixel fleet devices, prioritizing high-risk users (execs, legal, press contacts).
- Audit any internet-exposed WSO2 instances for admin accounts created or modified recently, and rotate keys.
- Confirm your WAF (Wordfence or otherwise) is blocking the WooCommerce upload path as a stopgap until patching completes.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-5430**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-5430) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-5430)

## Sources

The reporting this post draws on:

- [Active Exploitation Attempts Target WSO2 API Manager JWT Bypass With Forged Admin Tokens](https://thehackernews.com/2026/09/active-exploitation-attempts-target.html) (The Hacker News)
- [Attackers Exploit WooCommerce Wholesale Lead Capture Flaw to Plant PHP Web Shells](https://thehackernews.com/2026/09/attackers-exploit-woocommerce-wholesale.html) (The Hacker News)
- [Enterprises Warned of Attacks Exploiting WSO2 Vulnerability](https://www.securityweek.com/enterprises-warned-of-attacks-exploiting-wso2-vulnerability/) (SecurityWeek)

*Patch the doors people are already walking through. The rest can wait.*

## Related

- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)
- [Chrome V8 Zero-Day Exploited as WordPress RCEs Draw 440,000 Attempts](/field-notes/2026/09/04/field-note/)
- [Detection Engineering Over Alert Fatigue](/rtfm/2026/09/16/detection-engineering-over-alert-fatigue/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*