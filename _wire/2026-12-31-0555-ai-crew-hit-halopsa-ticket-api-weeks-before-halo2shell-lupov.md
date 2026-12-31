---
layout: wire
title: "AI Crew Hit HaloPSA Ticket API Weeks Before Halo2Shell, Lupovis Says"
date: 2026-12-31 05:55:39 +00:00
summary: "Lupovis says an AI agent harness called Numa created tickets without logging in on one company's hosted HaloPSA tenant on December 3, 24 days before Halo2Shell went public. Lupovis says the crew never sent the fields Halo2Shell needs, and it has no evidence the crew knew of the flaw. Halo, which has confirmed limited exploitation of Halo2Shell, advises keeping unauthenticated functions disabled as a precaution."
description: "Lupovis says an AI agent harness called Numa created tickets without logging in on one company's hosted HaloPSA tenant on December 3, 24 days before Halo2Shell went public. Lupovis says the crew never sent the fields Halo2Shell needs, and it has no evidence the crew knew of the flaw. Halo, which has confirmed limited exploitation of Halo2Shell, advises keeping unauthenticated functions disabled as a precaution."
action: "Update HaloPSA to 2.250.115, or beta builds to 2.264.9. Then search ticket summaries and details since December 1, 2026, for \"numa\" or \"authorized assessment\"."
post_line: "Lupovis saw anonymous ticket creation on one hosted HaloPSA tenant on December 3, but no sign the crew knew the flaw."
urgent: true
cves: ["CVE-2026-160777"]
quick: true
status: ""
advisory: {"title": "Lupovis - Blog", "url": "https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before", "source": "lupovis.io"}
beat: "flaw"
update_of: "2026-12-28-2044-halo-says-attackers-now-exploiting-self-hosted-halopsa-serve"
sources:
  - {"title": "AI-Assisted Hackers Abused HaloPSA Ticket API Weeks Before Halo2Shell Disclosure", "url": "https://thehackernews.com/2026/12/ai-assisted-hackers-abused-halopsa.html", "source": "The Hacker News"}
  - {"title": "Lupovis - Blog", "url": "https://www.lupovis.io/blog/halo2shell-numa-anonymous-tickets-24-days-before", "source": "lupovis.io"}
---
