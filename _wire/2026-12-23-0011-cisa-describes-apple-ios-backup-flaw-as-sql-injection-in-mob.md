---
layout: wire
title: "CISA Describes Apple iOS Backup Flaw as SQL Injection in MobileBackup"
date: 2026-12-23 00:11:02 +00:00
summary: "CISA describes the iPhone and iPad backup flaw Apple fixed on December 21, 2026 as SQL injection in MobileBackup. A crafted SQLite database processed during a backup may lead to arbitrary code execution. Apple said it is aware of a report that the flaw may have been exploited in an extremely sophisticated attack against specific targeted individuals running iOS releases before the prior update."
description: "CISA describes the iPhone and iPad backup flaw Apple fixed on December 21, 2026 as SQL injection in MobileBackup. A crafted SQLite database processed during a backup may lead to arbitrary code execution. Apple said it is aware of a report that the flaw may have been exploited in an extremely sophisticated attack against specific targeted individuals running iOS releases before the prior update."
action: "Update iPhones and iPads to iOS 27.3.1 and iPadOS 27.3.1, released December 21, 2026, which fix the backup flaw."
post_line: "Apple is aware of a report that the iPhone and iPad backup flaw may have been exploited against targeted individuals."
urgent: true
cves: ["CVE-2026-145459"]
quick: true
status: "On CISA's exploited list since December 22. Federal deadline: December 25."
advisory: {"title": "About the security content of iOS 27.3.1 and iPadOS 27.3.1 - Apple Support", "url": "https://support.apple.com/en-us/150281", "source": "support.apple.com"}
beat: "flaw"
update_of: "2026-12-22-0352-apple-patches-iphone-and-ipad-flaw-that-may-have-been-exploi"
sources:
  - {"title": "CISA adds Apple iOS and iPadOS to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-145459", "source": "CISA KEV"}
  - {"title": "About the security content of iOS 27.3.1 and iPadOS 27.3.1 - Apple Support", "url": "https://support.apple.com/en-us/150281", "source": "support.apple.com"}
---
