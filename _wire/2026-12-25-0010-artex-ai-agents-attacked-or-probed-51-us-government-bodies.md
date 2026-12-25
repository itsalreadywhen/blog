---
layout: wire
title: "ARTEX AI Agents Attacked or Probed 51 US Government Bodies"
date: 2026-12-25 00:10:15 +00:00
summary: "SOCRadar says ARTEX AI agents attacked or probed 51 US government organizations, compromising one. They also ran code at three defense suppliers and took payment gateway credentials from a firearms maker. Agents posed as an Air Force colonel to register on a DoD platform. In activity SOCRadar links to Microsoft's no-login NemesIIS flaw, agents took 1,221 files from a federal foreign-affairs department. SOCRadar found no evidence of state direction."
description: "SOCRadar says ARTEX AI agents attacked or probed 51 US government organizations, compromising one. They also ran code at three defense suppliers and took payment gateway credentials from a firearms maker. Agents posed as an Air Force colonel to register on a DoD platform. In activity SOCRadar links to Microsoft's no-login NemesIIS flaw, agents took 1,221 files from a federal foreign-affairs department. SOCRadar found no evidence of state direction."
action: "Check internet-facing ASP.NET servers for web shells, then apply Microsoft's mitigations for the NemesIIS .NET Framework flaw."
post_line: "Agents ran code at three defense suppliers and stole 1,221 federal foreign-affairs files, SOCRadar says."
urgent: true
cves: ["CVE-2026-142748"]
quick: true
status: "On CISA's exploited list since December 9. Federal deadline: December 12."
advisory: {"title": "ARTEX Agents Against U.S. Government Networks", "url": "https://socradar.io/research/artex-agents-us-government-networks/", "source": "socradar.io"}
beat: "attack"
sources:
  - {"title": "Exposed servers reveal how AI agents are going after the US government", "url": "https://cyberscoop.com/exposed-servers-artex-ai-agents-target-us-government-defense-suppliers/", "source": "CyberScoop"}
  - {"title": "ARTEX agents posed as an Air Force colonel to self-register on a DoD platform", "url": "https://www.theregister.com/security/2026/12/24/artex-agents-posed-as-an-air-force-colonel-to-self-register-on-a-dod-platform/5318429", "source": "The Register"}
  - {"title": "ARTEX Agents Against U.S. Government Networks", "url": "https://socradar.io/research/artex-agents-us-government-networks/", "source": "socradar.io"}
---
