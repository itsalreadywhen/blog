---
layout: wire
title: "NIST Deprecates P-256 and Ed25519, Bars New Use After 2027"
date: 2027-01-01 03:45:20 +00:00
summary: "NIST on December 30 deprecated P-256, Ed25519 and other curves under 384 bits, and will disallow them for new signatures and key establishment after December 31, 2027; verifying existing signatures remains allowed. RSA and curves P-384 and larger follow, deprecated after 2028. The dates bind where laws, contracts or frameworks adopt NIST guidance. Agencies still see no immediate and widespread threat."
description: "NIST on December 30 deprecated P-256, Ed25519 and other curves under 384 bits, and will disallow them for new signatures and key establishment after December 31, 2027; verifying existing signatures remains allowed. RSA and curves P-384 and larger follow, deprecated after 2028. The dates bind where laws, contracts or frameworks adopt NIST guidance. Agencies still see no immediate and widespread threat."
action: "First mitigate DSA, deprecated Diffie-Hellman groups and pairing-based cryptography, as agencies urge. Then find systems signing or establishing keys with P-256, Ed25519 or other sub-384-bit curves and plan moves to ML-KEM, ML-DSA or SLH-DSA."
post_line: "Verifying existing signatures stays allowed; RSA and curves P-384 and larger become deprecated after 2028."
urgent: false
cves: []
quick: true
status: ""
beat: "government"
update_of: "2026-12-31-0159-us-agencies-name-four-algorithms-for-faster-post-quantum-mig"
sources:
  - {"title": "NSA, CISA Urge Immediate Action on 3 Cryptographic Systems After AI Discoveries", "url": "https://thehackernews.com/2026/12/nsa-cisa-urge-immediate-action-on-3.html", "source": "The Hacker News"}
  - {"title": "Cryptographic Algorithm Transition Timelines", "url": "https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition", "source": "csrc.nist.gov"}
  - {"title": "Transition Timelines - Cryptographic Algorithm Transitions", "url": "https://csrc.nist.gov/projects/crypto-transitions/timelines", "source": "csrc.nist.gov"}
  - {"title": "NIST Deprecates P-256 and Ed25519 With a 2027 Cutoff", "url": "https://postquantum.com/security-pqc/nist-deprecates-p256-ed25519/", "source": "postquantum.com"}
---
