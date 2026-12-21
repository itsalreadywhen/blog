---
layout: wire
title: "Samba Fixes Flaws Allowing Domain Takeover, Some Without a Login"
date: 2026-12-21 01:30:05 +00:00
summary: "Samba fixed a long list of flaws on December 17, 2026, several allowing Active Directory domain takeover. One, also affecting standalone servers and domain members, lets anonymous clients read server memory by default; reporters stole password hashes and DC machine passwords. Two others let unauthenticated clients corrupt AD DC LDAP server memory, possibly running code as root. Some LDAP takeover bugs need only an ordinary or computer account."
description: "Samba fixed a long list of flaws on December 17, 2026, several allowing Active Directory domain takeover. One, also affecting standalone servers and domain members, lets anonymous clients read server memory by default; reporters stole password hashes and DC machine passwords. Two others let unauthenticated clients corrupt AD DC LDAP server memory, possibly running code as root. Some LDAP takeover bugs need only an ordinary or computer account."
action: "Upgrade Samba to 4.25.4, 4.24.11 or 4.23.15, or apply the posted patches. If you suspect exploitation, also change affected passwords, domain controller machine passwords and krbtgt twice."
post_line: "One flaw also hits standalone servers, needs no login by default, and let reporters steal password hashes."
urgent: false
cves: ["CVE-2026-125632", "CVE-2026-125636", "CVE-2026-135112", "CVE-2026-142144", "CVE-2026-135115", "CVE-2026-135113", "CVE-2026-142149", "CVE-2026-142146", "CVE-2026-142145", "CVE-2026-142147", "CVE-2026-154253", "CVE-2026-154254"]
quick: true
status: ""
advisory: {"title": "Samba 4.25.4 - Release Notes", "url": "https://www.samba.org/samba/history/samba-4.25.4.html", "source": "samba.org"}
beat: "flaw"
sources:
  - {"title": "Samba 4.25.4 - Release Notes", "url": "https://www.samba.org/samba/history/samba-4.25.4.html", "source": "samba.org"}
  - {"title": "Samba - Security Announcement Archive", "url": "https://www.samba.org/samba/security/CVE-2026-125632.html", "source": "samba.org"}
---
