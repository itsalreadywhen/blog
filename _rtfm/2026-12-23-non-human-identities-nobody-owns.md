---
layout: rtfm
title: "Non-Human Identities Nobody Owns"
date: 2026-12-23
summary: "Service accounts, API keys and bot tokens outnumber the humans in many environments, and while the OWASP Non-Human Identities Top 10 names the risks, this piece explains why their access goes unreviewed and how to start."
description: "Service accounts, API keys and bot tokens outnumber the humans in many environments, and while the OWASP Non-Human Identities Top 10 names the risks, this piece explains why their access goes unreviewed and how to start."
framework: "OWASP Non-Human Identities Top 10"
framework_url: "https://owasp.org/www-project-non-human-identities-top-10/"
---

Every organization runs quarterly access reviews for people. A manager gets a spreadsheet, clicks "approve" on forty rows without reading them, and compliance is satisfied. Meanwhile the CI pipeline's deploy key, the monitoring agent's cloud credentials, the Slack bot that someone in marketing installed during a hackathon, and the service account with domain admin "temporarily" granted during a migration are never reviewed. Those identities have no manager, no HR record, no termination date, and in many environments they far outnumber the employees. They never go on holiday, and nobody notices when someone else starts using them.

## The Standard

The OWASP Non-Human Identities Top 10 is the clearest attempt so far to describe this problem as a category of its own instead of a footnote to IAM. It defines non-human identities (NHIs) broadly: service accounts, API keys, OAuth tokens, workload identities, cloud roles, machine certificates, bot accounts, and any other credential that a piece of software uses to authenticate to another piece of software.

The list describes ten risks. In plain language they are:

- **Improper offboarding.** NHIs outlive the projects, people and vendors that created them, and nobody deactivates them.
- **Secret leakage.** Credentials end up in source code, config files, container images, CI logs, tickets and chat.
- **Vulnerable third-party NHIs.** Integrations, IDE extensions and SaaS apps hold your credentials or OAuth grants, so their compromise becomes yours.
- **Insecure authentication.** Workloads use deprecated or weak mechanisms (static keys, implicit OAuth flows, basic auth) where stronger options exist.
- **Overprivileged NHIs.** Machine identities get broad permissions because scoping them properly was annoying.
- **Insecure cloud deployment configurations.** CI/CD systems authenticate to cloud providers with static secrets, or with federated trust that is configured too loosely.
- **Long-lived secrets.** Keys and tokens have no expiry or are never rotated.
- **Environment isolation failures.** The same identity or credential spans development, test and production.
- **NHI reuse.** One identity is shared across many workloads, so you cannot scope it, attribute its activity, or revoke it without breaking everything.
- **Human use of NHIs.** Engineers log in with service account credentials for convenience, which destroys accountability and usually bypasses MFA.

Read as a whole, the framework asks for something simple. Every machine identity should have a known owner, a known purpose, the least privilege that purpose needs, a credential that expires, and a lifecycle that ends. That is the same thing you demand of human accounts. The only difference is that machines will never file a ticket complaining when you get it wrong.

## Where It Breaks Down

**There is no joiner-mover-leaver process for machines.** Human identity lifecycle hangs off an HR system. When someone leaves, a feed tells the IdP, and accounts are disabled. Nothing equivalent exists for an AWS IAM user created by a contractor in 2019, a GCP service account key downloaded to a laptop, or an Azure service principal whose client secret was pasted into a Jenkins credential store. When the engineer who created it leaves, the credential stays and the knowledge of what it does goes.

**Ownership is recorded nowhere, or in a tag nobody enforces.** Most cloud providers let you tag roles and service accounts. Few organizations require an `owner` tag through policy (AWS Service Control Policies, for example), so the tag is missing, misspelled, or points to a distribution list that was deleted two reorganizations ago.

**Access reviews exclude NHIs by design.** Identity governance tools pull users from the IdP. Service principals, Kubernetes service accounts, database users, and OAuth grants in SaaS tenants often aren't in the IdP at all, so they never appear in the review campaign. The review is clean because the hard part was left out of scope.

**Static secrets are the path of least resistance.** A GitHub Actions workflow needs to deploy to AWS, and the quickest tutorial says to create an access key and store it as a repository secret. A personal access token with full repo scope is easier than a GitHub App. A Kubernetes workload gets a long-lived token mounted from a Secret object because someone copied a manifest from an old blog post. Each shortcut creates a credential with no expiry and no binding to the workload that uses it.

**Secret scanning stops at the repository.** Teams turn on push protection in their code host and declare victory. Meanwhile secrets sit in Terraform state files, Docker image layers, CI build logs that echo environment variables, Jira attachments, Confluence pages, and Slack threads where someone shared "the prod key, just for today."

