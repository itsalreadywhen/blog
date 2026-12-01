---
layout: field_note
title: "WordPress wp2shell Gets a PoC as Inc Ransomware Chains SonicWall Bugs"
date: 2026-07-18
summary: "WordPress core wp2shell RCE has a public PoC and Inc ransomware is chaining SonicWall SMA zero-days for root, both under active or imminent exploitation."
description: "WordPress core wp2shell RCE has a public PoC and Inc ransomware is chaining SonicWall SMA zero-days for root, both under active or imminent exploitation."
---

## Today's Field Note
Two things are burning today, and neither waits for your change window. The wp2shell flaws in WordPress core (6.9 and 7.0) now have CVE IDs, a published mechanism, and a working PoC: an unauthenticated HTTP request runs code on a bare install, no plugins required. Separately, Inc ransomware is chaining two SonicWall SMA zero-days to reach root on mobile access appliances, which is the kind of edge box that fronts your whole environment. WordPress is the largest attack surface on the internet and SMA appliances are internet-facing by design, so both of these are being sprayed at scale right now. Patch state is your only real signal here.

## Today's Action
- Patch WordPress core to the fixed release immediately on every 6.9/7.0 host; if you run a persistent object cache, confirm the fix covers that condition and flush after updating.
- Hunt WordPress logs for anonymous POST requests to core endpoints and unexpected PHP writes to uploads or theme directories.
- Apply SonicWall's SMA fixes now; if you cannot patch today, pull the appliance's management interface off the public internet and restrict access.
- Check SMA appliances for Inc ransomware indicators: unexpected root shells, new admin accounts, and outbound connections you did not authorize.
- Rotate credentials and certs that transited any recently exposed SonicWall SMA, and treat root compromise as full-appliance compromise.

## Sources

The reporting this post draws on:

- [Inc Ransomware Exploits SonicWall SMA Zero-Days](https://www.darkreading.com/vulnerabilities-threats/inc-ransomware-exploits-sonicwall-sma-zero-days) (Dark Reading)
- [SonicWall SMA Zero-Days Exploited Before Disclosure to Gain Root Access](https://thehackernews.com/2026/07/sonicwall-sma-zero-days-exploited.html) (The Hacker News)

*The request was anonymous. So was the shell.*

## Related

- [Gunra Ransomware Chains Fortinet and Schneider Bugs Against Infrastructure](/field-notes/2026/08/11/field-note/)
- [Unit 42 Shows Malware Can Lift Google-Synced Passkeys](/field-notes/2026/08/04/field-note/)
- [Progress Tells ShareFile Customers to Power Off Their Servers](/2026/07/12/issue-004/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*