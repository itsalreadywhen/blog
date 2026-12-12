---
layout: field_note
title: "PHP Ships Only Mitigations for an Unpatched RCE"
date: 2026-10-24
summary: "CISA confirms active exploitation of critical flaws in Collabora Online and Arista VeloCloud, while PHP ships only mitigations for an unpatched RCE."
description: "CISA confirms active exploitation of critical flaws in Collabora Online and Arista VeloCloud, while PHP ships only mitigations for an unpatched RCE."
---

## Today's Field Note
CISA added two critical bugs to KEV on confirmed in-the-wild exploitation: CVE-2026-110447 (CVSS 9.2) in Collabora Online's built-in CODE Server, and CVE-2026-114625 (CVSS 9.9), an unrelated flaw in Arista VeloCloud Orchestrator. Both are edge-adjacent, internet-facing systems that tend to live outside normal patch cycles, which is exactly why attackers like them. Meanwhile the PHP security team shipped mitigation guidance but no patch for a new RCE affecting non-default configurations, so the usual "just update" reflex does not apply here. KEV entries carry federal remediation deadlines, but the reason to move today is that exploitation is already happening, not the paperwork. Inventory first, because you cannot patch what you forgot you were running.

## Today's Action
- Patch Collabora Online CODE Server for CVE-2026-110447 immediately, or pull exposed instances off the public internet until you can.
- Update Arista VeloCloud Orchestrator to the fixed release and audit VCO access logs for signs of prior compromise.
- Review your PHP deployments for the non-default configurations flagged in the new RCE advisory and apply the PHP team's mitigations, since no patch exists yet.
- Cross-check both new KEV CVEs against your external attack surface scans and confirm nothing is sitting exposed and unpatched.
- Hunt backward on the above systems for post-exploitation artifacts as well as patching forward, assuming you were already in scope.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-114625**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-114625) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-114625)
- **CVE-2026-110447**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-110447) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-110447)

## Sources

The reporting this post draws on:

- [CISA Flags Two Actively Exploited Critical Flaws in Collabora Online and Arista VeloCloud](https://thehackernews.com/2026/10/cisa-flags-two-actively-exploited.html) (The Hacker News)
- [Attackers Exploit Third VeloCloud Orchestrator Zero-Day in Four Months](https://www.securityweek.com/attackers-exploit-third-velocloud-orchestrator-zero-day-in-four-months/) (SecurityWeek)
- [CISA Adds One Known Exploited Vulnerability to Catalog](https://www.cisa.gov/news-events/alerts/2026/10/23/cisa-adds-one-known-exploited-vulnerability-catalog-0) (CISA Advisories)

*The deadline on the KEV is for auditors. The attackers do not wait for it.*

## Related

- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)
- [Arista VeloCloud Hit by Its Third Zero-Day in Four Months](/field-notes/2026/10/23/field-note/)
- [Arista VeloCloud and Fastjson Max-Severity Flaws Under Attack](/field-notes/2026/07/28/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*