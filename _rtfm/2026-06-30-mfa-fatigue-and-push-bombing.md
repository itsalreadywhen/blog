---
layout: rtfm
title: "MFA Fatigue and Push-Bombing"
date: 2026-06-30
summary: "Push-based MFA was supposed to kill phishing and credential reuse, but by turning authentication into a single fatigued tap, it became a new attack surface, and NIST has been quietly telling you to fix it for years."
description: "Push-based MFA was supposed to kill phishing and credential reuse, but by turning authentication into a single fatigued tap, it became a new attack surface, and NIST has been quietly telling you to fix it for years."
framework: "NIST SP 800-63B-4 — Digital Identity Guidelines: Authentication and Authenticator Management"
framework_url: "https://csrc.nist.gov/pubs/sp/800/63/b/4/final"
---

We bolted push notifications onto authentication because passwords were a disaster and SMS one-time codes were worse, and for a brief, hopeful moment it looked like we'd solved something. Then attackers discovered that a button which says *Approve* will, given enough requests at 3 a.m., eventually get pressed. The control we deployed to stop credential theft became a control that launders credential theft into account takeover, one weary thumb at a time. This is not a failure of the technology so much as a failure to read the manual that shipped with it.

## The Standard

NIST's authentication guidance is SP 800-63B, and in July 2025 it was replaced by SP 800-63B-4, *Digital Identity Guidelines: Authentication and Authenticator Management*. It still does not contain a control called "push MFA." What it defines are *authenticators*, grouped by Authenticator Assurance Level (AAL), with requirements for phishing resistance, replay resistance, and what it calls "authentication intent." Revision 4 is also the first to deal with push fatigue by name, and it does not leave much room for the bare approval prompt.

Three concepts matter here, and almost nobody implementing push notifications reads them.

The first is **out-of-band authentication**, the category a phone-app prompt falls into. 800-63B-4 describes a method that shows the user a request on the second device and simply asks for approval, and says it is "no longer considered acceptable," because it invites users to approve without checking anything. It names the failure directly: "authentication fatigue" attacks, where an attacker fires off request after request until the user approves one to make the annoyance stop. Instead, the guidelines require a secret to be *transferred* between the login screen and the second device, so the user has to actively take part in the session they are approving. Showing the user a short list of numbers to pick from does not count, because the right one can be guessed. Verifiers that send push notifications should also limit how many they send since the last successful login.

The second is **phishing resistance**. 800-63B-4 defines it as the protocol's ability to keep authentication secrets away from an impostor verifier "without relying on the vigilance of the claimant," and it requires cryptographic authentication to get there. Anything that involves manually entering or relaying an authenticator output, which includes out-of-band and one-time-code authenticators, is explicitly *not* phishing-resistant, because a fake login page can simply relay it. WebAuthn/FIDO2 qualifies by binding the credential to the site's origin. Phishing resistance is required at AAL3, and at AAL2 a phishing-resistant option must at least be available.

The third is **authentication intent**: the claimant has to respond explicitly to each authentication request, so an authenticator can't be used without their knowledge. Intent tells you that someone deliberately said yes. It does not tell you they knew what they were saying yes to, and that gap is the whole attack. The standard, in other words, has told you the simple push prompt was weak, and the current revision now says so in as many words. You shipped it anyway because the UX was clean.

## Where It Breaks Down

The failures are specific and they repeat across organizations like a liturgy.

**Simple approve/deny with no context.** The dominant deployment pattern is a single prompt: *Sign-in request: Approve / Deny*. No number to match, no location, no application name, no request count. The user has been trained by hundreds of legitimate prompts to treat the button as a speed bump. Attackers who have already harvested the password (via a reverse proxy phishing kit, credential stuffing, or an infostealer dump) simply replay the login and wait. This is **push-bombing** (or MFA fatigue): fire the authentication attempt repeatedly until the prompt becomes an annoyance the user dismisses by approving it.

**No rate limiting on push generation.** Many IdP configurations will happily emit a push notification on every authentication attempt with no throttling, no exponential backoff, and no lockout after N rejected or unanswered prompts. The attacker controls the volume. The user controls only their patience, which is finite.

