---
layout: rtfm
title: "Secrets in Source Code and CI Pipelines"
date: 2026-12-16
summary: "Stolen developer tokens and leaked CI secrets cause more real damage than exotic exploits, and the OWASP Secrets Management Cheat Sheet's unglamorous fixes (centralization, short lifetimes, tight scoping, relentless scanning) work far better than hoping nobody reads your Git history."
description: "Stolen developer tokens and leaked CI secrets cause more real damage than exotic exploits, and the OWASP Secrets Management Cheat Sheet's unglamorous fixes (centralization, short lifetimes, tight scoping, relentless scanning) work far better than hoping nobody reads your Git history."
framework: "OWASP Secrets Management Cheat Sheet"
framework_url: "https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html"
---

Everyone in this industry loves a zero-day, because a zero-day lets you be the victim of genius. A cloud access key sitting in a public repository's commit history since some forgotten sprint offers no such comfort. Attackers know this, which is why so much of their actual work consists of reading things we published by accident and logging in with credentials we never expired. The problem is old, the fixes are documented, and the gap between the two has become a career path for people on the other side.

## The Standard

The **OWASP Secrets Management Cheat Sheet** is the closest thing the field has to a consensus document on this, and its core message is refreshingly unexciting: treat secrets as managed assets with a lifecycle, not as configuration values that happen to be sensitive.

In plain terms, it asks for the following:

