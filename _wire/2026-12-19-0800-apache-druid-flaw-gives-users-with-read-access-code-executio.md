---
layout: wire
title: "Apache Druid Flaw Gives Users With Read Access Code Execution"
date: 2026-12-19 08:00:10 +00:00
summary: "A flaw in Apache Druid's multi-stage query engine, disclosed on December 18, 2026, lets a logged-in user with read access to a datasource run code as the Druid process user. It affects versions 37.0.0 through 38.0.0 where clients can set query context freely, because those values are turned into Java runtime options and system properties."
description: "A flaw in Apache Druid's multi-stage query engine, disclosed on December 18, 2026, lets a logged-in user with read access to a datasource run code as the Druid process user. It affects versions 37.0.0 through 38.0.0 where clients can set query context freely, because those values are turned into Java runtime options and system properties."
action: "Upgrade to Druid 39.0.0 or later. If you can't yet, turn on query context authorization and allow only the parameters your users need."
urgent: false
cves: ["CVE-2026-111799"]
quick: true
status: ""
beat: "flaw"
updated: "December 19: added the affected and fixed versions, and what to do if you can't upgrade yet."
sources:
  - {"title": "CVE-2026-111799: Apache Druid: Remote code execution by users with read access via MSQ query context", "url": "https://seclists.org/oss-sec/2026/q4/1246", "source": "oss-security"}
---
