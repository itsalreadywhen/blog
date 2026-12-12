---
layout: field_note
title: "Thousands of Supabase Databases Sit Wide Open"
date: 2026-09-29
summary: "Apple patched an actively exploited CoreGraphics zero-day (CVE-2026-86950) while thousands of Supabase databases sit wide open and the MCP Python SDK leaks OAuth secrets."
description: "Apple patched an actively exploited CoreGraphics zero-day (CVE-2026-86950) while thousands of Supabase databases sit wide open and the MCP Python SDK leaks OAuth secrets."
---

## Today's Field Note
Apple shipped emergency fixes for CVE-2026-86950, an out-of-bounds write in CoreGraphics reported by Meta and used in what Apple politely calls "extremely sophisticated" targeted attacks. That is the usual language for commercial spyware hitting a short list of high-value phones, so it matters most if you carry journalists, execs, or dissidents on your roster. Meanwhile the boring stuff keeps bleeding: researchers found over 16,000 misconfigured Supabase databases exposing PII, passwords, and auth tokens to anyone who asks. And the MCP Python SDK (fixed in 1.30.0 and 2.2.0) was shipping client secrets and PKCE keys to attacker-controlled token endpoints, which is the kind of supply-chain footgun that scales as fast as everyone's rush to bolt agents onto everything.

## Today's Action
- Push the Apple updates (iOS, iPadOS, macOS) to all managed devices now, and prioritize high-risk users first.
- Inventory any apps built on the MCP Python SDK and bump to 1.30.0 on the 1.x line or 2.2.0 on 2.x. If you use the client-credentials or private-key JWT providers, also set `issuer=`, because the upgrade does nothing for them without it. Rotate any OAuth client secrets that may have leaked.
- Audit your Supabase deployments: enforce Row Level Security, check for publicly readable tables, and rotate exposed service keys.
- Confirm your MDM can verify the CoreGraphics patch landed rather than just marking it "assigned."
- If you have targeted-attack risk (execs, journalists, activists), enable Lockdown Mode on their Apple devices.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-86950**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-86950) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-86950)

## Sources

The reporting this post draws on:

- [Official MCP Python SDK Flaw Can Let Malicious Servers Steal OAuth Credentials](https://thehackernews.com/2026/09/official-mcp-python-sdk-flaw-can-let.html) (The Hacker News)
- [Apple Patches CoreGraphics Flaw Possibly Exploited in Targeted Attacks](https://thehackernews.com/2026/09/apple-patches-coregraphics-flaw.html) (The Hacker News)
- [Apple Patches Zero-Day Linked to ‘Extremely Sophisticated Attack’](https://www.securityweek.com/apple-patches-meta-reported-zero-day-linked-to-extremely-sophisticated-attack/) (SecurityWeek)
- [Apple Zero-Day Vulnerability Weaponized in Targeted Attacks](https://www.darkreading.com/cyberattacks-data-breaches/apple-zero-day-vulnerability-weaponized-targeted-attacks) (Dark Reading)

*Patch the phones, close the buckets, rotate the secrets. Same list, new day.*

## Related

- [NetScaler CVE-2026-88772 Exploited With Public Exploit Details](/field-notes/2026/09/30/field-note/)
- [WhatsApp to Force iPhone Updates as Web-Based iOS Malware Spreads](/field-notes/2026/12/02/field-note/)
- [France's Tax Office Missed Attackers Using Stolen Staff Passwords](/2026/10/04/issue-016/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*