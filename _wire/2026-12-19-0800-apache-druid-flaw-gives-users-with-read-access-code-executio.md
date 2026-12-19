---
layout: wire
title: "Apache Druid Flaw Gives Users With Read Access Code Execution"
date: 2026-12-19 08:00:10 +00:00
summary: "A flaw in Apache Druid's multi-stage query engine, disclosed on December 18, 2026, lets a logged-in user with read access to a datasource run code as the Druid process user. Query context values are turned into Java runtime options and system properties. As of December 19, 2026, it is not in CISA's Known Exploited Vulnerabilities catalog."
description: "A flaw in Apache Druid's multi-stage query engine, disclosed on December 18, 2026, lets a logged-in user with read access to a datasource run code as the Druid process user. Query context values are turned into Java runtime options and system properties. As of December 19, 2026, it is not in CISA's Known Exploited Vulnerabilities catalog."
action: "Upgrade Apache Druid to the fixed release listed in Apache's advisory."
urgent: false
cves: ["CVE-2026-111799"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "CVE-2026-111799: Apache Druid: Remote code execution by users with read access via MSQ query context", "url": "https://seclists.org/oss-sec/2026/q4/1246", "source": "oss-security"}
  - {"title": "Druid bug lets read-only users run code via query context · freenode", "url": "https://freenode.net/article/druid-bug-lets-read-only-users-run-code-via-query-context", "source": "freenode.net"}
---
