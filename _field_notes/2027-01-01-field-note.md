---
layout: field_note
title: "Foxit Admin Console Customers Should Revoke Entra App Secrets"
date: 2027-01-01
summary: "Revoke Foxit Admin Console Entra secrets, patch or WAF-block self-hosted HaloPSA before CISA's January 3 deadline, and rotate secrets exposed by Nuclei Templates v10.5.6."
description: "Revoke Foxit Admin Console Entra secrets, patch or WAF-block self-hosted HaloPSA before CISA's January 3 deadline, and rotate secrets exposed by Nuclei Templates v10.5.6."
---

## Today's Field Note
Foxit says attackers used a cross-tenant authorization flaw in its Admin Console to access customer integration settings and credentials. Huntress said one IP signed in with client secrets to Foxit apps in 100 tenants on December 31. Foxit's hotfix does not revoke existing credentials, and as of January 1 it was still investigating which customers were affected. Don't wait to hear from Foxit.

## Today's Action
- **Foxit Admin Console:** Check Entra sign-ins from 149.88.98[.]71. Revoke Foxit's SSO/directory sync secret and older unused ones (this stops sync, not SSO), add none for now, preserve sign-in and audit logs, and review the app's permissions and December 31 logs for new credentials or permission changes. ([full story](/wire/2027/01/01/1240-foxit-tells-admin-console-customers-to-revoke-microsoft-entr/))
- **HaloPSA (self-hosted):** Changed since our December 29 note. CISA lists no-login CVE-2026-160777 as exploited (federal deadline January 3), not CVE-2026-160778. Upgrade to 2.250.115 (beta 2.264.9). Until then, WAF-block POST /api/tickets and /api/kbarticle/vote in any letter case, with no route around it, or go offline. The block also halts API intake, including alert integrations. Patched or not, hunt for rogue API apps, password resets and web-root files. ([full story](/wire/2026/12/31/2043-halopsa-no-login-flaw-exploited-in-attacks-cisa-says/))
- **ProjectDiscovery Nuclei Templates:** If you run v10.5.6 or synced main between 04:30 and 06:55 UTC on January 1, delete code/probes/ and run with -duc. Rotate secrets from hosts that ran Nuclei with -code, and from nuclei-action@v3 (05:57 to about 06:49) or actions@v1 setup/go and goreleaser (04:30 to 05:17) runs in those windows. Then delete those logs and pin nuclei-action to a SHA. The signing key leaked, so run -code only on reviewed templates; Cloud customers: treat scan-result secrets as exposed. ([full story](/wire/2027/01/01/1240-projectdiscovery-s-nuclei-templates-v10-5-6-shipped-a-creden/))
- **glibc (Linux):** Exploit code is public for CVE-2026-136270, which can let a local user gain root via setuid programs such as su. Update glibc: Debian 12 and 13, Ubuntu 22.04, 24.04, 26.04 and 26.10, and RHEL 8 through 10 have fixes. Ubuntu 16.04, 18.04 and 20.04 and RHEL 6 and 7 were listed affected December 30. ([full story](/wire/2026/12/31/1338-glibc-flaw-that-can-give-local-users-root-gets-public-exploi/))
- **ZeroTier:** Attackers may have reached hosted controller keys, though ZeroTier cannot confirm access. Recreate networks made before December 25 and migrate all devices, reset and re-enroll MFA, then audit accounts for unknown devices, administrators or network setting changes. ([full story](/wire/2026/12/31/1625-zerotier-tells-users-to-recreate-networks-after-breach/))
- **Finance teams paying through CSE-run Italian banks:** Arrange payments another way until online services return. La Repubblica reported that CSE planned to suspend them until January 4. ([full story](/wire/2027/01/01/0345-european-banks-curb-online-services-as-cyber-incidents-mount/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Friday, January 1:** Validator Nu.Validator (CVE-2026-161211), Acronis Backup (2 flaws), CAREL boss Supervisors (CVE-2026-149358), pluginsGLPI GenericObject (CVE-2026-52728), GLPI Project / Teclib GLPI (CVE-2020-15175)
- **Saturday, January 2:** PaperCut MF (CVE-2026-160619), Broadcom VMware vCenter (CVE-2026-149566), Trellix HX Console (3 flaws), PaperCut NG/MF (CVE-2026-94182)
- **Sunday, January 3:** Halo Service Solutions HaloPSA (CVE-2026-160777)

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-136270**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-136270) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-136270)
- **CVE-2026-160777**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-160777) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-160777)
- **CVE-2026-160778**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-160778) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-160778)

## Sources

The reporting this post draws on:

- [Advisory](https://status.haloservicesolutions.com/pages/incident/63ef45da7ee94905308a1a4a/6b318584f2a4d403d2308306) (status.haloservicesolutions.com)
- [Foxit Confirms Admin Console Breach, Urges Microsoft Entra Users to Revoke App Secrets](https://thehackernews.com/2027/01/foxit-confirms-admin-console-breach.html) (The Hacker News)
- [ProjectDiscovery Supply Chain Incident: What Nuclei Templates v10.5.6 and nuclei-action@v3 Exposed](https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates) (safedep.io)
- [ZeroTier Discloses Breach Linked to Suspected Zero-Day, Urges Users to Recreate Networks](https://thehackernews.com/2026/12/zerotier-discloses-breach-linked-to.html) (The Hacker News)
- [European banks shut off online services as cyberattacks surge](https://therecord.media/european-banks-shut-online-services-amid-ai-fears) (The Record)
- [CISA Adds One Known Exploited Vulnerability to Catalog](https://www.cisa.gov/news-events/alerts/2026/12/31/cisa-adds-one-known-exploited-vulnerability-catalog) (CISA Advisories)
- [ProjectDiscovery’s Own AI Agents Push Credential-Stealing Code Into Nuclei Templates](https://thehackernews.com/2027/01/projectdiscoverys-own-ai-agents-push.html) (The Hacker News)
- [ZeroTier confirms data breach, urges users to recreate their networks](https://cyberinsider.com/zerotier-data-breach-network-security/) (cyberinsider.com)

*New year, old credentials. Rotate them.*

## Related

- [Exploited Trellix HX Console Flaws Need Patching and a Hunt](/field-notes/2026/12/31/field-note/)
- [Update iPhones to iOS 27.3.1 as P7 Stealer Hides Servers in Logos](/field-notes/2026/12/30/field-note/)
- [Storm-3429 Added Its Own Secrets to Entra Apps After Ivanti Theft](/2026/12/27/issue-027/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*