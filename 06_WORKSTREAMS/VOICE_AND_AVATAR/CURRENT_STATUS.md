# Voice and Avatar — Current Status

**Snapshot:** 23 December 2026.

Core has provider-neutral contracts, TTS/LiveAvatar LITE adapters, and a tested synthetic audiovisual orchestrator. Core PR #94 is merged on current main, adding Cristian-only custom-LITE configuration behind independent owner/provider approvals. Investor production remains `provider_not_configured`; no live provider session or synchronized browser conversation is accepted.

## Verification boundary
Core main `e92913983378945f569a67722635c4bd613a923b` and related contract docs; Investor main `4ff68136758be7011ad08a9d12709d607677d0a8`; Core docs BACKEND_READINESS.md and PROVIDER_OPERATIONS.md; Investor docs AVATAR_MEDIA_CONTRACT.md; browser avatar-client.mjs; synthetic adapter tests. Earlier prototype audit and 15 Oct producer spec are historical.

## 20 December 2026 — owner-directed provider comparison and free public-avatar spike

Cristian's 19 December direction is being implemented narrowly:
- Local TTS comparison is documented. MeloTTS is the first local bilingual English/Spanish candidate for a synthetic-only evaluation; Kokoro is a secondary English candidate; Piper is held pending GPL engine and per-voice dataset-license review.
- The owner confirmed an existing paid ElevenLabs workspace and will invite Yashas. Cristian must create and verify his own PVC. Actual seat/API/ZRM eligibility and clone retention terms still need workspace verification; voice cloning itself is not ZRM-eligible. The Core TTS gate remains closed until runtime TTS is demonstrably ZRM-approved.
- The owner confirmed an existing paid HeyGen workspace and will invite Yashas. Standard HeyGen and LiveAvatar are separate subscriptions/credits. Core PR #94 now prepares the Cristian-only custom LiveAvatar LITE configuration with separate approval references; provider switches remain false. Actual LiveAvatar subscription, credits, custom-avatar slot and API entitlement remain unverified.
- No external provider request has been made. The smoke script has not been executed because no API credential/account-plan state is available in repository context. It requires manual confirmation that the account is on the Free plan before `--execute`.

The local TTS comparison has not yet been run on the local Windows runtime; no model weights were downloaded. No quality/latency figures are claimed. The Investor production entrypoint continues to have no enabled media provider.

## 20 December 2026 — local synthetic TTS harness and avatar shutdown boundary

- Core PR #67 now provides an offline-only MeloTTS harness for the fixed synthetic 20-English/20-Spanish prompt set. It does not download weights or BERT models; local execution requires a clean exact upstream checkout, reviewed license/terms, matching EN/ES config/checkpoint hashes and pinned local BERT cache. CI tests use fake models only.
- No model weights were downloaded and no local Windows inference or listening review has been run. No latency/quality score is claimed.
- Core PR #65 remains the dry-run-default HeyGen Free public Sandbox smoke runner. It has not been executed against the provider because account Free-plan status and a local key are not present in repository context.
- ElevenLabs remains disabled. Cristian owns creating and verifying his own clone; Engineering has not uploaded voice or footage.
- Core PR #68 adds request-level emergency shutdown. Investor PR #21 adds a latched emergency shutdown that cancels process-local sessions/jobs and deletes protected media. Cristian controls shutdown and written restart authorization.

## 20 December 2026 — local evaluation harness and owner gates

Core PR #67 provides the offline synthetic MeloTTS runner; it is CI-tested but not run against real local model assets. Execution requires the clean reviewed upstream checkout, reviewed engine/model/BERT licenses and terms, local SHA-matching EN/ES checkpoints/configs, pinned offline BERT cache and speaker keys. The 40 prompts are synthetic; no private testimony, provider, or model-download path is used. No audio quality or latency result is claimed.

Core PR #65 is the dry-run-default public HeyGen Sandbox smoke. It remains unexecuted against the live provider pending manual Free-plan/account verification and a local API credential. Engineering has not uploaded footage or created a participant clone. ElevenLabs remains disabled pending ZRM entitlement and written provider scope; Cristian personally owns his own clone creation and verification.

Core PR #69 and Investor PR #21 provide latched emergency shutdown controls. Cristian owns shutdown and written restart approval.

## Current voice and avatar execution status — 20 December 2026

