---
layout: wire
title: "Foxit Says Breach Reached eSign and Foxit Account, Not Yet Contained"
date: 2027-01-02 16:33:02 +00:00
summary: "Foxit found unauthorized activity in eSign, Foxit Account and certain internal systems beyond Admin Console. Identity provider credentials for 4,500 to 5,000 organizations may have been exposed, and certain sign-in tokens were accessed. At least 114 organizations reported actual or attempted misuse. As of a January 2 report, the incident was not fully contained, and Foxit had no evidence eSign or eSign Genie passwords were compromised."
description: "Foxit found unauthorized activity in eSign, Foxit Account and certain internal systems beyond Admin Console. Identity provider credentials for 4,500 to 5,000 organizations may have been exposed, and certain sign-in tokens were accessed. At least 114 organizations reported actual or attempted misuse. As of a January 2 report, the incident was not fully contained, and Foxit had no evidence eSign or eSign Genie passwords were compromised."
action: "Delete all Foxit directory sync secrets; replace affected identity provider credentials; change Foxit Account, eSign and eSign Genie passwords, and reused ones (tokens may persist). eSign API: rotate keys and tokens; contact Foxit before reconnecting."
post_line: "IdP credentials of up to 5,000 organizations may be exposed; at least 114 reported actual or attempted misuse."
urgent: true
cves: []
quick: true
status: ""
beat: "attack"
update_of: "2027-01-01-1240-foxit-tells-admin-console-customers-to-revoke-microsoft-entr"
sources:
  - {"title": "Foxit Breach May Have Exposed Identity Provider Credentials for Up to 5,000 Organizations", "url": "https://thehackernews.com/2027/01/foxit-breach-may-have-exposed-identity.html", "source": "The Hacker News"}
  - {"title": "Foxit Security Advisories & Updates", "url": "https://www.foxit.com/support/security-advisories/", "source": "foxit.com"}
---
