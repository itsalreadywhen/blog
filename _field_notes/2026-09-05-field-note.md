---
layout: field_note
title: "NetScaler Bypass and a PaperCut RCE Chain Are Hitting Schools"
date: 2026-09-05
summary: "Citrix NetScaler auth bypass (CVE-2026-19490) is under active exploitation and PaperCut RCE chain is hitting schools; patch both now."
description: "Citrix NetScaler auth bypass (CVE-2026-19490) is under active exploitation and PaperCut RCE chain is hitting schools; patch both now."
---

## Today's Field Note
Two edge-facing bugs are already being turned. Attackers are exploiting Citrix NetScaler auth bypass CVE-2026-19490 in the wild per Previdian, and if the last few years taught you anything, NetScaler compromises end in webshells, session theft, and quiet persistence that survives the patch. Separately, Arctic Wolf is tracking exploitation of the PaperCut chain (CVE-2026-81578 auth bypass plus CVE-2026-82078 RCE) against schools and universities across the US and Europe, used for command execution, recon, and credential harvesting. NetScaler and PaperCut are both the kind of forgotten appliances that sit internet-exposed and unpatched for months. That is the whole game here: neither is exotic, both are exposed, and both are being hit today.

## Today's Action
- Patch Citrix NetScaler for CVE-2026-19490 now, then hunt for post-exploit activity (rogue sessions, new files in NSIP web dirs, unexpected admin logins) because patching does not evict an existing intruder.
- Apply the PaperCut fixes for CVE-2026-81578 and CVE-2026-82078; if you run PaperCut in education, treat it as already probed.
- Pull PaperCut off the public internet or put it behind SSO/VPN, and rotate any credentials it stored or brokered.
- Review NetScaler and PaperCut logs back to the disclosure window for command execution and recon, starting well before today.
- Confirm neither appliance is exposed via forgotten NAT rules or shadow deployments before you call it done.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-19490**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-19490) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-19490)
- **CVE-2026-81578**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-81578) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-81578)
- **CVE-2026-82078**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-82078) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-82078)

## Sources

The reporting this post draws on:

- [Critical Citrix NetScaler auth bypass now leveraged in attacks](https://www.bleepingcomputer.com/news/security/hackers-target-critical-citrix-netscaler-auth-bypass-in-attacks/) (Bleeping Computer)
- [Attackers Exploit PaperCut Flaws to Steal Credentials From Schools and Universities](https://thehackernews.com/2026/09/attackers-exploit-papercut-flaws-to.html) (The Hacker News)

*It's not if your NetScaler is exposed, it's who found it first.*

## Related

- [PaperCut Zero-Days Hit KEV as Artifactory Bypass Is Exploited](/field-notes/2026/09/01/field-note/)
- [Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware](/field-notes/2026/07/21/field-note/)
- [Alleged IDScan Leak Dumps 153 Million Driver's License Scans](/2026/09/06/issue-012/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*