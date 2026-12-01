---
layout: field_note
title: "ChainDrop Worm Rips Through npm as CISA Flags Three Exploited Flaws"
date: 2026-08-05
summary: "CISA confirms active exploitation of Langflow, Tomcat, and N-central flaws while the self-propagating ChainDrop worm rips through npm and CVE-2026-59774 hands unauthenticated file reads on Gitea."
description: "CISA confirms active exploitation of Langflow, Tomcat, and N-central flaws while the self-propagating ChainDrop worm rips through npm and CVE-2026-59774 hands unauthenticated file reads on Gitea."
---

## Today's Field Note

Three fires worth your attention today. CISA added CVE-2026-9198 (Langflow, unauthenticated RCE, CVSS 9.8), a Tomcat EncryptInterceptor bypass, and an N-central auth bypass to the KEV catalog with confirmed in-the-wild exploitation, so the federal deadline is your deadline. Meanwhile the ChainDrop worm has self-propagated through more than 1,300 npm packages (2 billion monthly downloads combined) using stolen npm and GitHub credentials to spread on its own, which means yesterday's clean build is not today's clean build. And CVE-2026-59774 lets an unauthenticated attacker read any file the Gitea service account can touch in versions 1.22.1 through 1.27.0, with a crafted Org-mode file in a public repo as the only ammunition needed. None of these are theoretical.

## Today's Action

- Patch Langflow, Apache Tomcat, and N-central now per the KEV entries (CVE-2026-9198 and companions); if you cannot, pull them off the internet today.
- Upgrade Gitea to 1.27.1 immediately and audit service account file permissions to limit blast radius from CVE-2026-59774.
- Freeze npm installs, pin lockfiles, and rebuild from a known-good state; scan your dependency tree for ChainDrop indicators before any new deploy.
- Rotate npm and GitHub tokens and enforce 2FA on those accounts, since ChainDrop spreads on stolen credentials, not a single package.
- Confirm Langflow and N-central are not exposed to the public internet, and hunt for post-exploitation activity going back at least a week.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-59774**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-59774) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-59774)
- **CVE-2026-9198**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-9198) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-9198)

## Sources

The reporting this post draws on:

- [Critical Gitea Flaw Let Unauthenticated Attackers Read Server Files via Org-Mode Markup](https://thehackernews.com/2026/08/critical-gitea-flaw-let-unauthenticated.html) (The Hacker News)
- [CISA Flags Langflow RCE, Tomcat, and N-central Flaws as Actively Exploited](https://thehackernews.com/2026/08/cisa-flags-langflow-rce-tomcat-and-n.html) (The Hacker News)
- [CISA warns of hackers exploiting Langflow, N-central, Apache Tomcat flaws](https://www.bleepingcomputer.com/news/security/cisa-warns-of-hackers-exploiting-langflow-n-central-apache-tomcat-flaws/) (Bleeping Computer)
- [CISA Warns of Exploited Langflow, N-central, and Tomcat Vulnerabilities](https://www.securityweek.com/cisa-warns-of-exploited-langflow-n-central-and-tomcat-vulnerabilities/) (SecurityWeek)

*Patch fast or explain slow. Pick one.*

## Related

- [TeamCity Exploited and CISA Gives a 3-Day Deadline on Three KEV Flaws](/field-notes/2026/08/06/field-note/)
- [Metabase's CVSS 10.0 Zero-Day Leads a Week of Max-Severity Patches](/2026/08/09/issue-008/)
- [CISA Flags Seven Exploited Flaws, Led by a 10.0 SonicWall Zero-Day](/field-notes/2026/09/03/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*