---
layout: wire
title: "HMRC Reprimanded After Unpatched WebLogic Flaw Exposed 8.5 Million People"
date: 2026-12-20 04:02:59 +00:00
summary: "Britain's data regulator, the ICO, reprimanded HMRC on December 18, 2026, The Record reported. Attackers had used an Oracle WebLogic Server flaw needing no login to take names, addresses and call dates of 8.5 million people in 2023. HMRC knew of the flaw from March 2023 and finished patching in December 2024. It says no accounts were accessed and will not notify those affected."
description: "Britain's data regulator, the ICO, reprimanded HMRC on December 18, 2026, The Record reported. Attackers had used an Oracle WebLogic Server flaw needing no login to take names, addresses and call dates of 8.5 million people in 2023. HMRC knew of the flaw from March 2023 and finished patching in December 2024. It says no accounts were accessed and will not notify those affected."
action: "Find Oracle WebLogic Server 10.3.6.0.0, 12.1.3.0.0, 12.2.1.1.0 and 12.2.1.2.0 and Oracle Coherence 3.7.1.0, 12.1.3.0.0, 12.2.1.3.0 and 12.2.1.4.0, and apply Oracle's updates."
post_line: "The WebLogic flaw needed no login, and HMRC says it will not notify the 8.5 million people whose data was taken."
urgent: false
cves: ["CVE-2017-10271", "CVE-2020-2555"]
quick: true
status: "On CISA's exploited list: CVE-2017-10271, deadline August 10; CVE-2020-2555, deadline May 3."
advisory: {"title": "Oracle WebLogic < 10.3.6 - 'wls-wsat' Component Deserialization Remote Command Execution - Multiple remote Exploit", "url": "https://www.exploit-db.com/exploits/43458/", "source": "exploit-db.com"}
beat: "attack"
sources:
  - {"title": "British tax agency was hacked and never told 8.5 million people their data was stolen", "url": "https://therecord.media/british-tax-agency-hacked-and-never-told-victims", "source": "The Record"}
---
