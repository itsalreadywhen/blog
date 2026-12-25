---
layout: wire
title: "Ubuntu Ships Reverted Anacron Builds for Stonking and Tenacious"
date: 2026-12-25 17:16:28 +00:00
summary: "Ubuntu released reverted anacron packages by December 25, 2026 for its Stonking and Tenacious releases. Its Launchpad bug says both shipped the backdoor. The fixes remove code that ran a matching /tmp file as root. Exploiting it generally needs local access and a file matching a hash that may be known only to the backdoor's author. Whether it was used is unknown, researcher Lukasz Olejnik said."
description: "Ubuntu released reverted anacron packages by December 25, 2026 for its Stonking and Tenacious releases. Its Launchpad bug says both shipped the backdoor. The fixes remove code that ran a matching /tmp file as root. Exploiting it generally needs local access and a file matching a hash that may be known only to the backdoor's author. Whether it was used is unknown, researcher Lukasz Olejnik said."
action: "Update anacron to 2.3-50ubuntu1.1 on Ubuntu 26.10 (Stonking) or 2.3-53.1ubuntu1 on Tenacious. On Debian, move any 2.3-46 through 2.3-53 install to 2.3-53.1."
post_line: "Exploits generally need local access and a /tmp file matching a hash that may be known only to the backdoor's author."
urgent: false
cves: ["CVE-2026-159651"]
quick: true
status: ""
advisory: {"title": "Bug #2194102 “backdoor shipped in stonking and tenacious” : Bugs : anacron package : Ubuntu", "url": "https://bugs.launchpad.net/ubuntu/+source/anacron/+bug/2194102", "source": "bugs.launchpad.net"}
beat: "flaw"
update_of: "2026-12-25-0010-anacron-backdoor-trigger-file-grows-past-4-kb-once-fired-res"
sources:
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1327", "source": "oss-security"}
  - {"title": "Google Uncovers Linux Backdoor Hidden in Anacron Package Shipped with Ubuntu and Debian", "url": "https://thehackernews.com/2026/12/google-uncovers-linux-backdoor-hidden.html", "source": "The Hacker News"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1330", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1331", "source": "oss-security"}
  - {"title": "Re: backdoor in upstream anacron since Dec 2025", "url": "https://seclists.org/oss-sec/2026/q4/1332", "source": "oss-security"}
  - {"title": "Bug #2194102 “backdoor shipped in stonking and tenacious” : Bugs : anacron package : Ubuntu", "url": "https://bugs.launchpad.net/ubuntu/+source/anacron/+bug/2194102", "source": "bugs.launchpad.net"}
---
