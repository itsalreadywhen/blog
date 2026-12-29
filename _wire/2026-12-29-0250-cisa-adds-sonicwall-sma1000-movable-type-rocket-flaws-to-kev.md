---
layout: wire
title: "CISA Adds SonicWall SMA1000, Movable Type, Rocket Flaws to KEV"
date: 2026-12-29 02:50:44 +00:00
summary: "CISA added three flaws to its Known Exploited Vulnerabilities catalog on December 28, 2026, with a December 31 federal deadline. Most pressing is CVE-2026-152654 in SonicWall SMA1000 firmware 12.4.x, where anyone reaching the management interface can read the configuration and change security settings, and may take over the operating system if SSH is reachable. CVE-2026-139968 may let attackers run Perl code on Six Apart Movable Type. CVE-2026-155261 could let them use Rocket Terminal Emulator Web Edition 10.* as a proxy into otherwise unreachable hosts. None needs a login, so internet-facing instances come first."
description: "CISA added three flaws to its Known Exploited Vulnerabilities catalog on December 28, 2026, with a December 31 federal deadline. Most pressing is CVE-2026-152654 in SonicWall SMA1000 firmware 12.4.x, where anyone reaching the management interface can read the configuration and change security settings, and may take over the operating system if SSH is reachable. CVE-2026-139968 may let attackers run Perl code on Six Apart Movable Type. CVE-2026-155261 could let them use Rocket Terminal Emulator Web Edition 10.* as a proxy into otherwise unreachable hosts. None needs a login, so internet-facing instances come first."
action: "Check whether you run SonicWall SMA1000, Movable Type or RTE Web, apply each vendor's mitigations by December 31, check for prior compromise, and stop using any product without available mitigations."
post_line: "No login needed for any of the three; the SonicWall SMA1000 flaw may allow OS takeover where SSH is reachable."
urgent: true
cves: ["CVE-2026-152654", "CVE-2026-139968", "CVE-2026-155261"]
beat: "flaw"
sources:
  - {"title": "CISA Adds Three Known Exploited Vulnerabilities to Catalog", "url": "https://www.cisa.gov/news-events/alerts/2026/12/28/cisa-adds-three-known-exploited-vulnerabilities-catalog", "source": "CISA Advisories"}
  - {"title": "CISA adds SonicWall SMA1000 Appliances to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-152654", "source": "CISA KEV"}
  - {"title": "CISA adds Six Apart Movable Type to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-139968", "source": "CISA KEV"}
  - {"title": "CISA adds Rocket Software Rocket Terminal Emulator to its exploited list (1 CVE)", "url": "https://www.cisa.gov/known-exploited-vulnerabilities-catalog?field_cve=CVE-2026-155261", "source": "CISA KEV"}
---
