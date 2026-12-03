---
layout: field_note
title: "Brotli Bug Forces Emergency Patches Across PHP, Node.js and .NET"
date: 2026-10-27
summary: "CISA confirms active exploitation of two critical PHP2Shell RCE flaws while a related Brotli bug (HTTP2Shell/Broccoli2Shell) forces emergency patches across PHP, Node.js, and .NET."
description: "CISA confirms active exploitation of two critical PHP2Shell RCE flaws while a related Brotli bug (HTTP2Shell/Broccoli2Shell) forces emergency patches across PHP, Node.js, and .NET."
---

## Today's Field Note
CISA put both PHP2Shell flaws (CVE-2026-109618 and its sibling, each CVSS 9.2) on the KEV list, which means unauthenticated RCE is no longer theoretical, it is happening. Siemens, Schneider Electric, and ABB have already confirmed affected products, so this bleeds straight into OT where patching is slow and attackers know it. Running parallel to this is a Brotli decoder bug (CVE-2026-111497, variously branded HTTP2Shell, Broccoli2Shell, and Node2Shell) that has triggered emergency fixes across PHP for Windows, Node.js, and .NET. The same compression library landing in three ecosystems at once means your exposure is wider than your inventory probably shows. Federal agencies have a Thursday deadline on PHP2Shell; treat that as your own.

## Today's Action
- Patch PHP2Shell (CVE-2026-109618 and sibling) on all internet-facing PHP deployments now, ahead of CISA's Thursday deadline, and check vendor advisories from Siemens, Schneider, and ABB for embedded instances.
- Apply the Brotli fixes (CVE-2026-111497) across PHP 8.2 to 8.5 Windows builds, Node.js, and .NET runtimes; rebuild containers that bundle these.
- Hunt for exploitation of PHP2Shell: review web server logs for anomalous requests and OOM crashes on affected endpoints before you assume you patched in time.
- Audit where Brotli decompression is reachable, particularly cURL with automatic HTTP response decompression enabled, and confirm defaults have not been overridden.
- Inventory OT and industrial systems for bundled PHP; assume anything you cannot patch today needs network isolation.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-109618**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-109618) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-109618)
- **CVE-2026-111497**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-111497) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-111497)

## Sources

The reporting this post draws on:

- [PHP Issues Second Windows Security Update in Five Days to Fix Brotli Code Execution Flaw](https://thehackernews.com/2026/10/php-issues-second-windows-security.html) (The Hacker News)
- [Adobe Commerce PolyShell Attacks Breach Hundreds of Stores as Brotli Exploit Traffic Emerges](https://thehackernews.com/2026/10/adobe-commerce-polyshell-attacks-breach.html) (The Hacker News)
- [CISA Confirms Active Exploitation of Two PHP2Shell Flaws Enabling Remote Code Execution](https://thehackernews.com/2026/10/cisa-confirms-active-exploitation-of.html) (The Hacker News)
- [PHP2Shell security flaws now sucessfully exploited in the wild](https://www.bleepingcomputer.com/news/security/php2shell-security-flaws-now-sucessfully-exploited-in-the-wild/) (Bleeping Computer)

*You can't patch what you forgot you shipped.*

## Related

- [Tailscale Patches Wormable Root-Access SSH Flaws](/field-notes/2026/10/28/field-note/)
- [Gunra Ransomware Chains Fortinet and Schneider Bugs Against Infrastructure](/field-notes/2026/08/11/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*