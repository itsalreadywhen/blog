---
layout: wire
title: "Anacron Backdoor Trigger File Grows Past 4 KB Once Fired, Researcher Finds"
date: 2026-12-25 00:10:15 +00:00
summary: "Testing Debian and Ubuntu builds with a harmless substitute payload, Shmulik Cohen found a matched trigger file grew from 4,096 to about 4,300 bytes as headers and payload text were appended. Debian released a reverted build December 24, 2026; the payload remained unknown. Two list posters understood attackers first need to create that file in /tmp. Debian stable's standard package predates the backdoor, RuntimeWire said."
description: "Testing Debian and Ubuntu builds with a harmless substitute payload, Shmulik Cohen found a matched trigger file grew from 4,096 to about 4,300 bytes as headers and payload text were appended. Debian released a reverted build December 24, 2026; the payload remained unknown. Two list posters understood attackers first need to create that file in /tmp. Debian stable's standard package predates the backdoor, RuntimeWire said."
action: "On Debian unstable, update anacron to 2.3-53.1; RuntimeWire found Forky still listing 2.3-53 on December 24. Look for /tmp/anacron- files of exactly 4096 bytes (not yet fired) or larger (fired)."
post_line: "Debian released a reverted build December 24; two list posters understood attackers must first create the file in /tmp."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
update_of: "2026-12-24-2044-debian-s-anacron-package-hid-a-backdoor-able-to-run-code-as"
sources:
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1324", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1320", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1321", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1322", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1326", "source": "oss-security"}
  - {"title": "Debian ships Anacron backdoor fix for Sid", "url": "https://runtimewire.com/article/debian-ships-anacron-backdoor-fix-for-sid", "source": "runtimewire.com"}
---
