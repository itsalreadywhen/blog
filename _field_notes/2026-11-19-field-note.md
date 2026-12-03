---
layout: field_note
title: "nginx2root and Apache Roller Open Unauthenticated RCE Paths"
date: 2026-11-19
summary: "Multiple unauthenticated RCE paths went live at once (nginx2root, Apache Roller under active exploitation, Java4Shell probing), and Microsoft's own Agent Framework PyPI package was trojanized."
description: "Multiple unauthenticated RCE paths went live at once (nginx2root, Apache Roller under active exploitation, Java4Shell probing), and Microsoft's own Agent Framework PyPI package was trojanized."
---

## Today's Field Note

It's a bad day to run anything that listens. F5 shipped fixes for nginx2root (CVE-2026-123007), a decade-old HTTP/2 RCE in NGINX since 1.9.5, and PoCs are already public. Apache Roller's CVE-2026-129448 (CVSS 9.8, unauthenticated XML-RPC deserialization) is under active exploitation per the ASF, while Java4Shell exploitation attempts against OpenJDK are already showing up in GreyNoise, WatchTowr and Cloudflare telemetry. Separately, Microsoft's official Agent Framework package on PyPI was compromised with two trojanized versions built to lift cloud credentials from developer machines, so your build pipeline is now part of the attack surface too. None of these need a login, and the scanners do not care that you are busy.

## Today's Action

- Patch NGINX to 1.31.9 or 1.30.7 now (or disable HTTP/2 where you cannot), and treat any internet-facing NGINX with HTTP/2 as a priority given public PoCs for CVE-2026-123007.
- Take Apache Roller's XML-RPC endpoint offline or block it, then patch CVE-2026-129448 immediately; it is being exploited right now.
- Audit recent pip installs for the compromised Microsoft Agent Framework versions, pin to known-good releases, and rotate any cloud credentials that touched affected developer or CI hosts.
- Hunt for Java4Shell probing against OpenJDK runtimes using GreyNoise and WatchTowr indicators, and apply vendor advisories from Cisco, Elastic, Red Hat and Siemens as they land.
- Pull the four new CISA KEV entries (Synology DSM, LiteLLM, Apache Axis, REDCap) and confirm none are exposed on your perimeter.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-123007**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-123007) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-123007)
- **CVE-2026-129448**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-129448) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-129448)

## Sources

The reporting this post draws on:

- [10-Year-Old NGINX HTTP/2 Flaw Lets Unauthenticated Attackers Execute Code on Servers](https://thehackernews.com/2026/11/10-year-old-nginx-http2-flaw-lets.html) (The Hacker News)
- [Critical Apache Roller RCE Flaw Under Active Exploitation, No Authentication Required](https://thehackernews.com/2026/11/critical-apache-roller-rce-flaw-under.html) (The Hacker News)
- [Critical Apache Roller, Axis Vulnerabilities Exploited in Attacks](https://www.securityweek.com/critical-apache-roller-axis-vulnerabilities-exploited-in-attacks/) (SecurityWeek)
- [Attackers Compromise Microsoft's Agent Framework PyPI Package to Steal Cloud Credentials](https://thehackernews.com/2026/11/attackers-compromise-microsofts-agent.html) (The Hacker News)

*Everything's unauthenticated until proven otherwise. Patch accordingly.*

## Related

- [The FBI's National Crime Database Was Reportedly Hacked](/2026/11/22/issue-022/)
- [Ransomware Hits Unpatched Synology NAS as Siemens IoT2050 Is Exploited](/field-notes/2026/11/03/field-note/)
- [Microsoft's Agent Framework PyPI Package Poisoned to Steal Cloud Creds](/field-notes/2026/11/18/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*