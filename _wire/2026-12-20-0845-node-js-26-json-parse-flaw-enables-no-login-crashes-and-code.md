---
layout: wire
title: "Node.js 26 JSON.parse Flaw Enables No-Login Crashes and Code Execution"
date: 2026-12-20 08:45:52 +00:00
summary: "Node.js disclosed on December 17 that malformed, deeply nested JSON can corrupt memory in Node.js 26's JSON.parse(), even when the error is caught. Anyone able to send JSON can crash the process without logging in. The project's security team reproduced a reported code-execution exploit that needed an echoing endpoint, an exact build and no reverse proxy, and warns other routes may exist."
description: "Node.js disclosed on December 17 that malformed, deeply nested JSON can corrupt memory in Node.js 26's JSON.parse(), even when the error is caught. Anyone able to send JSON can crash the process without logging in. The project's security team reproduced a reported code-execution exploit that needed an echoing endpoint, an exact build and no reverse proxy, and warns other routes may exist."
action: "Upgrade Node.js 26 to 26.15.1 and 27 alphas to 27.0.0-alpha.0.4.0, rebuild containers made from older images, then restart every Node.js process. Node.js 22 and 24 are unaffected."
post_line: "Anyone who can send JSON can crash the app without logging in, and catching the parse error does not help."
urgent: false
cves: ["CVE-2026-143945"]
quick: true
status: ""
advisory: {"title": "Node.js — Node.js 26.15.1 fixes a critical vulnerability in JSON.parse", "url": "https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability", "source": "nodejs.org"}
beat: "flaw"
sources:
  - {"title": "Critical Node.js 26 JSON.parse Flaw Could Allow Unauthenticated Remote Code Execution", "url": "https://thehackernews.com/2026/12/critical-nodejs-26-jsonparse-flaw-could.html", "source": "The Hacker News"}
  - {"title": "Node.js 26 is vulnerable to RCE", "url": "https://seclists.org/oss-sec/2026/q4/1240", "source": "oss-security"}
  - {"title": "Node.js Patches Critical Remote Code Execution Vulnerability in JSON.parse()", "url": "https://socket.dev/blog/nodejs-json-parse-rce?utm_medium=feed", "source": "Socket"}
  - {"title": "Node.js — Node.js 26.15.1 fixes a critical vulnerability in JSON.parse", "url": "https://nodejs.org/en/blog/vulnerability/december-2026-json-parse-vulnerability", "source": "nodejs.org"}
---
