---
layout: field_note
title: "PingAM Remediation Published; ServiceNow Sandbox Escape Exploited"
date: 2026-12-20
summary: "Apply Ping Identity's PingAM remediation and finish Barracuda ESG and Drupal patching by today's federal deadline, and patch self-hosted ServiceNow against an exploited sandbox escape."
description: "Apply Ping Identity's PingAM remediation and finish Barracuda ESG and Drupal patching by today's federal deadline, and patch self-hosted ServiceNow against an exploited sandbox escape."
last_modified_at: 2026-12-20 18:16:44 +00:00
---

*Correction, December 20: This note first said that blocking untrusted HTTPS access to Oracle XML Database would hold off CVE-2026-127507 until patching. Attackers can reach XML DB through the ordinary database listener, so until you patch, allow only trusted clients to reach the database host on any port, which is only a partial stopgap.*

## Today's Field Note
Ping Identity has published remediation guidance for PingAM CVE-2026-133146, which attackers are using to register accounts that mimic reserved identities and gain temporary elevated access. Yesterday's note had no confirmed fix. Its federal deadline is today, as are those for the Barracuda ESG and Drupal JSON:API flaws, so close those out first. ServiceNow also confirms limited exploitation of a no-login sandbox escape in its AI Platform. Hosted instances are already updated; self-hosted customers must apply it.

## Today's Action
- **Self-hosted PingAM (8.1.1 and earlier):** Apply the remediation in Ping's advisory SECADV202609 (login required), plus PingIDM fixes where used. Until then, turn off self-service registration in the top-level realm. Either way, review and disable unexplained accounts imitating reserved names. ([full story](/wire/2026/12/19/1927-ping-identity-pingam-registration-flaw-exploited-for-elevate/))
- **Barracuda ESG:** Confirm patch BNSF-40690 is on 9.4.x, 9.3.x and 9.2.x; apply it manually if missing. Appliances on 9.1.x or earlier get no patch and must move to 9.4.0.033, possibly in several updates. Restrict the web interface to trusted networks. Export off-appliance logs before any firmware upgrade starts, and search them for Barracuda's six advisory IPs across your full retention. Patching won't remove attacker files; check for compromise. ([full story](/wire/2026/12/19/1927-barracuda-esg-command-injection-flaw-exploited-for-root-acce/))
- **Drupal:** Fixed releases are now 12.0.1, 11.5.1, 11.4.15 and 10.6.24. Sites on 11.3.x and below, 8 or 9 must upgrade to a supported branch. Until then, uninstall JSON:API. ([full story](/wire/2026/12/19/1927-drupal-core-json-api-flaw-can-expose-restricted-data-without/))
- **ServiceNow (self-hosted and partners):** Apply the fixed build listed in ServiceNow's December 2026 advisory. The update fixes three no-login flaws, including the exploited sandbox escape. ([full story](/wire/2026/12/20/0422-servicenow-says-ai-platform-sandbox-escape-was-exploited-bef/))
- **Oracle Database:** Patch CVE-2026-127507 (affects 19.3-19.32, 21.3-21.24, 23.4.0-23.26.3) per Oracle's December 2026 advisory. Until patched, allow only trusted clients to reach the database host on any port, a partial stopgap Oracle warns may break some applications. ([full story](/wire/2026/12/20/1037-oracle-patches-database-xml-db-flaw-allowing-code-execution/))
- **Developers:** Warn them about GitHub bug-report replies, including on Codex and Claude Code, that offer "fixes" requiring a pasted PowerShell command. Treat any machine that ran one as compromised and rotate its credentials and tokens from a clean device. ([full story](/wire/2026/12/19/1606-attackers-reply-to-github-bug-reports-with-malware-laden-fak/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Sunday, December 20:** Drupal Core (CVE-2026-154269), Barracuda Networks Email Security Gateway (ESG) (CVE-2026-151754), Ping Identity PingAM (CVE-2026-133146)
- **Monday, December 21:** Mitel MiCollab (7 flaws), Mitel MiCollab and MiVoice (CVE-2026-146868)
- **Wednesday, December 23:** F5 AI Guardrails and Red Team (CVE-2026-144435), Meta Platforms WhatsApp (CVE-2026-23871)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-127507**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-127507) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-127507)
- **CVE-2026-133146**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-133146) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-133146)

## Sources

The reporting this post draws on:

- [Unauthenticated Command Injection Vulnerability in Barracuda Email Security Gateway (ESG): Updates Available | Barracuda Networks](https://trust.barracuda.com/security/cve-2026-151754) (trust.barracuda.com)
- [Drupal core security advisory SA-CORE-2026-020](https://www.drupal.org/sa-core-2026-020) (Drupal)
- [Critical Privilege Escalation Vulnerability in Ping Identity PingAM Under Active Exploitation](https://labs.beazley.security/advisories/BSL-A1270) (Beazley Security)
- [ServiceNow security advisory (AV26-1285)](https://cyber.gc.ca/en/alerts-advisories/servicenow-security-advisory-av26-1285) (Canadian Centre for Cyber Security)
- [Oracle Critical Security Patch Update Advisory - December 2026](https://www.oracle.com/security-alerts/cspudec2026.html) (oracle.com)
- [GitHub 'fixes' in OpenAI Codex, Claude Code bug reports push malware](https://www.bleepingcomputer.com/news/security/github-fixes-in-openai-codex-claude-code-bug-reports-push-malware/) (Bleeping Computer)
- [Barracuda Warns of Third Exploited ESG Vulnerability Since November](https://www.securityweek.com/barracuda-warns-of-third-exploited-esg-vulnerability-since-november/) (securityweek.com)
- [Critical ServiceNow AI Platform Bug Exploited in Attacks Allows Unauthenticated Code Execution](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html) (The Hacker News)

*Remediation behind a login is still remediation. Log in.*

## Related

- [Barracuda ESG Bug Exploited for Root Access, Third Since November](/field-notes/2026/12/18/field-note/)
- [Mitel Confirms Eight MiCollab and MiVoice Flaws Exploited in Attacks](/field-notes/2026/12/19/field-note/)
- [NemesIIS Hit Over 3,200 Servers; Patching Alone May Not Be Enough](/2026/12/13/issue-025/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*