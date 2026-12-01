---
layout: field_note
title: "Cisco FMC Static-Credential Zero-Day Lands in CISA KEV"
date: 2026-07-30
summary: "Cisco FMC static-credential zero-day (CVE-2026-20316) is in CISA KEV, Russia's Void Blizzard is riding an OWA zero-day for persistent mailbox access, and 30-plus Minnesota water utilities got hit in a coordinated OT attack."
description: "Cisco FMC static-credential zero-day (CVE-2026-20316) is in CISA KEV, Russia's Void Blizzard is riding an OWA zero-day for persistent mailbox access, and 30-plus Minnesota water utilities got hit in a coordinated OT attack."
---

## Today's Field Note
Three things are actually on fire today, the rest is AI think-pieces. Cisco's Secure FMC has a static-credential flaw, CVE-2026-20316, exploited in the wild and now sitting in CISA's KEV catalog. It lets an unauthenticated remote attacker log straight into your firewall management plane, which is exactly the box you do not want owned. Meanwhile Void Blizzard (Laundry Bear) is exploiting a Microsoft Exchange OWA zero-day to drop the OWAReaper backdoor and keep mailbox access after you rotate credentials, so your usual reset playbook does not evict them. And more than 30 Minnesota community water systems were hit in a coordinated OT attack, a reminder that small utilities remain soft targets.

## Today's Action
- Patch Cisco Secure FMC now for CVE-2026-20316 and confirm the management interface is not reachable from untrusted networks. Hunt logs for unexpected admin logins.
- Apply Microsoft's OWA fix and hunt for OWAReaper artifacts and rogue mailbox rules or persistence that survived a password reset. Rotating credentials alone will not clear Void Blizzard.
- If you run VMware, patch vCenter for CVE-2026-59309 (auth bypass, CVSS 9.8) while you are in the change window.
- Water and OT operators: verify remote-access paths to control systems, enforce MFA, and confirm manual failover works without the network.
- Review privileged account activity across firewall, mail, and OT management planes for the last two weeks.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-20316**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-20316) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-20316)
- **CVE-2026-59309**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-59309) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-59309)

## Sources

The reporting this post draws on:

- [Cisco Secure FMC Zero-Day Exploited in the Wild](https://www.securityweek.com/cisco-secure-fmc-zero-day-exploited-in-the-wild/) (SecurityWeek)
- [Cisco FMC Zero-Day Actively Exploited, Static Credentials Could Expose Sensitive Data](https://thehackernews.com/2026/07/cisco-fmc-zero-day-actively-exploited.html) (The Hacker News)
- [Cisco warns of FMC static credential flaw exploited in zero-day attacks](https://www.bleepingcomputer.com/news/security/cisco-warns-of-fmc-static-credential-flaw-exploited-in-zero-day-attacks/) (Bleeping Computer)
- [Three Critical VMware Flaws Allow Auth Bypass, Code Execution, and VM Escape](https://thehackernews.com/2026/07/three-critical-vmware-flaws-allow-auth.html) (The Hacker News)

*The credentials were static. The attackers were not.*

## Related

- [A Broken Dice Roll Let Someone Drain $70M From Coldcard Wallets](/2026/08/02/issue-007/)
- [Russia's Laundry Bear Used a Zimbra Zero-Click to Loot Mailboxes](/field-notes/2026/07/24/field-note/)
- [Iran-Linked Actors Hit 30-Plus Minnesota Water Systems](/field-notes/2026/07/31/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*