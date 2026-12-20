---
layout: wire
title: "PHP Closes Two mod_php Memory Bugs That May Let Attackers Run Code"
date: 2026-12-20 06:54:06 +00:00
summary: "PHP released fixes on December 17 for two critical memory flaws in its Apache module, mod_php, that may allow code execution. One needs no account where PHP serves the 400 error page. The other hits apps whose virtual() or server-side includes an attacker can abort. PHP-FPM and PHP-CGI are unaffected. PHP says its critical issues need non-default or uncommon setups."
description: "PHP released fixes on December 17 for two critical memory flaws in its Apache module, mod_php, that may allow code execution. One needs no account where PHP serves the 400 error page. The other hits apps whose virtual() or server-side includes an attacker can abort. PHP-FPM and PHP-CGI are unaffected. PHP says its critical issues need non-default or uncommon setups."
action: "Update PHP to 8.2.37, 8.3.38, 8.4.29, 8.5.14 or 8.6.1; servers on branches before 8.2 must move to one. Until then, serve Apache error pages without PHP, a partial stopgap, and avoid virtual() and server-side includes."
post_line: "Only servers running PHP inside Apache are exposed; PHP-FPM and PHP-CGI setups are not affected by these two flaws."
urgent: false
cves: ["CVE-2026-151113", "CVE-2026-150630"]
quick: true
status: ""
advisory: {"title": "PHP security advisory (AV26-1278)", "url": "https://cyber.gc.ca/en/alerts-advisories/php-security-advisory-av26-1278", "source": "Canadian Centre for Cyber Security"}
beat: "flaw"
sources:
  - {"title": "PHP Patches 5 Critical Flaws, Including Decades-Old Command Execution Bugs in Its Apache Module", "url": "https://thehackernews.com/2026/12/php-patches-four-potential-rce-flaws.html", "source": "The Hacker News"}
  - {"title": "PHP fixes two critical RCE flaws in Apache mod_php", "url": "https://www.bleepingcomputer.com/news/security/php-fixes-two-critical-rce-flaws-in-apache-mod-php/", "source": "Bleeping Computer"}
  - {"title": "PHP security advisory (AV26-1278)", "url": "https://cyber.gc.ca/en/alerts-advisories/php-security-advisory-av26-1278", "source": "Canadian Centre for Cyber Security"}
---
