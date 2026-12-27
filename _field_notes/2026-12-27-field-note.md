---
layout: field_note
title: "Warn Staff About FaceStealer's Fake audio-fix Video Call Lure"
date: 2026-12-27
summary: "Warn staff about the FaceStealer video-call lure, update Apache MINA SSHD, and switch off SkyGlue on checkouts."
description: "Warn staff about the FaceStealer video-call lure, update Apache MINA SSHD, and switch off SkyGlue on checkouts."
---

## Today's Field Note
The Wall Street Journal reported on December 25 that North Korean hackers compromised at least five Binance employees' computers. It says their FaceStealer operation stole files from over 1,400 victims. The reported lure is a video call that asks the target to install software to fix audio, so staff awareness is today's main control.

## Today's Action
- **Staff on video calls:** Tell staff that a video call asking them to install software to fix audio is the reported FaceStealer lure, even from a familiar face. Isolate any machine whose user complied, and rotate its passwords and keys from a clean device. ([full story](/wire/2026/12/26/2208-north-korean-hackers-breached-binance-staff-computers-wsj-re/))
- **Apache MINA SSHD:** Apache disclosed five flaws on December 26. One may let attackers with no login take down servers by exhausting memory. Update to 2.21.0, or to 3.0.0-M8 if you run a 3.0.0 milestone, and ask vendors of products that bundle it for fixed builds. ([full story](/wire/2026/12/27/0002-apache-mina-sshd-fixes-five-flaws-including-pre-auth-memory/))
- **SkyGlue on checkout pages:** Supré says more than 32,000 customers may have had card details skimmed through this third-party monitoring script between November 10 and December 24. Switch SkyGlue off, as Supré did, then review every other checkout script and remove any you don't need. ([full story](/wire/2026/12/26/1537-supr-says-over-32-000-customers-card-details-may-have-been-s/))
- **Users in Japan:** Japan's Digital Agency says intruders in two Mynaportal-linked systems may have exposed the names and addresses of about 300,000 people. It warns the data may feed impersonation and phishing emails, so warn your users. ([full story](/wire/2026/12/26/2136-mynaportal-systems-breach-may-have-exposed-about-300-000-peo/))
- **Backups:** NUIST told staff on December 25 that ransomware had encrypted files at several Chinese universities beyond recovery. Keep backups on offline or offsite media, and disconnect backup drives after each run. ([full story](/wire/2026/12/27/1348-nuist-says-ransomware-left-files-unrecoverable-at-several-un/))

## CISA Deadlines

Exploited flaws that U.S. federal agencies must fix in the next few days. A fair yardstick for everyone else.

- **Wednesday, December 30:** Adobe Experience Manager (CVE-2025-54249), Grafana (CVE-2025-4123), Liferay Portal and DXP (CVE-2024-25608), Google Chromium (CVE-2024-3157)

## Sources

The reporting this post draws on:

- [WebRTC Skimmer May Have Stolen 32,000+ Supré Customers’ Credit Card Data](https://thehackernews.com/2026/12/webrtc-skimmer-may-have-stolen-32000.html) (The Hacker News)
- [JPN: My Number data from 300,000 accounts possibly leaked in cyberattack](https://databreaches.net/2026/12/26/jpn-my-number-data-from-300000-accounts-possibly-leaked-in-cyberattack/) (DataBreaches.net)
- [North Korean crypto hacks are reportedly powered by AI and social engineering](https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/) (TechCrunch)
- [SSHD Downloads — Apache MINA](https://mina.apache.org/sshd-project/downloads.html) (mina.apache.org)
- [Research data at several Chinese universities lost forever to ransomware, emergency campus notice says](https://databreaches.net/2026/12/27/research-data-at-several-chinese-universities-lost-forever-to-ransomware-emergency-campus-notice-says/) (DataBreaches.net)
- [Supré customers' card details stolen by hackers in six-week mass skimming attack - ABC News](https://www.abc.net.au/news/2026-12-24/supre-card-details-skimming-attack/107535746) (abc.net.au)
- [マイナポータルで個人情報漏えいの可能性、約30万人の住所など 一部マイナンバーも - Impress Watch](https://www.watch.impress.co.jp/docs/news/2168095.html) (watch.impress.co.jp)
- [North Korean hackers breached two Binance executives' computers before separate group stole $6.3 billion: WSJ](https://www.theblock.co/news/regulation/2026-12-26-north-korean-hackers-breached-two-binance-executives-computers-before-separate-group-stole-6-3-billion-wsj-457856) (theblock.co)

*The lure can arrive as a familiar face asking you to fix your audio.*

## Related

- [Stolen Fireworks AI Key Let Attackers Trojanize a Claude Code Extension](/field-notes/2026/11/15/field-note/)
- [TeamCity Exploited and CISA Gives a 3-Day Deadline on Three KEV Flaws](/field-notes/2026/08/06/field-note/)
- [Stolen Fireworks AI Key Trojanized Anthropic's Official Claude Code Extension](/2026/11/15/issue-021/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)


---

*Daily field notes, weekly Issues. Follow [@itsalreadywhen](https://x.com/itsalreadywhen) or subscribe via RSS.*