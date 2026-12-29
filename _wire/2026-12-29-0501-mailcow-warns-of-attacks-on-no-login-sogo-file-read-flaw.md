---
layout: wire
title: "mailcow Warns of Attacks on No-Login SOGo File-Read Flaw"
date: 2026-12-29 05:01:44 +00:00
summary: "mailcow warned on December 28, according to The Hacker News, of reported attacks on a SOGo flaw letting anyone read files inside the SOGo container without signing in. It says those files can give access to every mailbox on the server. Its December 28 release fixes it. Other SOGo servers should watch Alinto, its maker, for a fixed release."
description: "mailcow warned on December 28, according to The Hacker News, of reported attacks on a SOGo flaw letting anyone read files inside the SOGo container without signing in. It says those files can give access to every mailbox on the server. Its December 28 release fixes it. Other SOGo servers should watch Alinto, its maker, for a fixed release."
action: "Run update.sh for mailcow 2026-12b (sogo image 5.12.14-2), then change any hand-set DOVECOT_MASTER_PASS and run docker compose up -d. If you must wait, use mailcow's nginx rules; SKIP_SOGO=y disables webmail, CalDAV, CardDAV and ActiveSync."
post_line: "No login needed, and mailcow says files read through the flaw can give access to every mailbox on the server."
urgent: true
cves: []
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "mailcow Warns of Attacks Targeting SOGo Flaw That Can Expose Every Mailbox on a Server", "url": "https://thehackernews.com/2026/12/mailcow-warns-of-attacks-targeting-sogo.html", "source": "The Hacker News"}
---
