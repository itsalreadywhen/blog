---
layout: field_note
title: "CVSS 10.0 Metabase SQLi Zero-Day Exploited to Steal Customer Data"
date: 2026-08-08
summary: "A CVSS 10.0 Metabase SQLi zero-day is being exploited to steal customer data, Progress Kemp LoadMaster's CVE-2026-8037 hit CISA KEV after nearly 800 exploit attempts, and N-able N-central attackers are persisting on managed systems."
description: "A CVSS 10.0 Metabase SQLi zero-day is being exploited to steal customer data, Progress Kemp LoadMaster's CVE-2026-8037 hit CISA KEV after nearly 800 exploit attempts, and N-able N-central attackers are persisting on managed systems."
---

## Today's Field Note
Three actively exploited flaws are worth your morning, and none of them care about your patch window. Metabase is bleeding: a maximum-severity, unauthenticated SQL injection zero-day (CVSS 10.0, no CVE assigned yet) is being used in the wild to breach instances and steal data, with Framework and Tally already named as victims. CISA added Progress Kemp LoadMaster's CVE-2026-8037 (CVSS 9.6, command injection) to KEV after roughly 792 recorded exploit attempts, so this is spray-and-pray, not theory. And N-able shipped N-central Hotfix 2 precisely because attackers are already inside managed systems and adapting faster than the first round of fixes. RMM compromise means downstream customers, so treat N-central like it is on fire until proven otherwise.

## Today's Action
- Apply the emergency Metabase update immediately, or pull the instance off the internet if you cannot patch today. Hunt for anomalous SQL and outbound data transfers going back several weeks.
- Patch Progress Kemp LoadMaster against CVE-2026-8037 now. If exposed to the internet, review logs for command injection attempts and unexpected admin activity.
- Deploy N-able N-central Hotfix 2 and assume compromise: audit for new accounts, rogue scheduled tasks, and persistence on both the N-central server and managed endpoints.
- For all three, rotate credentials and API tokens that touched the affected systems. SQLi and RMM access both mean stolen secrets.
- Check whether you are downstream of Framework, Tally, or an MSP running N-central, and start the customer-notification conversation before it starts itself.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-8037**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-8037) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-8037)

## Sources

The reporting this post draws on:

- [Progress Kemp LoadMaster Flaw Hits CISA KEV After 792 Reported Exploit Attempts](https://thehackernews.com/2026/08/progress-kemp-loadmaster-flaw-hits-cisa.html) (The Hacker News)
- [Metabase SQLi zero-day exploited in customer data-theft attacks](https://www.bleepingcomputer.com/news/security/framework-tally-disclose-metabase-data-theft-attacks/) (Bleeping Computer)

*The patch window closed while you were reading the changelog.*

## Related

- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)
- [Medtronic Notifies 3.8 Million as Citrix Bleed 2 Feeds Ransomware](/2026/07/05/issue-003/)
- [Cisco Patches Three 9.9 SD-WAN Bugs as AitM Phishing Hits Finance Teams](/field-notes/2026/08/07/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*