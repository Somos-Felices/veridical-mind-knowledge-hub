# Real-time avatar and bilingual voice — owner decision and execution boundary

**Decision date:** 22 December 2026 (Asia/Kolkata).  
**Owner:** Cristian José Núñez Gana.  
**Technical execution owner:** Yashas Sadananda.  
**Status:** Authorized scope recorded; implementation not yet started.  
**Supersedes:** 19 December synthetic-only voice/avatar restrictions only to the narrow extent specified below.

## 1. Decision

Build a real-time conversational avatar for Cristian in parallel with P0. Use only Cristian's own Spanish/English voice recordings and his own video footage to create his bilingual voice clone/avatar. Use the existing paid HeyGen account for the avatar through a secure team/API access route if used; never request or use the account password. The voice clone may be held in an account under Cristian's name or the company, consistent with the 21 December company-account direction.

The avatar must answer only from the 38-record owner-approved scope and apply the existing A/B/C controls:
- A — grounded answers with required evidence.
- B — qualified answers that separate established facts from missing/uncertain information.
- C — clean abstention; no generation or downstream media.

Evaluation questions must be run through the avatar so the team can review the voice/video experience. The initial permitted audience is Cristian and his mother only. No external users or sharing.

## 2. Narrow supersession of earlier voice/avatar decisions

The 22 December written authorization supersedes the 19 December rules that prohibited participant footage/voice uploads and required Cristian alone to create and verify his own clone, but only for:
- Cristian's own authorized recordings and footage;
- creation of Cristian's own Spanish/English voice clone and avatar;
- the stated internal testing by Cristian and his mother.

All other participant/identity, audience, source, processing, privacy, budget and release restrictions remain in force. No other identity is enabled.

## 3. Roles and implementation ownership

- **Yashas:** owns agent/service selection, account and API configuration, provider integration, source-gated agent implementation, end-to-end testing, operational documentation and cost tracking. The owner is not expected to perform the technical setup.
- **Cristian:** source/identity owner, media rights holder, final P0 acceptance authority, emergency shutdown/restart authority, and required purchaser/budget approver under the existing spend rule.
- **Cristian's mother:** first internal avatar tester only; not an independent P0 reviewer.
- **Independent bilingual reviewer:** remains separate; responsible for Q43 and 14 language reviews after written confidentiality acceptance.

If an existing owner HeyGen workspace is used, obtain only a scoped team role or API credential through a secure channel. Do not request a password. Future provider infrastructure/accounts should follow the 21 December company-account direction (Veridical Mind SpA; owner retains primary credentials).

## 4. Source, generation and media controls

- Use only the exact 38-record register: 28 BIO and 10 testimonies. The approval is not operational until the IDs, versions, hashes, locators and Qdrant point mapping are reconciled.
- The 21 pending records and all excluded records remain inaccessible to the avatar.
- The 22 December media authorization does not itself authorize hosted LLM processing of private source records or raw source text. The 19 December local/synthetic-only LLM restriction remains binding unless separately changed in writing.
- Keep source retrieval and answerability controls in Core. The avatar/media layer presents the authorized Core answer; it must not independently answer or bypass A/B/C.
- Category C suppresses LLM generation and every downstream TTS/avatar call.
- Keep raw audio/video out of persistent application logs and session storage. Apply the existing session and deletion policy.
- No other person's audio, likeness, footage, testimony or identity may be introduced.
- Review HeyGen/ElevenLabs processing, storage, training, retention and deletion terms before using the services with participant media or derived answer text. Use minimum required data and approved secure secrets.

## 5. Provider and budget controls

- HeyGen: use Cristian's existing paid account as authorized, subject to secure scoped access and a current terms/data-handling check. The existence of an account does not prove API/real-time feature entitlement or usage allowance.
- ElevenLabs: evaluate and configure for the intended bilingual voice-clone/TTS flow. Verify plan and voice-cloning entitlements and data terms before any paid activation or participant-media transfer.
- Agent: implement the source-bound conversation and A/B/C pipeline; keep private-source LLM processing local under the existing rule.
- Yashas owns the setup work; do not ask Cristian to configure the tools.
- The existing project allocation is the planning envelope for the initial one-person setup, subject to verifying its remaining balance and the owner's binding purchase controls.
- No new plan, credits, upgrade or provider purchase without a written itemized estimate and Cristian's written approval per item. If additional spend is needed beyond the available allocation, provide the incremental cost breakdown and request the required transfer/approval first.

## 6. Dates and release boundaries

| Date / window | Target | Status |
|---|---|---|
| Through 3 Jan 2027 | Yashas unavailable for active implementation during family travel | Availability constraint |
| Week of 4 Jan 2027 | Resume active work; provision/configure stack; resume P0 and avatar in parallel | Planned |
| Week of 11–15 Jan 2027 | First internal real-time avatar demo for Cristian and his mother | Engineering target, not owner-confirmed commitment |
| 31 Jan 2027 | P0 owner disposition target | Owner-approved target from 21 Dec |
| External beta | No date | Not authorized; separate release gates apply |

The earlier proposed March voice/avatar evaluation date is superseded for the newly authorized Cristian-specific internal avatar demo. This does not move the P0 acceptance date or authorize external release.

## 7. Definition of first-demo readiness

The first demo should demonstrate:
1. Real-time avatar interaction with the agent.
2. Cristian's authorized voice in Spanish first and English second; natural Chilean Spanish remains the target.
3. Responses restricted to the exact approved 38-record scope.
4. Grounded A, qualified B and clean C behaviour; no media for C.
5. End-to-end voice/video evaluation questions, with expected labels/answers protected from leakage or tuning on the locked P0 holdout.
6. Safe turn-taking, interruption/cancellation, error handling and text fallback.
7. Internal access limited to Cristian and one separate mother tester identity.
8. No cross-session personal memory and no raw audio/video retention beyond provider-approved transient processing.

A working demo does not equal P0 acceptance, production deployment, external beta readiness or approval for other identities.

## 8. Current implementation state

The Core/Investor code foundation exists, but the real provider path is not live:
- Core PRs #77–#81 are merged; latest Core main is b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82. The #81 PR head passed 638 tests and Secret Scan.
- Investor PRs #23–#24 are merged; latest Investor main is 247f65c2afb267fa75c51776ab8342acf39c9b79. The #24 PR head passed 71 tests and Secret Scan.
- The Investor production entrypoint still has no live media provider registered.
- The HeyGen Free public Sandbox and local MeloTTS harness are engineering foundations only; no live provider request or local model-quality run is claimed.
- No real source, Cristian media, voice clone or avatar has been loaded or processed.

See 09_TRACKING/2026-12-22_JANUARY_P0_AND_AVATAR_EXECUTION_PLAN.md and 02_FOUNDER_COMMUNICATIONS/2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md.