- **Centralize and standardize.** Secrets should live in a dedicated secrets management system (a vault, a cloud provider's secret store, or a key management service), not scattered across `.env` files, wiki pages, CI variable panels and someone's password manager. Centralization is what makes auditing, rotation and revocation possible at all.
- **Control access tightly.** Apply least privilege to who and what can read each secret, and authenticate the machines and pipelines that request them as well as the humans.
- **Manage the lifecycle.** Secrets get created, rotated, revoked and expired. The cheat sheet favors automated rotation and, where possible, dynamic secrets generated on demand with short lifetimes, so a stolen value has a short shelf life.
- **Audit everything.** Log who accessed which secret and when, without logging the secret itself.
- **Harden CI/CD specifically.** The cheat sheet sends pipeline detail to its companion, the OWASP CI/CD Security Cheat Sheet, and boils its own advice down to a few lines: where possible, keep application runtime secrets out of the pipeline and let the deployed service fetch its own, and authenticate pipelines with short-lived OIDC tokens through workload identity federation in place of stored keys. The companion sheet adds that pipeline secrets must not be printed to the console, logged, or left in shell history files.
- **Detect leaks.** Scan for secrets in code and history, use pre-commit checks, and have an incident process for when (not if) something leaks, starting with revocation.

None of this is novel. That is precisely the problem.

## Where It Breaks Down

The failures are specific and repetitive, which at least makes them easy to list.

**Git remembers everything.** A developer commits an API key, notices, and deletes it in the next commit. The key is still in history, retrievable with `git log -p` by anyone who clones the repo. Rewriting history with `git filter-repo` helps the canonical copy, but it does nothing about existing clones, forks, cached mirrors or anyone who already pulled. Teams treat "removed from main" as "remediated." It is closer to "rearranged."

**Long-lived tokens with god-mode scopes.** Classic personal access tokens with full repository and organization scopes, created once to unblock a pipeline, never expire and are tied to an employee who left two reorgs ago. Cloud IAM users with static access keys (`AKIA...` prefixes are trivially pattern-matched) get `AdministratorAccess` because scoping took too long. The token works everywhere, which is convenient for exactly one person who should not have it.

**CI log masking is string matching.** Most CI platforms redact registered secret values from job output by literal match, and the better ones add a few common encodings such as Base64. Reverse the secret, encode it twice, split it across two `echo` statements, or print it character by character, and the mask does nothing. Debug flags like `set -x` in shell steps, or verbose modes in deployment tools, will cheerfully print the expanded command line, credentials included.

**Untrusted code meets trusted context.** In GitHub Actions, the `pull_request` trigger withholds repository secrets from workflows triggered by forks by default. The `pull_request_target` trigger runs in the base repository's context with access to secrets, and workflows that check out and build the PR's head ref under that trigger hand attacker-controlled code a loaded credential set. Similar patterns exist on every CI platform that distinguishes trusted and untrusted triggers. Self-hosted runners compound this: a persistent runner that executes untrusted jobs can be left with modified tooling or leftover credentials for the next job.

**Third-party actions and plugins run with your secrets.** Referencing `some-org/some-action@v2` means trusting whatever that tag points to today. Tags are mutable. If the upstream repository is compromised, the next run of your pipeline executes the new code with whatever secrets the job exposes.

**Container images as archives of bad decisions.** `ENV` and `ARG` values used to pass credentials during `docker build` end up in image metadata or layer history. Copying a `.npmrc` or `pip.conf` containing a registry token into an early layer and deleting it in a later one leaves the token intact in the earlier layer. Anyone who can pull the image can run `docker history` or extract the layers.

**Developer machines are the soft perimeter.** `~/.aws/credentials`, `~/.kube/config`, `~/.docker/config.json`, `.npmrc`, `.git-credentials` and shell history files are plaintext credential stores sitting on laptops that also run browser extensions, IDE plugins and every package any dependency's install script decided to pull. A malicious package with a postinstall hook needs read access to the home directory, and it already has it.

**Scanning without consequences.** Organizations deploy a secret scanner, it produces four thousand findings on day one, nobody triages them, and the alert channel gets muted. Or the scanner runs only in CI, after the secret has already been pushed to a remote where it is effectively public.

**Rotation that nobody has ever tested.** The runbook says "rotate the database credential." Nobody knows which twelve services consume it, three of them have it hardcoded, and the last attempt caused an outage. So the credential stays the same for years, and the runbook stays aspirational.

## Doing It Right

The goal is to make stolen secrets short-lived, narrow and noisy. You will not prevent every leak. You can make each one worth less.

**Eliminate static credentials in CI wherever possible.** Use OIDC workload identity federation. GitHub Actions, GitLab CI and most major CI platforms can issue a signed OIDC token per job, which cloud providers (AWS via `AssumeRoleWithWebIdentity`, GCP Workload Identity Federation, Azure federated credentials) exchange for short-lived credentials. Constrain the trust policy on the `sub` claim to specific repositories, branches or environments, so a token from a feature branch in a fork cannot assume your production deploy role. Credentials that expire in an hour and were never stored anywhere are much less fun to steal.

**Use dynamic secrets for databases and internal services.** A secrets manager can generate per-session database credentials with a TTL and revoke them automatically. When every consumer gets its own credential, rotation stops being a cross-team project and audit logs actually identify who did what.

**Scope everything to the job.** Prefer fine-grained tokens restricted to specific repositories and permissions, with expiry dates. In GitHub Actions, set `permissions:` at the workflow or job level and default `GITHUB_TOKEN` to read-only. Use CI environments with protection rules so production secrets are only exposed to jobs on protected branches, ideally with required reviewers.

**Pin third-party actions and plugins to a full commit SHA**, not a tag, and review updates. Keep the number of third-party steps in jobs that touch production secrets as small as you can tolerate.

**Treat untrusted triggers as hostile.** Never check out and execute PR head code in a privileged trigger context. Use ephemeral, single-use runners for anything touching untrusted input, and never share self-hosted runners between public repositories and internal deployment jobs.

**Build images without baking in secrets.** Use BuildKit secret mounts (`RUN --mount=type=secret,id=npmrc ...`) so the credential is available during the step and never written to a layer. Use multi-stage builds, and scan final images for credentials before they hit a registry.

**Scan in three places.** Pre-commit hooks (Gitleaks, TruffleHog, detect-secrets and similar tools) catch secrets before they leave the laptop. Server-side push protection, where your forge supports it, blocks pushes containing known token formats. Periodic full-history scans catch what predates the first two. Baseline the existing findings, triage them once, then fail builds on new ones.

**Make revocation the first step of response, not the last.** When a secret leaks, revoke and reissue immediately, then investigate. Check the provider's access logs (CloudTrail, audit logs, registry download logs) for use of the leaked credential during its exposure window. Cleaning Git history is hygiene. Revocation is remediation.

**Rehearse rotation.** Schedule it, automate it, and run it during business hours so the inevitable breakage happens while people are awake. A rotation procedure that has never run should be assumed not to work.

**Protect developer endpoints.** Use credential helpers backed by the OS keychain or SSO-based short-lived sessions (for example, `aws sso login` in place of static keys in `~/.aws/credentials`). Restrict install scripts in package managers where workflow allows.

## Assume It's Already in Someone's Clipboard

Every credential your organization has ever issued should be presumed to exist, at this moment, in a place you do not control. Some are in old laptop backups. Some are in a fork you've never seen. Some are in CI logs retained for ninety days because nobody changed the default. You cannot find all of them, and you do not need to. You need every one of them to be expired, narrowly scoped, or watched closely enough that its use lights up a dashboard someone actually reads.

Attackers who log in with valid credentials do not need to be clever. They need you to be busy, and you always are.

*Nobody needs to break in if you never stopped handing out keys.*

## Related

- [BTR.sys Turns Defender's Own Signed Driver Against Security Tools](/field-notes/2026/08/22/field-note/)
- [WP Rocket CVE-2026-125812 Exploited Days After Patch](/field-notes/2026/12/01/field-note/)
- [Two Password Managers Got Breached in the Same Week](/2026/11/29/issue-023/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
