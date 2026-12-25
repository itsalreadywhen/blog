---
layout: wire
title: "Microsoft Says Windows Shares Samba's SMB Signing Flaw"
date: 2026-12-25 13:31:42 +00:00
summary: "Microsoft has confirmed that Windows 11 and Windows Server carry an SMB signing flaw Samba fixed on December 10. An attacker who can intercept a session signed with AES-GMAC can forge traffic and read, change or delete files the user can access, without a server account. As of December 25, Microsoft was developing a patch and was not aware of exploitation."
description: "Microsoft has confirmed that Windows 11 and Windows Server carry an SMB signing flaw Samba fixed on December 10. An attacker who can intercept a session signed with AES-GMAC can forge traffic and read, change or delete files the user can access, without a server account. As of December 25, Microsoft was developing a patch and was not aware of exploitation."
action: "Update Samba to 4.25.3, 4.24.10 or 4.23.14, first making sure AES-128-GMAC is not the only configured signing algorithm. Until Microsoft's patch ships, require SMB encryption on Windows; it cuts off pre-SMB 3.0 clients."
post_line: "Interceptors of AES-GMAC-signed sessions can forge traffic to read, change or delete files without a server account."
urgent: false
cves: ["CVE-2026-126983"]
quick: true
status: ""
beat: "flaw"
sources:
  - {"title": "In Other News: RSA Quantum Research, Polish Energy Firms Hacked, Unpatched Windows SMB Flaw", "url": "https://www.securityweek.com/in-other-news-rsa-quantum-research-polish-energy-firms-hacked-unpatched-windows-smb-flaw/", "source": "securityweek.com"}
  - {"title": "Microsoft Warns of Unpatched SMB Flaw That Defeats Signing in Windows 11 and Windows Server", "url": "https://thehackernews.com/2026/12/microsoft-warns-of-unpatched-smb-flaw.html", "source": "thehackernews.com"}
---
