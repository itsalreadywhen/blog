---
layout: field_note
title: "Qilin and INC Exploit a Palo Alto Flaw to Bypass MFA"
date: 2026-10-21
summary: "PHP2Shell (CVE-2026-109618/109619) details leaked ahead of patch, a FortiSIEM RCE PoC is public, and Qilin/INC are actively exploiting Palo Alto CVE-2026-0257 to bypass MFA."
description: "PHP2Shell (CVE-2026-109618/109619) details leaked ahead of patch, a FortiSIEM RCE PoC is public, and Qilin/INC are actively exploiting Palo Alto CVE-2026-0257 to bypass MFA."
---

## Today's Field Note
Three things worth your morning. PHP shipped an out-of-cycle fix for two unauthenticated RCE bugs (CVE-2026-109618 and CVE-2026-109619, CVSS 9.2) after the details leaked early, so the window between disclosure and mass scanning is effectively closed. Separately, a public PoC now exists for the FortiSIEM path traversal (CVE-2026-106173, CVSS 9.4), meaning unauthenticated code execution against your logging stack is in reach of anyone. And Palo Alto confirms Qilin and INC ransomware crews are still exploiting CVE-2026-0257 to stand up rogue VPN connections and skip MFA, a bug patched back in May that plenty of shops never closed. None of these are theoretical. The PHP flaw hits anything running the stack, and the Fortinet and PAN-OS issues sit on exactly the boxes attackers love.

## Today's Action
- Patch PHP to the out-of-cycle release immediately on all internet-facing hosts; audit for unexpected processes spawned by php-fpm or webserver accounts.
- Apply the FortiSIEM fix for CVE-2026-106173 now, and restrict management interface access to trusted networks until confirmed patched.
- Verify PAN-OS and Prisma Access are patched for CVE-2026-0257, then review GlobalProtect logs for unauthorized or newly created VPN sessions.
- Check for forged certificates tied to the eight revoked eMudhra intermediate CA keys and push browser/OS updates that block them.
- If you run UpdraftPlus/UpdraftCentral, rotate connection keys and scan connected WordPress sites for planted backdoors.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-0257**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-0257) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-0257)
- **CVE-2026-106173**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-106173) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-106173)
- **CVE-2026-109618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109618)
- **CVE-2026-109619**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109619) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109619)

## Sources

The reporting this post draws on:

- [Qilin and INC Ransomware Groups Exploit Palo Alto Networks Flaw to Bypass MFA](https://thehackernews.com/2026/10/qilin-and-inc-ransomware-groups-exploit.html) (The Hacker News)
- [Critical FortiSIEM Flaw Gets Public Exploit PoC for Unauthenticated Remote Code Execution](https://thehackernews.com/2026/10/critical-fortisiem-flaw-gets-public.html) (The Hacker News)
- [PHP2Shell: Mass Exploitation Looms for Leaked Critical PHP Flaws](https://www.securityweek.com/php2shell-mass-exploitation-looms-for-leaked-critical-php-flaws/) (SecurityWeek)
- [PHP ships emergency patches for critical PHP2Shell flaws](https://www.bleepingcomputer.com/news/security/php-ships-emergency-patches-for-critical-php2shell-flaws/) (Bleeping Computer)

*The patch was ready. You just hadn't applied May's yet.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [Palo Alto GlobalProtect Bypass Is Now Driving Qilin Ransomware](/field-notes/2026/07/21/field-note/)
- [PHP2Shell Attacks Are Rooting Palo Alto Firewalls](/field-notes/2026/10/31/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*