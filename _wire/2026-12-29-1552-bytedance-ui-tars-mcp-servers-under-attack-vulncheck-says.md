---
layout: wire
title: "ByteDance UI-TARS MCP Servers Under Attack, VulnCheck Says"
date: 2026-12-29 15:52:11 +00:00
summary: "VulnCheck says attackers are exploiting MCP servers bundled with ByteDance's UI-TARS-desktop, which in HTTP mode listened on all interfaces by default without requiring credentials. Anyone reaching the port can run commands or read and write files as the server's user. Pluto Security says the GitHub fix never reached npm. The project had been archived by November 9, 2026."
description: "VulnCheck says attackers are exploiting MCP servers bundled with ByteDance's UI-TARS-desktop, which in HTTP mode listened on all interfaces by default without requiring credentials. Anyone reaching the port can run commands or read and write files as the server's user. Pluto Security says the GitHub fix never reached npm. The project had been archived by November 9, 2026."
action: "Remove @agent-infra/mcp-server-commands and @agent-infra/mcp-server-filesystem; Pluto says npm 1.2.29 lacks the fix, and --host 127.0.0.1 still leaves them open to DNS rebinding from malicious web pages. Check exposed hosts for unexpected server child processes."
post_line: "Anyone reaching the port can run commands as the server's user, and Pluto says npm builds still lack the GitHub fix."
urgent: true
cves: ["CVE-2026-81735"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "Hackers Exploit CVSS 10.0 ByteDance UI-TARS Flaw Still Unpatched in 3 npm Packages", "url": "https://thehackernews.com/2026/12/hackers-exploit-cvss-100-bytedance-ui.html", "source": "The Hacker News"}
---
