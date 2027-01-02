---
layout: wire
title: "Zapier Says Intruder Used Staff Account to Query Customer Data in Looker"
date: 2027-01-02 01:36:28 +00:00
summary: "Zapier, still investigating, said on December 31, 2026 that an intruder used a team member's account to query customer records and Zap configuration data in its Looker analytics tool from March 30 to July 27, 2026. Credentials typed directly into Zap steps should be treated as exposed. Zapier said it had no evidence App Connections credentials were affected. Names, emails, hashed passwords and some support ticket content were queried."
description: "Zapier, still investigating, said on December 31, 2026 that an intruder used a team member's account to query customer records and Zap configuration data in its Looker analytics tool from March 30 to July 27, 2026. Credentials typed directly into Zap steps should be treated as exposed. Zapier said it had no evidence App Connections credentials were affected. Names, emails, hashed passwords and some support ticket content were queried."
action: "Find every credential typed into Zap steps, including paused or deleted Zaps; the cleanup tool skips deleted Zaps and older versions. Rotate them, move Zaps to App Connections before revoking old keys; audit third-party logs."
post_line: "Zapier says credentials typed directly into Zap steps should be treated as exposed; hashed passwords were also queried."
urgent: false
cves: []
quick: true
status: ""
beat: "attack"
sources:
  - {"title": "Security Bulletin December 31, 2026: Unauthorized access to internal analytics tool", "url": "https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool", "source": "help.zapier.com"}
---
