---
layout: field_note
title: "Exchange Server SE zero-day CVE-2026-145693 Under Active Attack"
date: 2026-12-08
summary: "An unpatched Microsoft Exchange Server SE flaw (CVE-2026-145693) is being exploited to hijack OWA sessions, and HashiCorp says to pause automated Terraform and Vault upgrades after attackers hijacked its CI bot accounts."
description: "An unpatched Microsoft Exchange Server SE flaw (CVE-2026-145693) is being exploited to hijack OWA sessions, and HashiCorp says to pause automated Terraform and Vault upgrades after attackers hijacked its CI bot accounts."
---

## Today's Field Note
CISA added CVE-2026-145693 (CVSS 9.3) to KEV on Monday. It is a spoofing flaw in on-premises Exchange Server SE, and unauthenticated attackers are already using it to hijack Outlook Web Access sessions. There is no patch yet, and federal agencies have until Thursday to mitigate. Attackers also took over two HashiCorp bot accounts and ran credential-stealing workflows across 12 repositories, including Vault and major Terraform providers. Release-signing credentials were likely stolen, so automated HashiCorp updates deserve suspicion until HashiCorp says otherwise.

## Today's Action
- **Exchange:** Find every on-prem Exchange SE server with internet-facing OWA. Microsoft has released no fixed build. Confirm the Exchange Emergency Mitigation Service (EEMS) applied its automatic mitigation. Where EEMS is unavailable or servers are air-gapped, apply it with the latest Exchange On-premises Mitigation Tool (EOMT) from an elevated Exchange Management Shell. It does not protect OWA in Internet Explorer or Edge IE mode. Exchange 2016 and 2019 are vulnerable and will get no patches. Limit OWA's internet exposure where possible.
- **OWA hunting:** Review OWA and IIS logs for session reuse from unfamiliar IPs or user agents and mailbox access with no matching sign-in. Revoke suspicious sessions.
- **HashiCorp:** Pause automated upgrades of Terraform, providers, Vault and other HashiCorp products, as HashiCorp advises. Pin providers with lock files at versions you already run, download only from official channels such as the Terraform Registry, and review activity logs.
- **Supply chain:** HashiCorp has named no clean or fixed versions. Treat binaries or providers pulled since late last week as suspect, and hold new releases until HashiCorp confirms it rotated the signing credentials.
- **Your own CI:** Audit permissions on your own bot and automation accounts. HashiCorp's attackers came in through exactly that kind of account.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-145693**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-145693) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-145693)

## Sources

The reporting this post draws on:

- [CISA orders feds to mitigate exploited Exchange flaw by Thursday](https://www.bleepingcomputer.com/news/security/cisa-orders-feds-to-mitigate-exploited-exchange-flaw-by-thursday/) (Bleeping Computer)
- [HashiCorp Urges Users to Pause Automated Terraform and Vault Upgrades After CI Attack](https://thehackernews.com/2026/12/hashicorp-urges-users-to-pause.html) (The Hacker News)
- [CISA Warns of Critical Microsoft Exchange Flaw Hackers Are Exploiting to Target Email Accounts](https://thehackernews.com/2026/12/cisa-warns-of-critical-microsoft.html) (The Hacker News)
- [HashiCorp GitHub breach exposes keys used to publish software](https://www.bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software/) (Bleeping Computer)
- [Attackers Exploit Critical Microsoft Exchange Zero-Day Flaw](https://www.darkreading.com/vulnerabilities-threats/attackers-critical-microsoft-exchange-zero-day) (Dark Reading)

*The update channel was supposed to be the safe part.*

## Related

- [Exchange OWA zero-day CVE-2026-145693 Exploited with No Patch Yet](/field-notes/2026/12/07/field-note/)
- [Microsoft Ships an Exploited Outlook Zero-Day in a Record Patch Drop](/field-notes/2026/11/11/field-note/)
- [PHP2Shell, LiteLLM and a Third VeloCloud Zero-Day: The Week in Field Notes](/2026/10/25/issue-018/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*