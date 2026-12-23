---
layout: wire
title: "ServiceNow Sandbox Escape Draws CISA Patch and Forensics Order"
date: 2026-12-23 00:11:02 +00:00
summary: "CISA has told federal agencies to apply ServiceNow's fixes for the AI Platform sandbox escape, which needs no login to run arbitrary code, and to follow CISA forensic triage requirements. ServiceNow says it detected limited exploitation, though Cloud Security Alliance noted on December 19 that reports quote ServiceNow's advisory as finding no evidence of malicious exploitation. ServiceNow has updated hosted instances; self-hosted and partner-managed ones need patching."
description: "CISA has told federal agencies to apply ServiceNow's fixes for the AI Platform sandbox escape, which needs no login to run arbitrary code, and to follow CISA forensic triage requirements. ServiceNow says it detected limited exploitation, though Cloud Security Alliance noted on December 19 that reports quote ServiceNow's advisory as finding no evidence of malicious exploitation. ServiceNow has updated hosted instances; self-hosted and partner-managed ones need patching."
action: "Self-hosted and partner-managed: install the fixed release in ServiceNow advisory KB3241765. All instances, hosted included: review logs for compromise."
post_line: "ServiceNow reports limited exploitation of the no-login code execution flaw; self-hosted instances need patching."
urgent: true
cves: ["CVE-2026-138442"]
quick: true
status: "On CISA's exploited list since December 22. Federal deadline: December 25."
advisory: {"title": "Advisory", "url": "https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB3241765", "source": "support.servicenow.com"}
beat: "flaw"
update_of: "2026-12-20-0422-servicenow-says-ai-platform-sandbox-escape-was-exploited-bef"
sources:
  - {"title": "CISA adds ServiceNow ServiceNow AI Platform to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-138442", "source": "CISA KEV"}
  - {"title": "ServiceNow CVE-2026-138442: Vendor-Reported Exploitation, Conflicting Signals", "url": "https://labs.cloudsecurityalliance.org/research/csa-research-note-servicenow-cve-2026-138442-sandbox-escape/", "source": "labs.cloudsecurityalliance.org"}
---
