---
layout: field_note
title: "CVSS 10 GitLab File-Read Bug Probed Within Hours of Disclosure"
date: 2026-09-12
summary: "A CVSS 10 GitLab file-read flaw (CVE-2026-85706) is under active probing within hours of disclosure, JFrog Artifactory flaws are being chained to drop a Rust backdoor, and ShinyHunters is phishing M365 accounts under a passkey theme."
description: "A CVSS 10 GitLab file-read flaw (CVE-2026-85706) is under active probing within hours of disclosure, JFrog Artifactory flaws are being chained to drop a Rust backdoor, and ShinyHunters is phishing M365 accounts under a passkey theme."
---

## Today's Field Note
Two supply-chain-adjacent bugs are worth your morning. GitLab's CVE-2026-85706 (CVSS 10.0) is an unauthenticated path traversal in the repository commits API that lets attackers read arbitrary files off the server, and in-the-wild probing started within hours of disclosure. Separately, JFrog Artifactory flaws are being chained to bypass auth, escalate to admin, and deploy a Rust backdoor on self-hosted instances, so this is confirmed exploitation, not theory. On the identity side, ShinyHunters, Helix, and other extortion crews are running passkey and SSO-themed social engineering to loot Microsoft 365 data, which means your MFA rollout messaging is now the lure. Patch the two servers, then go read your M365 sign-in logs.

## Today's Action
- Patch GitLab now for CVE-2026-85706 (CVSS 10.0); if you cannot patch self-hosted immediately, restrict access to the commits API and hunt for file-read attempts against sensitive paths (secrets, tokens, config).
- Update self-hosted JFrog Artifactory to the fixed releases and hunt for unexpected admin accounts and Rust binaries or unfamiliar processes on the host.
- Review Microsoft 365 sign-in and consent logs for passkey/SSO-themed phishing landing pages, unusual OAuth grants, and mailbox exfil rules tied to ShinyHunters activity.
- Warn help desk and staff that "register your passkey" and "SSO update" prompts are the current lure; verify any such request out of band.
- Rotate any secrets or credentials that lived in files readable via the GitLab or Artifactory hosts if you find evidence of access.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-85706**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-85706) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-85706)

## Sources

The reporting this post draws on:

- [GitLab CVSS 10 File-Read Flaw Draws In-the-Wild Probes After Disclosure](https://thehackernews.com/2026/09/gitlab-cvss-10-file-read-flaw-draws-in.html) (The Hacker News)
- [GitLab urges users to patch max severity path traversal flaw](https://www.bleepingcomputer.com/news/security/gitlab-urges-users-to-patch-max-severity-path-traversal-flaw/) (Bleeping Computer)
- [Attackers Chain JFrog Artifactory Flaws to Gain Admin Control and Plant Backdoors](https://thehackernews.com/2026/09/attackers-chain-jfrog-artifactory-flaws.html) (The Hacker News)

*Patch the tens, then check who already walked in.*

## Related

- [Hundreds of AI Agents Broke Into 440 PaperCut Servers in One Campaign](/2026/09/13/issue-013/)
- [4EverAble2Shell Exploited Within Hours of Its PoC Release](/field-notes/2026/11/13/field-note/)
- [Application Security Basics: Input Validation Still Matters](/rtfm/2026/09/09/application-security-basics-input-validation-still-matters/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*