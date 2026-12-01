---
layout: field_note
title: "1Password Confirms a GitHub-Based Backend Breach"
date: 2026-11-26
summary: "Drupal, Palo Alto PAN-OS, and GeoServer are all under active exploitation right now, and 1Password confirmed a GitHub-based backend breach."
description: "Drupal, Palo Alto PAN-OS, and GeoServer are all under active exploitation right now, and 1Password confirmed a GitHub-based backend breach."
---

## Today's Field Note
Three live fires today. Drupal's earlier Fail2Install patch (CVE-2026-132165) left a gap, and the follow-up CVE-2026-136716 is already being exploited for site takeover, so if you patched once you are likely still exposed. Palo Alto is warning that attackers are chaining PHP2Shell and Fragnesia against PAN-OS boxes with internet-facing management interfaces, which is the oldest mistake in the book and still working. Two GeoServer flaws are being probed for unauthenticated RCE when chained. Separately, 1Password confirmed an attacker used a compromised employee GitHub account to push malicious code to backend services and exfiltrate customer records. Vaults were reportedly untouched, but source code and customer data walking out via a developer account is the supply chain story that keeps repeating.

## Today's Action
- Apply Drupal's latest core update for CVE-2026-136716 even if you already deployed the Fail2Install fix, then check logs for signs of takeover.
- Pull PAN-OS management interfaces off the public internet immediately and hunt for PHP2Shell and Fragnesia chaining indicators.
- Patch or isolate internet-facing GeoServer instances and review access logs for RCE probing.
- Audit GitHub for employee accounts with write access to production or CI pipelines, enforce [phishing-resistant MFA](/rtfm/2026/06/30/mfa-fatigue-and-push-bombing/), and review recent commits to backend repos.
- Cross-reference the new CISA KEV additions (Mitel MiCollab, Juniper, Vates, Danfoss) against your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/) and prioritize the exposed ones.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-132165**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-132165) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-132165)
- **CVE-2026-136716**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136716) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136716)

## Sources

The reporting this post draws on:

- [Hackers Exploit 10 Vulnerabilities Across Mitel, Juniper, Vates, and Danfoss Products](https://thehackernews.com/2026/11/hackers-exploit-10-vulnerabilities.html) (The Hacker News)
- [Drupal Fail2Install Exploit Details Emerge as Critical RCE Flaw Faces Active Exploitation](https://thehackernews.com/2026/11/drupal-fail2install-exploit-details.html) (The Hacker News)
- [Palo Alto Networks warns of Fragnesia flaw exploited in PAN-OS attacks](https://www.bleepingcomputer.com/news/security/palo-alto-networks-warns-of-fragnesia-flaw-exploited-in-pan-os-attacks/) (Bleeping Computer)
- [Drupal Warns of New Highly Critical Site Takeover Vulnerability Under Active Exploitation](https://thehackernews.com/2026/11/drupal-warns-of-new-highly-critical.html) (The Hacker News)

*Patch the patch. It's already when.*

## Related

- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)
- [Drupal RCE Lands in KEV With a Three-Day Patch Deadline](/field-notes/2026/11/25/field-note/)
- [PHP2Shell Attacks Are Rooting Palo Alto Firewalls](/field-notes/2026/10/31/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*