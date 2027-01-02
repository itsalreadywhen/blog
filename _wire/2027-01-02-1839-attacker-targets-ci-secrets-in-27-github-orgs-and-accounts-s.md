---
layout: wire
title: "Attacker Targets CI Secrets in 27+ GitHub Orgs and Accounts, SafeDep Says"
date: 2027-01-02 18:39:24 +00:00
summary: "An attacker using one playbook targeted CI secrets in at least 27 GitHub organizations and personal accounts between about 02:36 and 17:14 UTC on 2 January 2027, SafeDep says. Victims include Replicas customers, Canonical's Juju, Dagster and EPAM; Replicas says attacker access ended at 04:08 UTC. Accounts with write access mostly push short-lived branches whose jobs print encoded secrets GitHub's log masking misses. A new wave began at 18:13 UTC."
description: "An attacker using one playbook targeted CI secrets in at least 27 GitHub organizations and personal accounts between about 02:36 and 17:14 UTC on 2 January 2027, SafeDep says. Victims include Replicas customers, Canonical's Juju, Dagster and EPAM; Replicas says attacker access ended at 04:08 UTC. Accounts with write access mostly push short-lived branches whose jobs print encoded secrets GitHub's log masking misses. A new wave began at 18:13 UTC."
action: "Check CI runs since 2 January on zz or Unix-time branches, default-branch pushes, edited CI scripts and GitHub App bot branches. Revoke pushing accounts, remove attack code, then replace every secret those jobs could read."
post_line: "Accounts with existing write access mostly push branches that dump secrets; a new wave began at 18:13 UTC on 2 January."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Inside a CI Secret-Theft Spree: Replicas, Canonical, Dagster, Akuity, EPAM's Open-Source Projects and More", "url": "https://safedep.io/blog/ci-secret-theft-spree", "source": "safedep.io"}
  - {"title": "Canonical Juju Supply Chain Attack: jujubot Abused to Exfiltrate Secrets Across Three GitHub Repositories - StepSecurity", "url": "https://www.stepsecurity.io/blog/canonical-juju-supply-chain-attack", "source": "stepsecurity.io"}
---