- Core PR #65: dry-run-default HeyGen LiveAvatar Free public Sandbox smoke runner, synthetic non-speech PCM only, LITE, 120-second cap, no retries and no A/V persistence. It has not been run against a live account because Free-plan status and local API credentials are not available in repository context.
- Core PR #67: offline synthetic MeloTTS evaluation harness for 20 EN and 20 ES prompts. PRs #70 and #71 now require immutable engine/model/BERT revisions, approved license/terms manifest, matching model hashes, complete offline tokenizer and masked-LM weights/shards; it reports whole-process peak RSS and per-language CUDA VRAM. Core PR #72 aligns generation-off config checks and exact 500 ms payload expectations.
- All of these PRs are merged; Core main is cff2eaf766fea20f32336cb07f14463096c6dd0e and CI passed 601 tests with Secret Scan passed.
- No MeloTTS model weights/BERT assets were downloaded and no local inference/listening test has been run. No quality/latency score exists.
- ElevenLabs remains disabled. Cristian owns creating and verifying his own voice clone; Engineering has not uploaded participant audio/footage. ZRM entitlement, company account, provider terms, hard spend ceiling and distinct written approval remain outstanding.
- No participant-specific avatar test, paid plan, cloud purchase or production deployment occurred. Cristian retains emergency shutdown and written restart authority.

## Current session lifecycle and provider state — 20 December 2026

Core PR #74 and Investor PR #22 are merged. Investor query traces are session-bound, in-memory Core MRM vectors/source references and session media-job entries are removed on logout/expiry/emergency shutdown, in-flight Investor query requests are aborted, and Core's bounded tombstone prevents a late query completion from restoring its trace. Investor CI passed 65 tests; Core CI passed 611 tests; both Secret Scans passed.

This is memory/session isolation, not a provider readiness change: no local MeloTTS assets have been evaluated, no quality/latency result exists, HeyGen public Sandbox smoke remains unexecuted against a live account, and ElevenLabs remains disabled. No media/provider call or model download occurred. Core and Investor state is in-process; remain single-instance until an approved shared-state design exists.

## 22 December 2026 — owner-authorized Cristian avatar workstream

Cristian has authorized a real-time conversational avatar in parallel with P0. The authorization permits use of **Cristian's own Spanish and English voice recordings and his own video footage** to create his voice clone and avatar. It does not permit use of any other person's media. Initial internal audience: Cristian and his mother only; no external sharing or other users.

The avatar must answer only from the exact 38-record approved scope (28 BIO, 10 testimonies) and preserve A/B/C. The 21 pending records and all excluded records remain unavailable. Core remains the answerability/evidence authority; Category C must suppress both generation and all downstream TTS/avatar calls.

Yashas owns agent/provider setup, HeyGen/ElevenLabs configuration, account/service provisioning, integration and evaluation. Cristian's existing paid HeyGen account is the stated starting option; use scoped team/API access only if needed, never request/use a password. ElevenLabs is the intended voice-clone/TTS path, subject to current entitlement, plan, data-retention and provider-term checks.

The 22 December instruction narrowly supersedes the 19 December synthetic-only media rule for Cristian's own media and this restricted internal avatar only. The local/synthetic-only LLM rule for private-source content remains binding. New paid plans, credits, upgrades or purchases require an itemized written estimate and Cristian's written approval. Previously allocated funds are the initial planning envelope for one-person scope; remaining balance is not verified.

**Schedule:** Yashas resumes in the week of 4 January 2027. First internal real-time avatar demo target is 11–15 January (engineering target, not a founder commitment). P0 disposition target remains 31 January.

**Not yet done:** no provider setup/configuration, paid purchase, live provider request, voice clone, personalized avatar, media upload, real-source integration or live demo is evidenced as of this snapshot. See the 22 December authorization, decision and January execution plan.


## 23 December 2026 — owner follow-up and provider plan/data review

Cristian confirmed that the existing paid HeyGen and ElevenLabs accounts should be reused and that Yashas will receive a named team invitation or a scoped API key through the restricted Drive folder. No new accounts are to be created. The 23 December owner communication is recorded in `02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_ACCOUNTS_SOURCE_RENDER_FOLLOWUP.md`.

Public provider documentation review is recorded in `12_RESEARCH/2026-12-23_PROVIDER_PLAN_AND_DATA_HANDLING_REVIEW.md`. Two critical distinctions apply:

