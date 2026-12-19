---
layout: field_note
title: "Ivanti Zero-Days Chained for Root on Fully Patched Appliances"
date: 2026-10-14
summary: "Attackers are chaining Ivanti Connect Secure zero-days for unauthenticated root on fully patched appliances, with one bug still unpatched, while Microsoft ships a record 1,411-flaw Patch Tuesday including an exploited Windows bug."
description: "Attackers are chaining Ivanti Connect Secure zero-days for unauthenticated root on fully patched appliances, with one bug still unpatched, while Microsoft ships a record 1,411-flaw Patch Tuesday including an exploited Windows bug."
last_modified_at: 2026-12-12 20:00:00 +00:00
---

*Correction, December 12: This note first told you to rely on Ivanti's Integrity Checker Tool. This attack evades it.*

## Today's Field Note
Volexity caught an actor chaining three Ivanti Connect Secure zero-days (CVE-2026-104935 among them) for unauthenticated remote code execution as root against fully patched appliances. Ivanti shipped fixes for two of the three and is telling customers to act immediately; the third fix is still pending, so patching does not fully close the door yet. This is the same playbook that has burned Ivanti edge devices repeatedly, and edge appliances do not give you the luxury of waiting for a maintenance window. Separately, Microsoft's October Patch Tuesday is a record 1,411 flaws including CVE-2026-96951, a Windows security feature bypass already exploited in the wild, plus two publicly disclosed zero-days. Prioritize the edge first, then the endpoint.

## Today's Action
- Patch Ivanti Connect Secure now for the two fixed zero-days, and treat the third (unpatched) as an active exposure: restrict management access and watch for the pending fix.
- Hunt your ICS appliances for compromise using Volexity's indicators, starting with requests whose X-DSCGI-PATH header does not match the URL path. Do not trust a clean Integrity Checker result: Volexity says this chain evades it. Assume breach on internet-facing gateways and rotate secrets.
- Deploy Microsoft's October updates, prioritizing CVE-2026-96951 (exploited) and the two publicly disclosed zero-days ahead of the full 1,411-flaw batch.
- Patch Ghostscript (CVE-2026-39919) on any server that renders uploaded PDFs, a common and overlooked RCE path.
- If you run multi-tenant apps on SAP's Cloud SDK for Python (CVSS 10), upgrade to 0.55.1 or later, then rotate the BTP OAuth2 client credentials.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-104935**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-104935) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-104935)
- **CVE-2026-39919**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-39919) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-39919)
- **CVE-2026-96951**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-96951) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-96951)

## Sources

The reporting this post draws on:

- [CISA Urges Immediate Ivanti Connect Secure Updates as Honeypots Log 105 Exploit Attempts](https://thehackernews.com/2026/10/cisa-urges-immediate-ivanti-connect.html) (The Hacker News)
- [Ivanti ICS Zero-Day Attacks Highlight Vendor Patching Hurdles](https://www.darkreading.com/vulnerabilities-threats/ivanti-ics-zero-day-attacks-vendor-patching) (Dark Reading)
- [SAP Discloses Critical CVSS 10 Flaw in Cloud SDK for Python Allowing OAuth2 Credential Theft](https://thehackernews.com/2026/10/sap-discloses-critical-cvss-10-flaw-in.html) (The Hacker News)
- [Attacker Chains Three Ivanti Connect Secure Zero-Days for Root Access, Only Two Patched So Far](https://thehackernews.com/2026/10/attacker-chains-three-ivanti-connect.html) (The Hacker News)

*You patched the box. The root shell was already inside.*

## Related

- [Ivanti Patches Two More Exploited Connect Secure Zero-Days](/field-notes/2026/11/02/field-note/)
- [Thousands of Supabase Databases Sit Wide Open](/field-notes/2026/09/29/field-note/)
- [The 11-byte Packet That Freezes an OpenSSL Server for Good](/2026/07/19/issue-005/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*