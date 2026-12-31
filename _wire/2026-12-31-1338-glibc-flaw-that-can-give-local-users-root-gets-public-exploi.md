---
layout: wire
title: "glibc Flaw That Can Give Local Users Root Gets Public Exploit Code"
date: 2026-12-31 13:38:37 +00:00
summary: "Wakefield's Ozgun Kultekin released exploit code on December 30 for a glibc flaw that can let a local user gain root via setuid programs such as su, Tenable reports. It needs local access and installed translation files, which su and umount ship on RHEL and its rebuilds. Kultekin reports root on 16 test setups, including Debian, Ubuntu and Rocky Linux, some after many attempts."
description: "Wakefield's Ozgun Kultekin released exploit code on December 30 for a glibc flaw that can let a local user gain root via setuid programs such as su, Tenable reports. It needs local access and installed translation files, which su and umount ship on RHEL and its rebuilds. Kultekin reports root on 16 test setups, including Debian, Ubuntu and Rocky Linux, some after many attempts."
action: "Update glibc: Debian 12 and 13, Ubuntu 22.04, 24.04, 26.04 and 26.10, and RHEL 8 through 10 have fixes. Ubuntu 16.04, 18.04, 20.04 and RHEL 6 and 7 were listed affected December 30."
post_line: "Needs a local user and translation files, which RHEL and its rebuilds ship with su and umount."
urgent: true
cves: ["CVE-2026-136270"]
quick: true
status: ""
advisory: {"title": "oss-sec: The GNU C Library security advisories update for 2026-12-08", "url": "https://seclists.org/oss-sec/2026/q4/1033", "source": "oss-security"}
beat: "flaw"
sources:
  - {"title": "glib*hit, ConfusedTCP, BunkerBuster and RootRelic: Frequently asked questions about four Linux vulnerabilities", "url": "https://www.tenable.com/blog/glibhit-confusedtcp-bunkerbuster-and-rootrelic-frequently-asked-questions-about-four-linux", "source": "Tenable"}
  - {"title": "oss-sec: The GNU C Library security advisories update for 2026-12-08", "url": "https://seclists.org/oss-sec/2026/q4/1033", "source": "oss-security"}
  - {"title": "glibc local root bug, CVE-2026-136270 · Wakefield", "url": "https://wakefield.co/research/glibc-local-privilege-escalation", "source": "wakefield.co"}
---
