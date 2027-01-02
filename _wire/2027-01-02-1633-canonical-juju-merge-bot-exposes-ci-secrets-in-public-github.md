---
layout: wire
title: "Canonical Juju Merge Bot Exposes CI Secrets in Public GitHub Artifacts"
date: 2027-01-02 16:33:02 +00:00
summary: "Canonical's Juju merge bot, jujubot, pushed branches on 2 January 2027 whose altered workflows saved CI secrets in six artifacts and public job logs. SafeDep says any signed-in GitHub user can download the artifacts until they expire, and that the secrets can push images Juju on Kubernetes pulls and release Charmhub revisions. SafeDep saw no new image pushes as of 14:24 UTC; Canonical had not replied."
description: "Canonical's Juju merge bot, jujubot, pushed branches on 2 January 2027 whose altered workflows saved CI secrets in six artifacts and public job logs. SafeDep says any signed-in GitHub user can download the artifacts until they expire, and that the secrets can push images Juju on Kubernetes pulls and release Charmhub revisions. SafeDep saw no new image pushes as of 14:24 UTC; Canonical had not replied."
action: "Pin Juju images to digests pushed before 11:52 UTC on 2 January, not to tags. Defer controller upgrades and charm refreshes to anything released later until Canonical confirms its registries are clean."
post_line: "SafeDep says the leaked secrets can push container images that Juju on Kubernetes pulls and release Charmhub revisions."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Juju CI Secrets Leak: What the jujubot Account Exposed and What It Can Reach", "url": "https://safedep.io/blog/juju-ci-secrets-leak-jujubot", "source": "safedep.io"}
  - {"title": "Canonical Juju Supply Chain Attack: jujubot Abused to Exfiltrate Secrets Across Three GitHub Repositories - StepSecurity", "url": "https://www.stepsecurity.io/blog/canonical-juju-supply-chain-attack", "source": "stepsecurity.io"}
---