**Permissions are granted for the incident and never revoked.** A pipeline fails at 2 a.m., someone attaches `AdministratorAccess` or `Owner` to its role to unblock the release, and the change survives indefinitely because it worked.

**Shared identities make revocation politically impossible.** When one service account backs fifteen applications, nobody will rotate its credential, because nobody knows which fifteen. Rotation becomes an outage risk, so it does not happen, and the credential's age climbs every year.

**Federation done badly is the new static key.** OIDC federation from CI providers to cloud roles is the right move, but a trust policy that checks only the issuer and audience, without constraining the `sub` claim to a specific repository, branch or environment, lets any workflow from that CI platform that can present a matching token assume the role. Teams that migrated off static keys sometimes replaced a known problem with a less visible one.

## Doing It Right

**1. Build the inventory first, from the systems of record.** Enumerate NHIs everywhere they live: cloud IAM (users, roles, service accounts, service principals, managed identities), Kubernetes service accounts across clusters, database users, CI/CD credential stores, secret managers, OAuth app grants in your SaaS tenants (Google Workspace, Microsoft 365, Slack, GitHub organizations), and certificates issued by your internal PKI. Dedicated NHI management and CIEM tools exist for this, but cloud-native APIs and a scheduled script get you surprisingly far.

**2. Assign an owner to every identity, and enforce it.** Require an owner (a team, not a person) and a purpose at creation through policy-as-code. Deny creation of untagged roles where your provider supports it. Anything discovered without an owner goes into a quarantine queue with a deadline: claim it or it gets disabled.

**3. Use last-used data to find the dead.** AWS records when each access key was last used and IAM Access Analyzer can flag unused access, GCP offers recommendations for unused service accounts and excess permissions, and Entra ID records sign-in activity for service principals. Disable (do not delete yet) anything unused beyond a threshold you choose, watch for breakage, then delete. The scream test is crude, and it works.

**4. Replace static credentials with workload identity.** Use OIDC federation from CI to cloud, scoped by `sub` claim to specific repositories, branches or deployment environments. Use cloud-native workload identity for Kubernetes (IRSA or EKS Pod Identity, Workload Identity Federation for GKE, Microsoft Entra Workload ID on AKS). Rely on projected, audience-bound, time-limited service account tokens instead of legacy Secret-based ones. For service-to-service authentication across heterogeneous infrastructure, SPIFFE/SPIRE issues short-lived X.509 or JWT identities. Where a static secret is unavoidable, issue it dynamically from a secrets manager (Vault's dynamic database credentials are the canonical example) with a short TTL.

**5. Scope privileges to observed behaviour.** Generate least-privilege policies from access logs (CloudTrail, Cloud Audit Logs, Azure activity logs), apply them, and alert on any wildcard permission attached to a machine identity. Use permission boundaries to cap what a pipeline role can grant.

**6. One workload, one identity, one environment.** Split shared service accounts. Never let a credential cross the boundary between non-production and production. If dev can reach prod with the same key, you have one environment with extra steps.

**7. Scan everywhere secrets leak, and treat a finding as a revocation.** Run secret scanners (gitleaks and trufflehog are common choices) in pre-commit hooks, CI, container image builds, and against historical git history, wikis and ticketing systems. When a secret is found, revoke it at the issuer, then check that issuer's logs for use of the leaked credential. Deleting the commit only hides the key. It does not revoke it.

**8. Review third-party grants on a schedule.** Audit OAuth consents in your SaaS tenants, restrict which users can consent to which scopes, and require admin approval for apps requesting broad scopes like full mailbox or drive access. Revoke grants for vendors you no longer pay.

**9. Stop humans borrowing machine identities.** Alert on interactive sign-ins by service accounts, on API calls from service credentials originating from corporate VPN or residential IP ranges, and on console logins by identities that should never use a console.

**10. Put NHIs in the access review.** Same cadence as humans, reviewed by the owning team, with last-used date and effective permissions on every row. If the reviewer cannot say what an identity does, that is the finding.

## The Accounts That Never Resign

Humans leave. They get fired, they retire, they take a better offer, and when they do, somebody at least tries to switch off their access. The deploy key you created in your first week will still be valid after you have left the company, and nobody at your leaving drinks will think to ask about it. The attacker who eventually finds it will have no trouble using it, and no reason to ask who owns it either.

*Your service accounts don't have a manager, so they report directly to whoever holds the key.*

## Related

- [Secrets in Source Code and CI Pipelines](/rtfm/2026/12/16/secrets-in-source-code-and-ci-pipelines/)
- [Thousands of Supabase Databases Sit Wide Open](/field-notes/2026/09/29/field-note/)
- [Langflow RCE Exploited While an Azure CLI Password Spray Runs](/field-notes/2026/07/01/field-note/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
