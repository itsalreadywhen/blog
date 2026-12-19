---
layout: wire
title: "Elastic Details Rust Backdoor SUOMIRAT Spread via ClickFix Lures"
date: 2026-12-19 14:38:22 +00:00
summary: "Elastic Security Labs said on December 18, 2026 that SUOMIRAT, a Rust backdoor, spreads through ClickFix lures that the KongTuke traffic distribution system shows on compromised websites. Newer versions add an operator-triggered worm module and a component Elastic says appears designed to monitor NodeSnake and InterlockRAT implants, linked to Interlock ransomware. Observed samples run the loader inside a signed Embarcadero binary."
description: "Elastic Security Labs said on December 18, 2026 that SUOMIRAT, a Rust backdoor, spreads through ClickFix lures that the KongTuke traffic distribution system shows on compromised websites. Newer versions add an operator-triggered worm module and a component Elastic says appears designed to monitor NodeSnake and InterlockRAT implants, linked to Interlock ransomware. Observed samples run the loader inside a signed Embarcadero binary."
action: "Hunt for signed Embarcadero executables loading unknown DLLs, and block the indicators Elastic published for SUOMIRAT."
urgent: false
cves: []
quick: true
status: ""
beat: "research"
sources:
  - {"title": "SUOMIRAT: Meet the Rust backdoor distributed via KongTuke with worm capabilities", "url": "https://www.elastic.co/security-labs/threat-command/suomirat-rust-backdoor-clickfix-kongtuke", "source": "Elastic Security Labs"}
---
