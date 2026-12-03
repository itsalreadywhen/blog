---
layout: field_note
title: "JetBrains Got Breached Through Its Own Unpatched TeamCity"
date: 2026-09-06
summary: "An unpatched StyleSmuggler zero-day is backdooring Magento and Adobe Commerce stores, MikroTik routers are being hijacked over exposed SSH, and JetBrains got breached through its own unpatched TeamCity."
description: "An unpatched StyleSmuggler zero-day is backdooring Magento and Adobe Commerce stores, MikroTik routers are being hijacked over exposed SSH, and JetBrains got breached through its own unpatched TeamCity."
---

## Today's Field Note
Three unauthenticated pre-auth problems land on the same day, and none of them wait for your change window. Sansec's StyleSmuggler is an unpatched zero-day in Magento Open Source and Adobe Commerce that runs code on the storefront server with no login, with active exploitation since September 4 and no vendor fix yet. CERT Polska separately warns that internet-exposed MikroTik SSH is being taken over for full admin with no authentication, hits confirmed from September 2. And JetBrains, the people who make TeamCity, got breached through their own unpatched TeamCity and are now telling Cadence users to rotate every credential, which is a useful reminder that "we shipped the patch" and "we applied the patch" are different sentences.

## Today's Action
- Magento/Adobe Commerce: apply Sansec's StyleSmuggler mitigations now, hunt for unexpected admin users, injected template code, and new files under app/ and pub/ since September 4.
- MikroTik: pull SSH off the public internet immediately, restrict to management VLAN or VPN, then audit for unknown admin accounts, scripts, and scheduled tasks.
- TeamCity: confirm the fix for the recently disclosed critical flaw is actually installed (a downloaded update is not a patched server), and check exposure to the internet.
- If you run Cadence or any TeamCity-driven pipeline, revoke and rotate all credentials and secrets, especially AWS keys, per JetBrains' guidance.
- Log every one of these external services and diff against a known-good baseline before you trust a clean scan.

## Sources

The reporting this post draws on:

- [Attackers Breached JetBrains Cadence via Unpatched TeamCity, Extracting AWS Credentials](https://thehackernews.com/2026/09/attackers-breached-jetbrains-cadence.html) (The Hacker News)
- [Unpatched Magento and Adobe Commerce Zero-Day Exploited to Backdoor Online Stores](https://thehackernews.com/2026/09/unpatched-magento-and-adobe-commerce.html) (The Hacker News)
- [Magento StyleSmuggler zero-day exploited to deploy Linux backdoor](https://www.bleepingcomputer.com/news/security/magento-stylesmuggler-zero-day-exploited-to-deploy-linux-backdoor/) (Bleeping Computer)
- [Adobe Commerce Zero-Day Exploited to Backdoor Online Stores](https://www.securityweek.com/adobe-commerce-zero-day-exploited-to-backdoor-online-stores/) (SecurityWeek)

*Patched and applied are two different words. Check which one you actually did.*

## Related

- [Adobe's StyleSmuggler Magento Zero-Day Is Under Active Exploitation](/field-notes/2026/09/08/field-note/)
- [TeamCity Exploited and CISA Gives a 3-Day Deadline on Three KEV Flaws](/field-notes/2026/08/06/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*