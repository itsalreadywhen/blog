---
layout: field_note
title: "Linux Kernel Root Flaw Gets a Fix as North Korean npm Typosquats Spread"
date: 2026-07-04
summary: "A local-root Linux kernel flaw (CVE-2026-46242) now has a fix and hits Android, while North Korea's npm typosquats keep bleeding developer secrets."
description: "A local-root Linux kernel flaw (CVE-2026-46242) now has a fix and hits Android, while North Korea's npm typosquats keep bleeding developer secrets."
---

## Today's Field Note
Two things earned attention today, and both are the kind that turn into someone else's bad week. Bad Epoll (CVE-2026-46242) is a Linux kernel local privilege escalation that takes an unprivileged user to root across desktops, servers, and Android. A patch exists, which means the clock started the moment it dropped, and privilege escalation is the second half of nearly every intrusion chain you will investigate this quarter. Separately, JFrog flagged more North Korea-linked npm typosquats ("rollup-packages-polyfill-core" and "rollup-runtime-polyfill-core") cloning "rollup-plugin-polyfill-node" down to the metadata, aimed squarely at developer credentials and CI secrets. The kernel bug is your infrastructure exposure; the npm packages are your supply chain exposure. Handle both before someone chains them.

## Today's Action
- Inventory Linux and Android assets, then prioritize CVE-2026-46242 patching on multi-user hosts, build servers, and anything exposing shell access to untrusted users.
- Where you cannot patch immediately, tighten local access and watch for unexpected privilege transitions and abnormal epoll-related activity.
- Block and purge "rollup-packages-polyfill-core" and "rollup-runtime-polyfill-core" from registries, lockfiles, and developer machines; confirm you use "rollup-plugin-polyfill-node".
- Rotate any developer, npm token, and CI secrets on machines that touched the malicious packages, and review outbound connections from build agents.
- Add both malicious package names to your dependency allowlist/denylist controls so they cannot reappear in a future install.

## Resources

Official NVD records for each CVE above, plus a search of the public SigmaHQ rule repository. A new CVE often has no detection rule yet, so an empty search is normal.

- **CVE-2026-46242**: [NVD advisory](https://nvd.nist.gov/vuln/detail/CVE-2026-46242) · [Search SigmaHQ for detection rules](https://github.com/SigmaHQ/sigma/search?q=CVE-2026-46242)

## Sources

The reporting this post draws on:

- [New "Bad Epoll" Linux Kernel Flaw Lets Unprivileged Users Gain Root, Hits Android](https://thehackernews.com/2026/07/new-bad-epoll-linux-kernel-flaw-lets.html) (The Hacker News)
- [North Korea-Linked npm Packages Mimic Rollup Polyfills to Steal Developer Secrets](https://thehackernews.com/2026/07/north-korea-linked-npm-packages-mimic.html) (The Hacker News)

*Root is just a bug someone else patched slower than you.*

## Related

- [North Korea Drained $351.6M From Bitget](/field-notes/2026/09/25/field-note/)
- [Stolen Fireworks AI Key Let Attackers Trojanize a Claude Code Extension](/field-notes/2026/11/15/field-note/)
- [Russia Targets Signal Backups While AI Runs the Malware](/2026/06/29/issue-001/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
