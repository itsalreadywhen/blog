---
layout: wire
title: "Vim Crafted Files Can Run Commands Despite Strict Modeline Setting"
date: 2026-12-28 03:58:37 +00:00
summary: "The Vim project warned on December 27, 2026 that opening a crafted file in terminal Vim on Unix-like systems can run commands chosen by its author with the user's privileges, even with 'modelinestrict' on. It needs modelines on, the non-root default, and a terminal that answers a cursor position query. The GUI is unaffected. Disabling modelines leaves a tags-file route open."
description: "The Vim project warned on December 27, 2026 that opening a crafted file in terminal Vim on Unix-like systems can run commands chosen by its author with the user's privileges, even with 'modelinestrict' on. It needs modelines on, the non-root default, and a terminal that answers a cursor position query. The GUI is unaffected. Disabling modelines leaves a tags-file route open."
action: "Update Vim to 9.2.1608 or later, or to 9.2.1611, which also fixes five related flaws. Distro packages may carry fixes under older version numbers, so check your vendor's advisory."
post_line: "Opening the file in terminal Vim is enough by default, and disabling modelines still leaves a tags-file route open."
urgent: false
cves: ["CVE-2026-160591", "CVE-2026-160590", "CVE-2026-160589", "CVE-2026-160592", "CVE-2026-160593", "CVE-2026-160641"]
quick: true
status: ""
advisory: {"title": "Arbitrary Command Execution via Key Codes Set from a Modeline in Vim < 9.2.1608 · Advisory · vim/vim · GitHub", "url": "https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh", "source": "github.com"}
beat: "flaw"
sources:
  - {"title": "Vim Flaw Can Run Commands When Users Open a Text File Despite Strict Modeline Checks", "url": "https://thehackernews.com/2026/12/vim-flaw-can-run-commands-when-users.html", "source": "The Hacker News"}
  - {"title": "Arbitrary Command Execution via Key Codes Set from a Modeline in Vim < 9.2.1608 · Advisory · vim/vim · GitHub", "url": "https://github.com/vim/vim/security/advisories/GHSA-f7c2-f595-5frh", "source": "github.com"}
---