1. Standard HeyGen subscriptions and LiveAvatar subscriptions/credits are separate. A paid HeyGen Video account does not establish the custom LiveAvatar LITE API or credit entitlement. Actual workspace and LiveAvatar account plans, member invitations, credits, custom-avatar slots, session limits and overage settings must be inspected.
2. ElevenLabs clone training and runtime TTS have different retention rules. Cristian must create and verify his own PVC. ElevenLabs documentation explicitly excludes IVC/PVC cloning endpoints from Zero Retention Mode because the clone must be stored. ZRM itself is available only to selected Enterprise customers for eligible API calls such as TTS. Core's current ElevenLabs adapter requires the ZRM approval gate; do not bypass it or submit private-source answer text without the required vendor approval.

The intended architecture remains Core-authorized evidence answer → approved TTS → LiveAvatar LITE visual rendering. Category C must suppress both audio and video. FULL mode is not selected because it moves the conversational-agent path away from the Core-owned answer authority.

## Implementation status and remaining work

- Existing Core audio/video contracts and adapters remain code-level foundations only.
- Core PR #94 (custom Cristian LiveAvatar path) has merged onto current Core main. It prepares the gated LITE renderer/configuration only; it is not a deployed or live provider integration.
- Investor's production entrypoint still registers no media provider; its media result is `provider_not_configured`. Existing protected playback is buffered and session-bound, not a completed live conversational transport.
- Missing work includes microphone capture, speech recognition/input, LiveKit browser transport, real provider adapter registration and Core route, separate owner/mother media authentication, interruption/cancel/logout checks, and end-to-end bilingual audio/video measurements.
- No member invitation has yet been accepted in this review; no provider key, custom avatar ID or voice ID was inspected. No provider call, clone creation, footage upload, purchase or live session occurred.
- Target first internal demo 11–15 January 2027 remains an engineering target. P0 is independent and remains open.



## 23 December 2026 — refreshed Core avatar preparation

Core PR #94 is merged on current main and the old draft PR #82 is closed as superseded. The merged change prepares a Cristian-only custom LiveAvatar LITE configuration behind separate owner-media and provider/plan approval references. It retains fail-closed defaults; it is not a live provider integration.

The production Investor entrypoint still has no media provider registered and returns `provider_not_configured`. Missing engineering includes the Core participant session route and orchestration, TTS registration, microphone/ASR, browser LiveKit transport, authenticated access for Cristian and a separate mother tester, interruption/cancel/logout handling, and bilingual live evaluation.

Active issues:
- [Core #96](https://github.com/Somos-Felices/veridical-mind-core/issues/96) — Core real-time session/provider integration.
- [Investor #26](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26) — browser/live conversation and two-person access.
- [Core #98](https://github.com/Somos-Felices/veridical-mind-core/issues/98) — local bilingual TTS evaluation.

No provider key, voice ID, custom avatar ID, account entitlement, live session, clone, media upload or purchase has been verified or performed. P0 remains open; external beta remains NO-GO.


## 23 December 2026 — current owner, repository and implementation status

- Cristian authorized his own Spanish/English recordings and his own video footage for an internal avatar audience restricted to Cristian and his mother. He will invite Yashas to existing paid HeyGen and ElevenLabs workspaces; no new accounts. No upload, clone or provider call has occurred.
- Public provider research confirms a standard HeyGen subscription does not prove a separate LiveAvatar plan/credits/custom-avatar slot. ElevenLabs PVC clone creation and runtime TTS retention are separate; cloning itself is not ZRM eligible. Keep Core TTS gated until selected-Enterprise ZRM entitlement and request-level eligibility are confirmed.
- Core PR #94 merged on current main. It prepares custom Cristian LITE renderer configuration and readiness behind independent approval references. The old PR #82 was closed as superseded. Core post-merge CI passed 673 tests; PowerShell parse and Secret Scan passed.
- Investor production still does not register a media provider and returns `provider_not_configured`. Missing engineering remains: Core session route and real adapter orchestration, microphone/ASR, LiveKit browser transport, Cristian/mother authentication, interruption/cancel/logout E2E and live bilingual measurements.
- Track remaining work in Core #96, Investor #26 and Core #98. The 11–15 January internal avatar demo is an engineering target only. P0 remains open; external beta remains NO-GO.
