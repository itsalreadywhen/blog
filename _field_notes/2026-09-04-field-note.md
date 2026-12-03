---
layout: field_note
title: "Chrome V8 Zero-Day Exploited as WordPress RCEs Draw 440,000 Attempts"
date: 2026-09-04
summary: "Chrome V8 zero-day CVE-2026-85046 is under active exploitation while attackers hammer WordPress Elementor Pro and Super Forms RCE flaws with over 440,000 attempts."
description: "Chrome V8 zero-day CVE-2026-85046 is under active exploitation while attackers hammer WordPress Elementor Pro and Super Forms RCE flaws with over 440,000 attempts."
---

## Today's Field Note
Three things need patching before you clock out. Google shipped a fix for CVE-2026-85046, a type confusion bug in V8 already exploited in the wild, which means every unpatched Chrome and Chromium-derived browser in your fleet is a live entry point. Meanwhile Wordfence is watching over 440,000 exploit attempts against two WordPress plugins: CVE-2026-14894 (CVSS 9.8) in Super Forms and CVE-2026-32475 in Elementor Pro, the latter confirmed dropping webshells and running arbitrary commands. Separately, Coder's Cloudflare infrastructure was compromised to serve malicious Terraform modules with credential-stealing code, so if you pulled Coder modules recently, assume those creds are gone. None of this is theoretical. It is all being used right now.

## Today's Action
- Push Chrome/Chromium to 152.0.7977.82 or later across the fleet today, and force-restart browsers so the patch actually loads.
- Update Elementor Pro and Super Forms immediately; hunt for unexpected files in upload directories and web shells before you assume you patched in time.
- If you use Coder, rotate any credentials touched by Terraform runs and audit registry sources for unauthorized servers added via the Cloudflare compromise.
- Check WAF and web logs for the 440,000-plus exploit attempts pattern against WordPress endpoints; block and investigate hits.
- Pull Chrome telemetry to confirm real deployment; a policy push is not a patch.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-14894**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-14894) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-14894)
- **CVE-2026-32475**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-32475) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-32475)
- **CVE-2026-85046**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85046) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85046)

## Sources

The reporting this post draws on:

- [Over 440,000 Exploit Attempts Target Super Forms and Elementor Pro RCE Flaws](https://thehackernews.com/2026/09/over-440000-exploit-attempts-target.html) (The Hacker News)
- [Elementor Pro WordPress Plugin Vulnerability Exploited to Hack Sites](https://www.securityweek.com/elementor-pro-wordpress-plugin-vulnerability-exploited-to-hack-sites/) (SecurityWeek)
- [Critical Elementor Pro flaw exploited to take over WordPress sites](https://www.bleepingcomputer.com/news/security/critical-elementor-pro-flaw-exploited-to-take-over-wordpress-sites/) (Bleeping Computer)
- [Google Releases Chrome Update to Patch Actively Exploited V8 Zero-Day](https://thehackernews.com/2026/09/google-releases-chrome-update-to-patch.html) (The Hacker News)

*You patch tonight or you incident-respond next week. Same work, worse hours.*

## Related

- [Alleged IDScan Leak Dumps 153 Million Driver's License Scans](/2026/09/06/issue-012/)
- [CareCloud Exposes 3.75 Million Patients' Medical and Bank Data](/2026/08/23/issue-010/)
- [Atlassian's CVE-2026-21589 Hits Jira, Confluence and Bitbucket](/field-notes/2026/10/07/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*