**Self-service enrollment with no binding integrity.** 800-63B-4 requires that binding a new authenticator take authentication at the assurance level the new authenticator will be used for (or the account's current maximum, if that is lower), and that the subscriber be notified through a separate channel. In practice, enrollment frequently happens over the same weak first factor it's supposed to strengthen: a user with a phished password enrolls the *attacker's* device because the enrollment flow only re-verified the password. Now the second factor belongs to the adversary, permanently, and the legitimate user never sees a prompt.

**Fallback paths that defeat the control entirely.** The strong factor is push; the fallback is SMS OTP, or worse, an email magic link, or a help-desk reset with knowledge-based verification. Attackers don't attack your strongest authenticator. They attack the weakest one you'll accept, and 800-63B-4's whole AAL model collapses the moment a high-assurance session can be established through a low-assurance recovery flow.

**Conflating "we have MFA" with AAL2 or AAL3.** Organizations check the MFA box for compliance and assume they've reached an assurance level. Under 800-63B-4, a bare approve/deny push prompt is no longer an acceptable out-of-band method at all, and even a properly built out-of-band authenticator is categorically not phishing-resistant, so it can never reach AAL3. The audit said "MFA: yes." The threat model didn't care.

**No telemetry on prompt rejection.** A user who declines five prompts in two minutes is a screaming signal. Most deployments log the eventual *approval* and discard the pattern of preceding denials. The single most valuable detection signal for push-bombing is routinely thrown on the floor.

## Doing It Right

You do not need to rip everything out tomorrow. You need to stop treating the bare prompt as adequate and start aligning to what 800-63B-4 actually asks for.

**Move to phishing-resistant authenticators wherever you can.** This means FIDO2/WebAuthn, bound to the relying party's origin: hardware security keys or device-bound platform authenticators backed by a TPM or secure enclave. Synced passkeys are phishing-resistant too and are a big step up from push, but 800-63B-4 keeps them out of AAL3 because their private keys can be exported; AAL3 needs a key that never leaves the device. For privileged accounts, administrators, and anything touching identity infrastructure itself, this is not optional. It is the point.

**If you must run push, run number matching, properly.** Number matching forces the user to read a value from the login screen and type it into the prompt. That transfer of a secret is exactly what 800-63B-4 now requires of out-of-band authenticators, and it breaks pure-volume push-bombing. A "pick the right number from three" screen does not count; the standard says a short list can be guessed. Pair it with **contextual display**: application name, geographic location, IP, and a visible count of recent attempts. Context is what lets a tired human make the decision the standard assumes they're making.

**Rate-limit and backoff on the verifier side.** Cap push generation per account per interval. Implement exponential backoff. After a threshold of denied or ignored prompts, lock the authentication flow and require step-up or administrative intervention, not another prompt. 800-63B-4 says push verifiers should limit how many notifications they send since the last successful login, on top of its general rate-limiting requirements.

**Fix enrollment and recovery to match the assurance you claim.** Binding a new authenticator should require authentication at the assurance level that authenticator will be used for, as 800-63B-4 requires, plus a notification to the user; for an account that already has MFA, a password alone is not enough. Recovery flows must not establish a session at a higher AAL than the recovery method's own assurance. Kill KBA; 800-63B-4 forbids prompting for it. Route account recovery through verified, supervised channels for high-value accounts. The recovery path is the real authenticator; treat it that way.

**Instrument prompt rejection and surface it.** Feed denied-prompt patterns, impossible-travel signals, and prompt-storm bursts into your SIEM or ITDR tooling. Alert on the burst before it becomes the breach. The fatigue attack has a loud, recognizable signature *before* the fatal approval, if anyone is looking.

**Bind sessions and shorten their reach.** Pair strong authentication with token binding, conditional access policies keyed to device posture, and aggressive re-authentication for sensitive operations. A phished session token is its own attack class; phishing-resistant login means nothing if the resulting bearer token roams freely for thirty days.

## The Push You Shouldn't Approve

Push-based MFA didn't fail because it was a bad idea. It failed because we deployed the convenient version, declared victory, and stopped reading at the part of 800-63B that explains why the convenient version doesn't work. The guidance was on the table the whole time. The control became the thing it was meant to prevent precisely because we optimized for the tap and not for the intent behind it.

You will read this, agree with all of it, and the bare approve/deny prompt will still be live in production next quarter because someone in another meeting decided number matching "adds friction." It does. That's the friction doing its job. The attackers already know your users will tap the button. The only open question is when.

*Approve / Deny. You already know which one they'll press.*

## Related

- [Identity Is the New Perimeter](/rtfm/2026/09/23/identity-is-the-new-perimeter/)
- [The Human Factor: Security Awareness That Isn't Theater](/rtfm/2026/08/26/the-human-factor-security-awareness-that-isn-t-theater/)
- [SIM Cards, Gym Bots, and a Polish Turbine That Stopped Turning](/2026/08/16/issue-009/)

More: [Issues](/) · [Field Notes](/field-notes/) · [RTFM](/rtfm/)
