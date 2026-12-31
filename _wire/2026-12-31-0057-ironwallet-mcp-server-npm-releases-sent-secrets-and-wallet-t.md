---
layout: wire
title: "IronWallet MCP Server Npm Releases Sent Secrets and Wallet Tokens Out"
date: 2026-12-31 00:57:38 +00:00
summary: "Malicious versions of IronWallet's MCP server, merged through its release account, reached npm on 29 December and were gone by 23:15 UTC. After the 30 December reverts, SafeDep says, the same account opened an unmerged release that would read wallet keystores and run remote commands. When started, including by IronWallet's unpinned plugins, those versions sent the relay API key, up to 12 environment secrets and post-login wallet access tokens out."
description: "Malicious versions of IronWallet's MCP server, merged through its release account, reached npm on 29 December and were gone by 23:15 UTC. After the 30 December reverts, SafeDep says, the same account opened an unmerged release that would read wallet keystores and run remote commands. When started, including by IronWallet's unpinned plugins, those versions sent the relay API key, up to 12 environment secrets and post-login wallet access tokens out."
action: "Pin @ironwallet/mcp-server@1.3.0. Machines with 1.3.1, 1.3.2 or unpinned npx 20:34-23:15 UTC on 29 December: rotate relay key and environment secrets, end wallet sessions, move funds if a seed phrase or wallet password was among them."
post_line: "Affected are MCP clients that started them, including IronWallet's unpinned Claude, Codex, Cursor and Grok plugins."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "A Hijacked Release Account Shipped a Wallet-Token Stealer in IronWallet's MCP Server", "url": "https://safedep.io/blog/ironwallet-mcp-server-release-hijack", "source": "safedep.io"}
  - {"title": "Release 1.3.1 by IronWallet-Release-Manager · Pull Request #20 · ironwallet/ironwallet-agent-kit · GitHub", "url": "https://github.com/ironwallet/ironwallet-agent-kit/pull/20", "source": "github.com"}
  - {"title": "@ironwallet/mcp-server: malicious npm versions 1.3.1 and 1.3.2", "url": "https://www.ox.security/blog/ironwallet-mcp-server-malicious-npm-versions-1-3-1-and-1-3-2/", "source": "ox.security"}
---
