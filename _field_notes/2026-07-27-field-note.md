---
layout: field_note
title: "Hijacked Captive Portals Phish Traveling Staff for M365 Logins"
date: 2026-07-27
summary: "A threat actor is hijacking public Wi-Fi captive portals to phish Microsoft 365 credentials from traveling staff, while healthcare breaches at DentaQuest and MCBS expose over 24 million people."
description: "A threat actor is hijacking public Wi-Fi captive portals to phish Microsoft 365 credentials from traveling staff, while healthcare breaches at DentaQuest and MCBS expose over 24 million people."
---

## Today's Field Note
The interesting one today is quiet: a threat actor has compromised public Wi-Fi gateway appliances and is using the captive portal login flow to harvest Microsoft 365 credentials from traveling employees. This is the airport lounge and hotel lobby coming home to your tenant, and it sails right past anyone who trusts "the network prompted me to sign in." Meanwhile the healthcare data keeps pouring out: DentaQuest lost personal and dental records on potentially 23 million people, and the PEAR group claims 3 TB from MCBS affecting 1.2 million more. None of this needs a novel exploit, just users who type passwords into whatever asks and identity controls that permit it.

## Today's Action
- Enforce [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/) (FIDO2 or certificate-based) on Microsoft 365 so a harvested password alone is useless.
- Brief traveling staff now: captive portals never ask for corporate credentials, only for accepting terms.
- Hunt Entra sign-in logs for M365 auths from hotel, airport, and conference ISP ranges paired with unusual geovelocity.
- Confirm your vendor and BAA inventory covers DentaQuest and MCBS-style third parties, and check for downstream exposure notices.
- Push VPN-always-on or [Zero Trust](/rtfm/2026/09/23/identity-is-the-new-perimeter/) access for remote staff so untrusted local gateways never see auth traffic.

*The network asked politely, and that was the whole trick.*

## Related

- [Vishing Crews Are Enrolling Their Own Passkeys in Entra ID](/field-notes/2026/07/10/field-note/)
- [Hotel Wi-Fi DNS Campaign Harvests Microsoft 365 Credentials](/field-notes/2026/07/25/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*