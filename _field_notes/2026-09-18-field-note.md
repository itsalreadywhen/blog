---
layout: field_note
title: "Brevo Supply-Chain Compromise Pushes ClickFix to 100,000 Sites"
date: 2026-09-18
summary: "Two critical unauthenticated RCE bugs (Check Point management servers and Orkes Conductor, the latter already exploited) plus a Brevo supply-chain compromise pushing ClickFix to 100k sites lead today's stack."
description: "Two critical unauthenticated RCE bugs (Check Point management servers and Orkes Conductor, the latter already exploited) plus a Brevo supply-chain compromise pushing ClickFix to 100k sites lead today's stack."
---

## Today's Field Note
Three things are burning today. Check Point patched a critical unauthenticated RCE (via LivePatch) in its Security Management and Log Servers, meaning the box that holds your firewall policy and admin access is the target. Orkes Conductor's CVE-2026-58138, an unauthenticated RCE through inline workflow definitions, is already being exploited in the wild, so treat any internet-facing Conductor as compromised until proven otherwise. And Brevo got its Cloudflare API key stolen, which attackers used to inject ClickFix scripts into JavaScript served across roughly 100,000 customer sites. This is the boring, effective pattern: one stolen key, downstream everywhere. None of it requires a novel technique, just a slow patch cycle and a trusted third party.

## Today's Action
- Apply the Check Point LivePatch fix to all Security Management and Log Servers now, and audit management-plane access logs for anomalous root activity.
- Patch Orkes Conductor immediately; if internet-exposed, pull it behind auth or offline and hunt for malicious inline workflow definitions given active exploitation of CVE-2026-58138.
- If you use Brevo, rotate any shared API keys, review the JavaScript embedded on your sites for injected ClickFix content, and check user endpoints for ClickFix-delivered payloads.
- Rotate and scope down any Cloudflare API keys held by third parties; enforce [least privilege](/rtfm/2026/07/01/least-privilege-actually-enforced/) and IP restrictions on worker deployment.
- Patch Docker Sandboxes on macOS (CVE-2026-77179) if developers use it, since guest code can read and modify host files.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-58138**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-58138) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-58138)
- **CVE-2026-77179**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-77179) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-77179)

## Sources

The reporting this post draws on:

- [Critical Docker Sandboxes Flaw Lets Malicious Guest Code Read and Modify macOS Host Files](https://thehackernews.com/2026/09/critical-docker-sandboxes-flaw-lets.html) (The Hacker News)
- [Critical Pre-Auth RCE in Orkes Conductor Workflow Platform Exploited in the Wild](https://thehackernews.com/2026/09/critical-pre-auth-rce-in-orkes.html) (The Hacker News)
- [Critical Orkes Conductor Vulnerability Exploited in Attacks](https://www.securityweek.com/critical-orkes-conductor-vulnerability-exploited-in-attacks/) (SecurityWeek)
- [Critical Check Point Management Flaw Lets Unauthenticated Attackers Run Code as Root](https://thehackernews.com/2026/09/critical-check-point-management-server.html) (The Hacker News)

*Someone else's stolen key is now your incident.*

## Related

- [Cisco ISE Zero-Day Scores a Perfect 10 as Orkes Conductor Is Exploited](/field-notes/2026/09/19/field-note/)
- [Gyazo Leak Exposes 23.6 Million Users and 490 Million Image Records](/2026/09/20/issue-014/)
- [macOS Screen Sharing Bypass PoC Exploited to Drop Monero Miners](/field-notes/2026/08/15/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*