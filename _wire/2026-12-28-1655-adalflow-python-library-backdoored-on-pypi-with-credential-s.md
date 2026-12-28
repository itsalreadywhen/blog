---
layout: wire
title: "AdalFlow Python Library Backdoored on PyPI With Credential Stealer"
date: 2026-12-28 16:55:07 +00:00
summary: "Attackers published nine backdoored AdalFlow releases to PyPI on December 24, 2026, StepSecurity reports; how they got publishing access is unknown. Importing one runs a stealer for AI API keys, cloud and SSH credentials, browser passwords, payment cards and crypto wallets, with persistence that survives uninstalling. PyPI pulled the packages around 00:00 UTC December 25; cached copies can linger."
description: "Attackers published nine backdoored AdalFlow releases to PyPI on December 24, 2026, StepSecurity reports; how they got publishing access is unknown. Importing one runs a stealer for AI API keys, cloud and SSH credentials, browser passwords, payment cards and crypto wallets, with persistence that survives uninstalling. PyPI pulled the packages around 00:00 UTC December 25; cached copies can linger."
action: "If adalflow 1.1.5 to 1.1.13 was imported, isolate the host and remove its persistence before running Python or pip. Rotate every reachable credential from a clean machine, rebuild, and pin adalflow 1.1.4."
post_line: "Importing an affected release steals cloud, SSH and AI API keys and leaves persistence that survives uninstalling."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "AdalFlow Compromised on PyPI: Versions 1.1.5 to 1.1.13 Ship a Credential Stealer That Runs on Import - StepSecurity", "url": "https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack", "source": "stepsecurity.io"}
  - {"title": "Security: adalflow 1.1.5–1.1.12 contain a backdoor that steals credentials and installs persistent malware · Issue #533 · SylphAI-Inc/AdalFlow · GitHub", "url": "https://github.com/SylphAI-Inc/AdalFlow/issues/533", "source": "github.com"}
  - {"title": "adalflow (PyPI) malicious package — MAL-2026-22343", "url": "https://o3.security/malware/pypi/adalflow", "source": "o3.security"}
---
