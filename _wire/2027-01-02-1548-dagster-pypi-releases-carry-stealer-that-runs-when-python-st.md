---
layout: wire
title: "Dagster PyPI Releases Carry Stealer That Runs When Python Starts"
date: 2027-01-02 15:48:10 +00:00
summary: "An attacker published versions 1.13.36 and 0.29.36 of 16 official Dagster packages to PyPI on January 2, 2027. Once installed, a .pth file runs a stealer when Python starts, even if Dagster is never imported. It sends environment variables, SSH keys and cloud, CI and registry credentials to a public ntfy.sh topic. PyPI removed the files, but SafeDep found direct download links live at 15:16 UTC that day. An issue in Dagster's repository says a compromised maintainer GitHub account, used earlier to dump CI secrets, was the most likely route. How PyPI access was obtained is unknown."
description: "An attacker published versions 1.13.36 and 0.29.36 of 16 official Dagster packages to PyPI on January 2, 2027. Once installed, a .pth file runs a stealer when Python starts, even if Dagster is never imported. It sends environment variables, SSH keys and cloud, CI and registry credentials to a public ntfy.sh topic. PyPI removed the files, but SafeDep found direct download links live at 15:16 UTC that day. An issue in Dagster's repository says a compromised maintainer GitHub account, used earlier to dump CI secrets, was the most likely route. How PyPI access was obtained is unknown."
action: "Delete _dagster_runtime.pth with shell tools before running any Python, pip included, then set DG_RT_OFF=1, remove the 1.13.36 and 0.29.36 packages, install 1.13.35 or 0.29.35, and rotate every secret the environment could read."
post_line: "Installing a 1.13.36 or 0.29.36 release exposes environment variables, SSH keys and cloud, CI and registry credentials."
urgent: true
cves: []
beat: "attack"
sources:
  - {"title": "Dagster PyPI Compromise: 16 Packages Ship a Credential Stealer", "url": "https://safedep.io/blog/dagster-pypi-compromise", "source": "safedep.io"}
  - {"title": "[SECURITY] 16 dagster packages on PyPI compromised (1.13.36 / 0.29.36): credential stealer runs on every Python start via .pth · Issue #34734 · dagster-io/dagster · GitHub", "url": "https://github.com/dagster-io/dagster/issues/34734", "source": "github.com"}
  - {"title": "Dagster Supply Chain Attack: 16 Compromised PyPI Packages Steal Credentials on Python Startup - StepSecurity", "url": "https://www.stepsecurity.io/blog/dagster-supply-chain-attack", "source": "stepsecurity.io"}
  - {"title": "BREAKING: 16 Official Dagster Packages Hijacked on PyPI to Steal Cloud and CI Credentials", "url": "https://www.ox.security/blog/breaking-16-official-dagster-packages-hijacked-on-pypi-to-steal-cloud-and-ci-credentials", "source": "ox.security"}
---
