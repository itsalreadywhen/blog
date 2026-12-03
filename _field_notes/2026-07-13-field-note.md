---
layout: field_note
title: "Two Max-Severity Joomla Extension Zero-Days Land in CISA KEV"
date: 2026-07-13
summary: "CISA adds two max-severity Joomla extension flaws (CVE-2026-48939 and iCagenda) to KEV after zero-day exploitation, while Progress tells ShareFile customers to shut down servers over a credible threat."
description: "CISA adds two max-severity Joomla extension flaws (CVE-2026-48939 and iCagenda) to KEV after zero-day exploitation, while Progress tells ShareFile customers to shut down servers over a credible threat."
---

## Today's Field Note
Two Joomla extension flaws, iCagenda and Balbooa Forms, are on CISA's KEV as of today, both CVSS 10.0, both exploited as zero-days for remote code execution (CVE-2026-48939 among them). These are unauthenticated RCE bugs in third-party extensions, which means the vulnerable surface is exactly the sort of thing that never made it into your [asset inventory](/rtfm/2026/09/02/asset-inventory-you-can-t-protect-what-you-don-t-know-you-have/). Separately, Progress is telling ShareFile customers to manually power off their Storage Zone Controllers over a "credible threat," which is the kind of guidance vendors only issue when they already know something bad is in flight. Neither of these waits for your patch window.

## Today's Action
- Inventory every Joomla install for the iCagenda and Balbooa Forms extensions, then patch or remove them immediately; treat unpatched instances as already-touched.
- Pull web and application logs for those extensions and hunt for anomalous POSTs and unexpected file writes since exploitation predates the KEV listing.
- Follow Progress guidance and shut down ShareFile Storage Zone Controllers now if you run them, pending their investigation; do not wait for a formal patch.
- Review the Lexfo Evilginx findings and check M365 sign-in logs for adversary-in-the-middle session token theft against your tenant.
- Confirm your externally facing routers are patched and hardened per the joint US-and-allies advisory on Russian state targeting of misconfigured edge devices.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-48939**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-48939) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-48939)

## Sources

The reporting this post draws on:

- [iCagenda and Balbooa Forms Joomla Flaws Reportedly Exploited as Zero-Days](https://thehackernews.com/2026/07/icagenda-and-balbooa-forms-joomla-flaws.html) (The Hacker News)
- [Progress confirms ShareFile zero-day flaw behind Storage Zone shutdown](https://www.bleepingcomputer.com/news/security/progress-confirms-sharefile-zero-day-flaw-behind-storage-zone-shutdown/) (Bleeping Computer)

*Your inventory is a lie by omission; the attackers already read the appendix.*

## Related

- [Joomla Plugins Exploited as ShinyHunters Abuses Salesforce OAuth](/field-notes/2026/07/14/field-note/)
- [Progress Tells ShareFile Admins to Power Off Storage Zone Controllers](/field-notes/2026/07/11/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
