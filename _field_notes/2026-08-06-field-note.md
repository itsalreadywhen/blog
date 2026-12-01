---
layout: field_note
title: "TeamCity Exploited and CISA Gives a 3-Day Deadline on Three KEV Flaws"
date: 2026-08-06
summary: "JetBrains TeamCity CVE-2026-63077 is under active exploitation, CISA added Langflow, N-central, and Apache Tomcat flaws to KEV with a 3-day fix deadline, and a Zbtlink router backdoor ships unauthenticated root shells."
description: "JetBrains TeamCity CVE-2026-63077 is under active exploitation, CISA added Langflow, N-central, and Apache Tomcat flaws to KEV with a 3-day fix deadline, and a Zbtlink router backdoor ships unauthenticated root shells."
---

## Today's Field Note
Three things demand attention before you close the laptop today. CISA confirms JetBrains TeamCity CVE-2026-63077 (CVSS 9.8, unauthenticated deserialization RCE) is being exploited in the wild, and TeamCity servers are CI/CD crown jewels that hand attackers your build pipeline and signing keys. Separately, CISA gave federal agencies a three-day deadline to fix actively exploited flaws in IBM Langflow, N-central, and Apache Tomcat, so those belong on your KEV triage list regardless of whether you wear a federal badge. And VulnCheck found a factory-shipped backdoor in at least 21 Zbtlink router firmware images spanning two years, beaconing to Chinese infrastructure and opening unauthenticated root shells, which is not a patch problem so much as a rip-and-replace one.

## Today's Action
- Patch on-prem JetBrains TeamCity to the fixed release now, and hunt for anomalous build agents, new admin tokens, and outbound connections from the server.
- Triage the new KEV entries: apply vendor fixes for IBM Langflow, N-central, and Apache Tomcat, or take exposed instances offline until you can.
- Inventory your edge for Zbtlink routers (including white-labeled OEM units) and pull anything you find from production paths.
- Treat CI/CD credentials as potentially exposed: rotate signing keys and API tokens on any TeamCity instance that was internet-facing.
- Block and alert on outbound beacons to the Zbtlink C2 infrastructure listed in VulnCheck's report while you plan replacements.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-63077**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-63077) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-63077)

## Sources

The reporting this post draws on:

- [CISA Flags TeamCity CVE-2026-63077 RCE Flaw Under Active Exploitation in the Wild](https://thehackernews.com/2026/08/cisa-flags-teamcity-cve-2026-63077-rce.html) (The Hacker News)
- [Hackers Start Exploiting Recent JetBrains TeamCity Vulnerability](https://www.securityweek.com/hackers-start-exploiting-recent-jetbrains-teamcity-vulnerability/) (SecurityWeek)
- [CISA warns of hackers exploiting Langflow, N-central, Apache Tomcat flaws](https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-exploiting-langflow-n-central-apache-tomcat-flaws/) (Bleeping Computer)
- [CISA Flags Langflow RCE, Tomcat, and N-central Flaws as Actively Exploited](https://thehackernews.com/2026/08/cisa-flags-langflow-rce-tomcat-and-n.html) (The Hacker News)

*The vulnerability was never the surprise. The uptime was.*

## Related

- [Arista VeloCloud and Fastjson Max-Severity Flaws Under Attack](/field-notes/2026/07/28/field-note/)
- [ChainDrop Worm Rips Through npm as CISA Flags Three Exploited Flaws](/field-notes/2026/08/05/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*