## 23 December 2026 — Avatar Guard runner fix merged

The 22 December Avatar Guard execution was 4/5: Core compilation, Core 651-test suite on the older PR #82 worktree, Core whitespace check and Investor 72-test suite passed. The only failure occurred before the default LiveAvatar Sandbox dry-run could print JSON: direct script execution raised `ModuleNotFoundError: No module named 'src'` from a temporary worktree. No provider request was made.

- Core issue [#100](https://github.com/Somos-Felices/veridical-mind-core/issues/100) records the failure.
- Core PR [#101](https://github.com/Somos-Felices/veridical-mind-core/pull/101) merged at `a9aada47d21df3f6544ff419ea4cd21751d16f05`; only the smoke script and its unit test changed.
- Core PR CI #361 passed **674 tests in 9.62 seconds**, PowerShell parser passed and Secret Scan #390 passed. The direct-file subprocess test clears `PYTHONPATH` and LiveAvatar environment variables and asserts the expected no-network dry-run JSON.
- Post-merge Core `main` CI #362 also passed **674 tests in 7.20 seconds**, PowerShell parser passed, and Secret Scan #391 passed.
- Core issue #100 is closed. PR #94's 673-test result remains a separate earlier validation for the LiveAvatar configuration preparation.

# Latest Project Updates

## 23 December 2026 — public-site dependency remediation complete

The initial Site CI run reported 14 npm advisories (10 moderate, 2 high, 2 critical). A targeted diagnostic identified affected transitive packages; the lockfile was updated using npm's compatible non-breaking remediation (no `--force`, no direct dependency-range changes).

- Public site PR #4 merged to main at `9c8de8941433a29d0d8ad2eeb333618202d552c9`.
- Post-merge `npm ci`: passed; **0 vulnerabilities**.
- `npm audit --audit-level=low`: passed; **0 vulnerabilities**.
- Lint and TypeScript/Vite build passed.
- Namecheap deployment run #9 succeeded.
- Site issue #3 closed as completed. Site issue #2 remains open for manual production-domain, mobile/responsive and accessibility smoke.

## 23 December 2026 — cross-repository engineering closeout

All four tracked repositories have zero open pull requests; Core issue #99 now tracks the remaining Render service audit.

- Core PR #94 merged to current main `e92913983378945f569a67722635c4bd613a923b`. Post-merge Core CI #359: 673 passed in 8.63s; PowerShell parse and Secret Scan #388 passed. Old draft PR #82 closed as superseded.
- Site PR #1 merged to `f7920f9edd588f3b31dcc7b5c0bc3e5d7716f0f9`. Site CI #2 and Namecheap deployment #8 passed for PR #1; PR #4 later updated the lockfile, with post-merge Site CI #8 and Namecheap deployment #9 passing.
- Investor Demos remains at `4ff68136758be7011ad08a9d12709d607677d0a8`; latest available CI 72/72 and Secret Scan pass. Production media remains unconfigured.
- Knowledge Hub PR #41 merged at `d8c79034424b39dab8bda3b804d6529c30051ebf`.
- Site `npm ci` reported 14 audit advisories: 10 moderate, 2 high and 2 critical. Advisory triage is tracked in site issue #3.
- New active issue register: `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md`; issues Core #95–#98, Investor #26–#27, Site #2–#3 and Hub #42.

P0 remains OPEN; external beta remains NO-GO. Core PR #94 is a gated renderer/configuration preparation, not live avatar integration. No provider call, spend, media upload, Render shutdown, private-source operation or budget change occurred.

**Snapshot:** 23 December 2026 (Asia/Kolkata). Historical entries below remain dated and are not overwritten. This is a source-linked decision/documentation update, not a live production service check.

## 23 December 2026 — Cristian's account/source/Render follow-up

Cristian confirmed that the existing paid HeyGen and ElevenLabs accounts must be reused, with a named invitation to `yxshas565@gmail.com` (or a scoped API key delivered only through the restricted Drive folder if members are unavailable). No new accounts are to be created. Yashas must inspect actual plan capabilities and present itemized incremental costs before any purchase. The budget reconciliation remains separate and is not recorded here.

Cristian will upload the exact 38-record register to `VM P0 Review` before 4 January. Yashas is to draft the 60 source-grounded evaluation questions and expected A/B/C labels for Cristian's approval. A blank, balanced 60-row allocation worksheet and source-bound authoring protocol have been prepared; actual questions are intentionally not invented before the exact register/source content arrives.

Cristian also asked for an audit of the Render Core instance. Source review of `somos-felices-site` indicates the current static React site does not use the Render URL in its runtime code, despite a `VITE_API_BASE_URL` setting in the deployment workflow. The owner-reported hostname `veridical-mindcore.onrender.com` differs from the workflow hostname `veridical-mind-core.onrender.com`. Render service health/data/dependencies/payer remain unknown without read-only workspace access. No shutdown was performed.

Official provider research identifies a separate LiveAvatar plan/credit product (not included automatically with a standard paid HeyGen subscription) and a critical ElevenLabs retention distinction: voice-cloning endpoints are not Zero Retention Mode eligible, while eligible TTS calls require an approved ZRM Enterprise workspace. Core's current ElevenLabs adapter retains its ZRM approval gate. See `12_RESEARCH/2026-12-23_PROVIDER_PLAN_AND_DATA_HANDLING_REVIEW.md`.

New records:
- `02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_ACCOUNTS_SOURCE_RENDER_FOLLOWUP.md`
- `09_TRACKING/2026-12-23_CRISTIAN_FOLLOWUP_EXECUTION.md`
- `09_TRACKING/2026-12-23_P0_CASE_DRAFTING_PROTOCOL.md`
- `09_TRACKING/2026-12-23_P0_60_CASE_ALLOCATION_TEMPLATE.csv`
- `09_TRACKING/2026-12-23_RENDER_SERVICE_INVESTIGATION.md`
- `12_RESEARCH/2026-12-23_PROVIDER_PLAN_AND_DATA_HANDLING_REVIEW.md`

## 22 December 2026 — engineering and recovery evidence reconciliation

Core PRs #91–#93 are now merged. #91 preserves bounded diagnostics from a failed internal controller Docker exec; #92 stages the controller script outside the `/work` tmpfs; #93 avoids exporting the disposable snapshot after a successful restore. Final Core `main` is `379492205e3827cff9e4101bf235a10d84a95312`; current Core CI passed 660 tests and Secret Scan passed.

The final isolated synthetic Qdrant rehearsal passed on the operator's Windows machine (run `20261222T100155Z-cc9d78e9`). Source/target Qdrant 1.19.1; restored target green; 3/3 points; vector dimension 8; Cosine distance; 8,539,136-byte snapshot with SHA-256 `ef49c937575563e9773422a164a85b22e97a4a1dc2987f2f04fb775986e79c89`. Internal disposable Docker network only, no operator Qdrant contact, no private sources/provider calls, zero cleanup warnings. The old 1 December private snapshot restore is still unresolved; synthetic recovery does not close private backup/recovery gates.

Investor Demos current main CI remains 72/72 passing and Secret Scan passed. P0 remains OPEN and external beta remains NO-GO.


**Snapshot:** 23 December 2026 (Asia/Kolkata). Historical entries below remain dated and are not overwritten. This is a source-linked decision/documentation update, not a live production service check.

## 19 December 2026 — Cristian's latest owner decisions

Cristian confirmed a new FMT-first sequence and operational baseline. The prior 31 Dec 2026 beta date is no longer realistic. One complete Cristian/FMT vertical slice comes first, then the other identities. No changes to biography, first-person representation or language.

- LLM/data: local/synthetic only pending separate written approval. Any future production account must be company-owned by Veridical Mind SpA, limited to approved first-person text, hard-capped and logged per request.
- Voice: compare ElevenLabs against local option; Cristian creates and verifies his own clone first. Paid subscriptions remain on hold.
- Avatar: free HeyGen test-avatar spike using synthetic data only; no participant footage or purchases.
- Access: shared code only for internal demos. External beta requires individual accounts, roles, stronger admin authentication, per-avatar permissions, session expiry and revocation.
- Hosting: stay local; research two region/cost/security options only. No purchase.
- Memory: session-only, no cross-session personal memory, no raw audio/video retention, minimal audit logs and deletion on request.
- Clinical: no medical or clinical claims until Cristian names the reviewer.
- Spend: written purchase request and written owner approval; auto-renew and auto-reload remain off. Monthly ceiling to be set by Cristian.
- Operations: Cristian owns approvals, participant revocations and emergency shutdown; Yashas owns technical operations, monitoring and backups.

Full record: `08_DECISIONS/2026-12-19_CRISTIAN_OWNER_DECISIONS_AND_ENGINEERING_RESUMPTION.md`.

## Current verified repository baselines (reviewed 19 Dec)

- Core `main`: `33565497a6ab6ea1e9b958fa1d236c08b8bc7c98`. PRs #47–#60 harden session/media lifecycle, MRM concurrency, provider approval/readiness and fail-closed external telemetry; generation remains off by default and real-corpus hosted processing remains paused.
- Investor Demos `main`: `4bec84873355759d244158f15996f94e6c064e3e`. Current app is an internal shared-code demo; production entry point has no provider adapter and media remains unavailable by default. Protected binary media is in-memory, session-bound, TTL-limited and zeroed on deletion/expiry, including timeout/cancel late-output and disconnect paths. No approved participant media integration.
- Knowledge Hub `master`: `6026a243b92fc0a110de4f788332dac25dc756ff`; owner-decision PR #19 merged; current status/change-history and Investor workstream snapshots refreshed.

## Current engineering disposition

- P0 acceptance is not declared complete. The 20-case factual FMT catalog is still blocked because owner-approved source/version/locator mappings are absent; synthetic adversarial tests do not substitute for real first-person acceptance.
- No real-corpus provider call, paid provider, cloud hosting purchase, participant media upload or clinical claim is authorized.
- Work may proceed on local/synthetic-only controls, session/privacy/incident behaviour and provider integration contracts that do not transmit participant data.
- Engineering schedule proposals are not founder-approved commitments and are contingent on January P0 acceptance and source availability.

## Historical record

The dated 12 December and earlier records below retain their original content and authority for their respective dates. Where there is a conflict, the 19 December owner decisions and current main-branch source take precedence.


## 19 December 2026 — continuation PRs merged

- Core PR #46 merged: `f1dd1421ac7093a355a18786797e560c47d356c5`; Core CI and Secret Scan passed.
- Investor Demos PR #8 merged: `16af617ebd5e4e4c6e6985dfc06bd2cdf143b885`; Investor CI and Secret Scan passed.
- Knowledge Hub PR #19 merged earlier.

The changes are documentation and operational-gate updates, not a claim of live deployment, FMT factual acceptance or external-beta readiness.


## 19 December 2026 — Core runtime implementation merged

Core PR #47: https://github.com/Somos-Felices/veridical-mind-core/pull/47 — merged to `main` at `c79fdd1030089db0136a151d994f860723be56fc`.

Changes: serialized session-map/session-record operations against expiry/removal races; made `begin_turn` state validation atomic with event-ID acceptance; rejected blank/overlong (over 256 character) event IDs; and ensured expired avatar sessions cancel presentation and release runtime/VAD state. Regression tests cover invalid-state retry, expiry cancellation and capacity reuse, event-ID bounds, and expiry cleanup. Full Core CI and Secret Scan passed on the PR head `65078f45db80c1c6fff7dc7bbec17930fd37d7e7`. Post-merge checks were running at the time of this update.

This is an application-code change. It does not make the FMT factual catalog accepted, grant hosted-provider permission, or make the internal shared-code demo suitable for external beta.

## 19 December 2026 — further runtime lifecycle fixes

- Core PR #48 merged at `d1e6f24fdd83b7822284e9363831acd255927399`: https://github.com/Somos-Felices/veridical-mind-core/pull/48. Thread-safe job registry, atomic state snapshots/transitions, thread-safe cancellation signalling, terminal-event idempotency and concurrent capacity/race tests.
- Core PR #48 full test suite and Secret Scan passed on PR head `f71bbfbc6eaea3128fa86f853ee0be66d0ec024f` and post-merge `main`.
- Investor Demos PR #9 merged at `ebfd1c62a83253b5bc45687455edfa86267ab84a`: https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/9. Terminal playback state cannot be reopened by late contradictory reports; provider output returned after cancellation is discarded; duplicate shadowed event route removed.
- Investor PR #9 application tests and Secret Scan passed on PR head `77fc90082961fb3e4382a04835b7855747fb633e` and post-merge `main`.

These changes reduce state-race and media-retention risks. They do not enable providers or satisfy FMT factual acceptance, human review, external-beta identity-provider or deployment gates.

## 19 December 2026 — Investor binary media retention and expiry fixes

- PR #10 merged at `11b0ecf6fca28e8b574d588299f27c42170ae77f`: provider-owned buffers, stream chunks and intermediate aggregation data are zeroed after the protected copy is made; test verifies media playback while retained and zeroing/deletion at terminal cleanup. Investor CI and Secret Scan passed.
- PR #11 merged at `9d9269ec4aed479276b5a7fd29b03b81fb8e027b`: periodic TTL sweep now zeroes protected media at expiry without waiting for another request, revokes expired sessions and aborts/removes associated media jobs. Job TTL cleanup and timer disposal on server close are covered. Final PR head `b3ed5c5027f6d9330cd0610f2b140c6a4d8e268c` passed Investor CI and Secret Scan.

The application remains a single-process/internal demo. Do not describe volatile in-memory zeroization as a replacement for an approved durable, multi-replica store or production account/role infrastructure.

## 19 December 2026 — final engineering continuation on available GitHub scope

### Core runtime and provider governance

Core PRs #49–#60 merged. Final main: 33565497a6ab6ea1e9b958fa1d236c08b8bc7c98.

- PR #49: Langfuse external telemetry is off unless a distinct explicit approval flag is true.
- PR #50: MRM trace history, JSONL rotation/appends and AV trace enrichment are serialized under a re-entrant lock; concurrent retention/enrichment tests.
- PR #51: Langfuse also requires a concrete non-placeholder approval reference at runtime.
- PR #52: atomic state-checked speech-event acceptance and immutable snapshots for VAD/partial/input-error lifecycle.
- PR #53: Langfuse requires HTTPS and built observer copy synchronized with source.
- PR #54: deployment success output reports the actual number of configured identity mappings.
- PR #55: ElevenLabs and LiveAvatar require separate written approval references in readiness and deployment validation; examples leave references blank and providers disabled.
- PR #56: provider readiness only demands identity voice IDs for currently mapped/approved corpus identities, enabling the owner-directed Cristian-first sequence without pre-onboarding other participants.
- PR #57/#58: all public session lifecycle reads/creation/transitions return immutable snapshots; cancellation state is queried without exposing the mutable Event.
- PR #59: Langfuse no longer silently selects the public cloud host; explicit HTTPS host required.
- PR #60: readiness rejects embedded placeholder/synthetic/fake IDs and constrains LiveAvatar LITE to the official public Sandbox avatar, with participant avatar IDs explicitly not used in LITE.

Core CI and Secret Scan passed on latest main; Core CI reported 511 tests passed.

### Investor media lifecycle and retention

Investor PRs #10–#16 merged. Final main: 4bec84873355759d244158f15996f94e6c064e3e.

- PR #10: zero provider-owned binary buffers and intermediate data after protected copies are made.
- PR #11: periodic media/session TTL sweep independent of request traffic, session revocation and job cancellation/removal.
- PR #12: late outputs from providers that ignore abort and partial media normalization failure are scrubbed.
- PR #13: abort-raced asynchronous iterator chunks yielded late are zeroed.
- PR #14: protected audio/video pair insertion rolls back atomically and scrubs both assets if either insert fails.
- PR #15: unsupported typed-array views, async iterator final return buffers and close return values are zeroed.
- PR #16: browser disconnect during generation marks the session-bound media job terminally cancelled and removes turn-owned protected media.

Investor Application CI and Secret Scan passed on latest main; Investor CI reported 52 tests passed.

### Release boundary

No provider was activated, no paid account/subscription/purchase was made, no participant media was uploaded, and no cloud hosting or production deployment occurred. These are internal engineering hardening changes only. P0 factual FMT acceptance and external-beta readiness remain open pending owner-approved sources, exact locator mapping, independent review, confidentiality/secure transfer, owner dispositions and release approvals.

## 20 December 2026 — repository engineering continuation

### Core runtime, identity configuration and provider bounds

Core PRs #61–#64 are merged. Final main: `0b6cb3b85cec683f5cf843f3d855206b3679a597`.

- [PR #61](https://github.com/Somos-Felices/veridical-mind-core/pull/61): reject non-finite/non-positive session TTLs, oversized/unrepresentable TTLs and non-integer session capacity.
- [PR #62](https://github.com/Somos-Felices/veridical-mind-core/pull/62): parse Langfuse destination URLs; reject missing hosts, malformed/out-of-range ports, userinfo, query/fragment strings and whitespace before client creation. Source and built observer remain synchronized.
- [PR #63](https://github.com/Somos-Felices/veridical-mind-core/pull/63): reject embedded placeholder/example/test-only/fake markers across identity mapping fields while preserving legitimate synthetic/fixture local demo identifiers.
- [PR #64](https://github.com/Somos-Felices/veridical-mind-core/pull/64): enforce finite positive request timeouts capped at 120 seconds, bounded retry backoff, integer retry/chunk limits and integer LiveAvatar session duration.

Core CI passed with 572 tests on the final main SHA; Secret Scan passed. No external provider was invoked by these tests.

### Investor media-job observability and retention

Investor Demos PRs #17–#19 are merged. Final main: `c23b194e370f89a7a4368d934796230e608a1b48`.

- [PR #17](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/17): report active and terminal jobs separately, expose bounded-capacity/retention values, prune terminal records before active work at capacity, and expire terminal records during scheduled cleanup.
- [PR #18](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/18): ensure the default terminal retention never exceeds the effective media TTL.
- [PR #19](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/19): stamp the finalizer's fallback failed state and verify failed-job terminal retention and expiry.

Investor Application CI passed with 55 tests on final main; Secret Scan passed. Tests use synthetic fixtures only.

### Governance and release boundary

Q36 source-owner disposition has been received. Independent Q43 review remains pending Cristian's reviewer register, named reviewer, secure worksheet transfer and confidentiality instructions. Last recorded human-review counts remain 0/14 answers, 0/20 locators and 0/14 language reviews; private worksheets and local evidence are not available through GitHub.

The approved Cristian/FMT source package, version manifest/hashes/locators and local Qdrant staging mapping remain outstanding. Preserve the historical frozen benchmark unchanged (20 cases; 18/20 category matches; accuracy 0.9000; macro-F1 0.9028; Category A recall 0.7143). No relabeling or rerun is authorized without approved evidence.

No provider activation, paid calls/subscriptions, participant uploads, hosting purchase, production deployment, clinical claim or external beta occurred. Investor storage remains process-local and in-memory; the app is still internal-demo-only. The 31 December beta date remains withdrawn, and no replacement release date is approved.

## 20 December 2026 — voice-provider and hosting decision research

Cristian's 19 December direction was translated into a bounded engineering scope and recorded in `06_WORKSTREAMS/VOICE_AND_AVATAR/`:
- MeloTTS is the first local bilingual English/Spanish candidate for a synthetic-only benchmark; Kokoro-82M is a secondary English candidate; Piper is held pending engine and per-voice licensing review.
- ElevenLabs remains disabled. Official ZRM is restricted to select Enterprise accounts and does not cover voice-cloning endpoints. Cristian must create and verify his own clone; engineering has not uploaded any participant audio.
- HeyGen LiveAvatar Free-plan public-avatar integration permits short LITE tests. Core PR #65 merged at `92ad41951f4155c20b35b620b1104a7eb2089df9` (576 tests passed; Secret Scan passed on the PR head) and provides a dry-run-default smoke script using only a fixed public Sandbox avatar and generated synthetic PCM. It has not been executed against HeyGen; manual confirmation of a Free account and local provider credentials remain required.
- Hosting research compares AWS Lightsail (fixed VM bundles) with Google Cloud Run (usage-based stateless containers, Mumbai/Santiago regions). The current process-local app cannot be moved to autoscaling Cloud Run unchanged. Continue local hosting, with no account or purchase.

No provider call, participant upload, model download, cloud account, deployment or purchase occurred. No source content, biography, first-person wording, language or benchmark label was changed.

## 20 December 2026 — emergency controls and synthetic voice tooling

### Core
Core PRs #65–#68 merged. Final main: `858288428a3e637f1f761c961dd0e68f68ca627d`.
- [PR #65](https://github.com/Somos-Felices/veridical-mind-core/pull/65): dry-run-default HeyGen LiveAvatar Free public Sandbox synthetic-only LITE smoke runner; actual provider test remains pending local account verification.
- [PR #66](https://github.com/Somos-Felices/veridical-mind-core/pull/66): enforce 500 ms maximum mono PCM16/24 kHz chunk (24,000 bytes).
- [PR #67](https://github.com/Somos-Felices/veridical-mind-core/pull/67): offline MeloTTS bilingual synthetic evaluation harness; reviewed engine/model/BERT assets are required and no network model downloads are allowed.
- [PR #68](https://github.com/Somos-Felices/veridical-mind-core/pull/68): owner-controlled Core emergency shutdown switch plus runbook.

Core CI passed (591 tests); Secret Scan passed on final main.

### Investor Demos
Investor PRs #20–#21 merged. Final main: `cf5dba4da4766fe6f943d3b45b4395a1b1e98609`.
- [PR #20](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/20): one-hour default signed session, cookie-aligned expiry, memory-only browser transcript clearing, abort active query on logout/expiry, and clearing the submitted access code.
- [PR #21](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/21): latched emergency shutdown, cancellation of in-flight Core/media work, revocation of in-memory sessions and removal of session-owned protected media.
- Investor Application CI passed (61 tests); Secret Scan passed on final main.

### Hosting shortlist correction
Cristian's owner decision register identifies the two research options as DigitalOcean Basic Droplet in Bangalore (BLR1) and AWS Lightsail in Mumbai (ap-south-1). Current official list-price examples are $48/month for DigitalOcean (8 GiB/4 vCPU/160 GiB/5,000 GiB transfer) and $44/month for Lightsail (8 GiB/2 vCPU/160 GiB/5 TB standard transfer; 2.5 TB in Mumbai). No region/provider is selected and no account or resource has been created. Continue local hosting.

### Release and evidence boundary
No provider calls, paid subscriptions, account creation, participant uploads, model downloads, hosting purchases or production deployment occurred. The MeloTTS runner is prepared but not executed locally; the HeyGen test is prepared but not executed against the provider. The FMT source/version/locator package, local Qdrant mapping, Q43 reviewer materials and human reviews remain outstanding. Frozen benchmark unchanged. External beta remains NOT READY.

## 20 December 2026 — Core emergency shutdown latch

Core PR #69 merged at `354123d768164d4ac04c2f555407de4b48314726`. Shutdown is now latched in process state after the first request observes `CORE_EMERGENCY_SHUTDOWN=true`; setting the environment variable false in-process cannot silently reopen Core. Restart is required after Cristian's written approval. Secret Scan and post-merge Core CI passed on final main SHA `354123d768164d4ac04c2f555407de4b48314726`; Core CI reported 592 tests passed.

## 20 December 2026 — Core PR #70 merged; local TTS measurement hardening underway

Core PR #70 merged at `5fba234048aa517983777815392b87da228f80dc`: immutable EN/ES model revision SHA checks and stricter local BERT tokenizer snapshot checks. Core CI passed 594 tests and Secret Scan passed on PR head; post-merge workflows passed on main.

Core PR #71 is open (not merged). Latest head `efe74592aaf059d5870da3fb8eb421703a8c61cd` adds whole-process peak RSS and per-language CUDA VRAM telemetry, and checks actual BERT Masked-LM weights/complete safe shards in addition to tokenizer files. Secret Scan passed; latest Core CI is running. No local TTS evaluation was executed.

## 20 December 2026 — Core PR #71 merged; PR #72 in progress

Core PR #71 merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da. The local MeloTTS harness now captures whole-process peak RSS and per-language CUDA memory allocated/reserved peaks, and checks actual BERT masked-LM weights or complete safe shards alongside tokenizer/config/vocabulary files. Core CI passed 599 tests; Secret Scan and post-merge Core CI passed.

Core PR #72 is open, not merged. It corrects scripts/check_config.py to follow the generation-off default, corrects the PCM payload documentation to 24,000 bytes per 500 ms, and tightens the HeyGen synthetic smoke size assertion. Latest PR head 9177333a22e913914e651ccb226cf4a7832863ca; Secret Scan passed and Core CI is in progress.

## 20 December 2026 — Core PR #72 merged

Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e. It aligns scripts/check_config.py with generation disabled by default, corrects the 24,000-byte/500 ms PCM documentation, and tightens the synthetic HeyGen smoke assertion to the exact signal size. Post-merge Core CI passed 601 tests; Secret Scan passed. Core main has no open PRs.

## 20 December 2026 — Core PRs #70–#72 complete

Core PR #70 merged at 5fba234048aa517983777815392b87da228f80dc: immutable EN/ES model revision SHAs and pinned BERT tokenizer/config/vocabulary checks.

Core PR #71 merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da: process peak RSS and per-language CUDA VRAM metrics; actual BERT masked-LM weights or complete safe shard indexes required. Core CI passed 599 tests and Secret Scan passed.

Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e: operational config checker defaults to LLM_PROVIDER=off, PCM docs corrected to 24,000 bytes / 500 ms, exact synthetic HeyGen smoke signal test. Final post-merge Core CI passed 601 tests and Secret Scan passed. Core main has no open PRs.

No local TTS evaluation or live provider smoke was run. No provider call, model download, participant upload or hosting purchase occurred.

## 20 December 2026 — Qdrant recovery evidence reviewed

The Core deployment runbook records a local check from 1 December 2026: snapshots for both development collections had matching byte counts and SHA-256 values, but the isolated restore attempt failed with Qdrant WAL deserialization errors. Recovery is not verified and no backup/DR claim can be made. Resolution needs local snapshot artifacts, exact Qdrant version/image digest and failure logs. No live collection was modified during this review.

## 20 December 2026 — Core PR #73 merged and Qdrant recovery blocker recorded

Core PR #73 merged at `75c866ef28971746f63f05ff5915c46413513ed9`: local MeloTTS reports Python/platform and installed Torch, torchaudio, Transformers, NumPy and soundfile versions in each evaluation summary. PR-head Core CI passed 602 tests and Secret Scan passed; post-merge Core CI passed 602 tests and Secret Scan passed. Core PRs #70–#73 are merged; no open Core PRs.

The existing 1 December Qdrant check verified snapshot byte counts and SHA-256 for both development collections but isolated recovery failed with WAL deserialization errors. Recovery remains unverified. Exact local Qdrant version/image digest, snapshot artifacts and failure logs are required; no restore claim is made.

## 20 December 2026 — session-bound memory cleanup merged

Core PR #74 merged at `47dd73fc80ba48b90ce68d1c7d318a4315f51626`: bind MRM traces to opaque Investor sessions; delete per-session in-memory traces/query vectors/source references and session media-job entries on authenticated end-session; require exact presentation-session ownership; add bounded tombstones so queries finishing after logout cannot reattach; keep erasure available during Core emergency shutdown. Core CI passed 611 tests and Secret Scan passed.

Investor PR #22 merged at `eaeb1e040f75f304c042a176eae933b72bfeabd2`: abort session queries on logout/expiry/emergency shutdown, notify Core to delete session-bound state, and retry with opaque IDs only when Core is temporarily unavailable. Investor CI passed 65 tests and Secret Scan passed.

Session and job state remains in-process and single-instance. Persistent MRM JSONL and optional Langfuse telemetry remain aggregate-only; no conversation transcript or media is persisted.

## 20 December 2026 — external beta readiness assessed NO-GO

Core's dated readiness assessment records NO-GO for external beta. Cristian's 19 December direction withdrew the 31 December 2026 beta target as unrealistic; P0 human/owner acceptance in January 2027 is the first priority, and there is no owner-approved external-beta date. The 30 June 2027 candidate remains a proposal only.

The frozen FMT result remains 18/20 with Category A recall 0.7143 and is NOT PASSED under the proposed per-class floor. Human review is still 0/14 answers, 0/20 locators and 0/14 language items; Q43 adjudication, source/version/locator mapping, Qdrant restore, external identity controls, operational backup, provider approvals and owner go/no-go remain outstanding.

## 20 December 2026 — Core PR #76 merged; external beta remains NO-GO

Core PR #76 merged at d333771ba2b79faadec6ff47313db6d46b61ef7e. It adds a dated NO-GO external-beta readiness assessment and explicitly withdraws the 31 December beta target per Cristian's 19 December direction. P0/FMT owner and human acceptance in January 2027 is the first priority; no external-beta date is owner-approved. The 30 June 2027 candidate remains non-binding.

Core PR #75 earlier merged the controlled Qdrant snapshot/restore runbook. The procedure remains unexecuted and WAL recovery remains unverified. Latest Core main is d333771ba2b79faadec6ff47313db6d46b61ef7e; PRs #74–#76 are merged and no open Core PRs remain.

## 22 December 2026 — Cristian avatar authorization and January execution plan

- Added the new owner communication record authorizing use of Cristian's own Spanish/English voice recordings and own footage for his personalized avatar/voice clone, with initial internal use by Cristian and his mother only.
- Recorded the narrow supersession of the 19 December synthetic-only media restriction. The local/synthetic-only LLM rule, exact 38-record allowlist, 21 pending/excluded boundaries, A/B/C suppression, separate independent Q43/language review and no-external-sharing rule remain.
- Assigned technical setup of the agent, HeyGen, ElevenLabs, accounts, integration and testing to Yashas. The owner is not asked to configure the stack; no password is requested.
- Recorded the budget rule: previously allocated funds are the initial planning envelope; no paid plan/credit/upgrade or purchase without itemized estimate and written owner approval; additional transfer only if required.
- Set restart week of 4 January and first internal avatar demo target of 11–15 January (engineering target only); P0 disposition remains 31 January.
- Added the detailed January execution plan and refreshed key entry points and workstream records.

This is a documentation and authorization update only; no provider account was provisioned, purchase made, participant media uploaded, clone generated, private-source data ingested or live demo completed by this documentation update.

## 22 December 2026 — additional independent recovery tooling and MeloTTS licensing research

### Qdrant synthetic restore rehearsal

Core PR #85, [Add synthetic-only isolated Qdrant restore rehearsal](https://github.com/Somos-Felices/veridical-mind-core/pull/85), merged at `b77f1cad61d87feab826ae4c7532b2f9c4e7e3c4`. Core CI passed on PR head and post-merge `main`; post-merge Core suite reported **650 passed** (run #328). Secret Scan passed on both PR head and `main` (runs #355 and #356).

The new `scripts/rehearse_synthetic_qdrant_restore.py` executes a bounded synthetic-only restore test: it accepts only loopback Qdrant, creates a uniquely named three-point synthetic collection, snapshots only that collection, restores into a fresh disposable exact-version Qdrant container on an internal Docker network, checks health/exact count/vector configuration, and deletes only resources it created. It does not enumerate/read/modify/delete pre-existing collections, use participant data, or call providers. Its unit checks are part of the Core CI run.

**Local runtime execution is still required.** GitHub CI did not access the operator's Windows Qdrant or Docker Desktop. Run the command in the Core repository:
```powershell
python scripts/rehearse_synthetic_qdrant_restore.py --execute
```
A successful result proves the local synthetic snapshot/restore mechanics only. It does not recover the historical 1 December snapshot, prove private backup integrity, or satisfy encryption/ACL/daily scheduling/30-day retention/RPO/RTO. The historical WAL-deserialization incident remains open. Private-source restore remains gated on Cristian's written approval.

### MeloTTS asset-license research

A separate documentation change is proposed in Core PR #86. Public source research distinguishes the MIT license of the upstream MeloTTS library code from the separate licenses/terms applicable to the model checkpoints and BERT assets. The English BERT model card identifies Apache-2.0. The Spanish BETO model card states that its authors are unsure whether all training datasets have licenses compatible with CC BY 4.0, especially for commercial use. That is an unresolved commercial-use risk, not an automatically cleared asset.

The local evaluation must remain offline and fail-closed. Do not mark the Spanish BERT asset license/terms as reviewed or substitute another encoder until the specific asset's rights are resolved and documented. No model was downloaded or executed as part of this research.

### Remaining locally testable / externally gated work

- The operator must execute the synthetic Qdrant restore command above on the Windows host.
- Backup volume encryption, ACL restricted to Cristian and Yashas, daily snapshot scheduling, 30-day retention and measured recovery times still need host-specific verification; no backup destination or scheduled task was changed by this PR.
- MeloTTS execution still requires the exact reviewed upstream checkout, local EN/ES model files, BERT cache and a completed human-reviewed asset record; the current Spanish BETO asset raises a specific commercial-use question.
- Physical iPhone Safari and Android Chrome checks still require the actual devices.
- P0 source-register, human-review, reviewer and founder-disposition requirements remain separate and open. No private source was restored, processed by a hosted LLM, or used in this engineering work.
- Avatar implementation remains deferred to the week of 4 January 2027.

## 22 December 2026 — independent recovery and backup preflight tooling merged

Two further Core-only engineering changes are now merged:

- **Core PR #86** — [Spanish BERT asset-license review gate](https://github.com/Somos-Felices/veridical-mind-core/pull/86), merge commit `2c5db2b4d174d558911c7abddaac576e7fa21e1e`. PR-head Core CI #329 and Secret Scan #357 passed. It records that the MeloTTS library's MIT license does not clear separate model assets, and that the Spanish BETO model-card authors are uncertain whether all training datasets are compatible, especially for commercial use. That asset's commercial-use clearance is therefore unresolved.
- **Core PR #87** — [read-only Windows Qdrant backup storage preflight](https://github.com/Somos-Felices/veridical-mind-core/pull/87), merge commit `ee99ab4cd3a6dd82061652eff0e42238685dcaaa`. PR-head Core CI #332 passed (650 tests), including the expanded PowerShell parser check; Secret Scan #360 passed. The script `scripts/INSPECT_LOCAL_QDRANT_BACKUP_STORAGE.ps1` reports local/UNC/cloud-sync path hints, BitLocker status, ACL entries and whether the expected daily backup task exists. It does not change host settings, ACLs, tasks, Qdrant collections or backups.

### Final operator-side commands

After the Core merge is available locally, run these two commands in PowerShell from the Core repository:

```powershell
.\scripts\INSPECT_LOCAL_QDRANT_BACKUP_STORAGE.ps1
python scripts/rehearse_synthetic_qdrant_restore.py --execute
```

The first is read-only and checks the proposed backup destination (or its nearest existing parent); it does not declare the ACL compliant automatically. The second exercises only a newly created three-point synthetic collection and a fresh disposable Qdrant target. Neither command restores private snapshots or configures the daily backup task.

The repository engineering work is substantially closed. The remaining pre-January host evidence is local Qdrant restore execution, storage encryption/ACL inspection and then any permitted daily backup setup. MeloTTS still cannot be marked complete without local assets and a completed license/terms review; the Spanish BETO commercial-use caveat is explicit. Physical mobile testing still needs actual devices. P0 owner/reviewer evidence remains externally dependent. Avatar remains deferred to the week of 4 January.

## 22 December 2026 — local Qdrant rehearsal timeout and corrected isolation

### First Windows attempt — failed, with a possible synthetic test collection left behind

The operator ran the first version of `scripts/rehearse_synthetic_qdrant_restore.py` with `--source-url http://127.0.0.1:6333`. The report identified local Qdrant **1.19.1** and a temporary collection named `vm_synthetic_restore_5089fad81dff`. The run timed out after the synthetic collection had been created but before snapshot metadata was recorded. The cleanup DELETE request also timed out. The script's report stated that no pre-existing collections were read or modified, no participant content was used, and no provider calls were made. It did not report a target container or completed snapshot.

The collection may or may not remain: a client timeout does not prove the server did not complete the DELETE. Check that exact name before deleting anything. The following PowerShell is deliberately scoped to that one generated test collection; it prints only aggregate status/count and asks for the exact name before deletion:

```powershell
$ErrorActionPreference = 'Stop'
$collection = 'vm_synthetic_restore_5089fad81dff'
$uri = "http://127.0.0.1:6333/collections/$collection"
$headers = @{}
if ($env:QDRANT_API_KEY) { $headers['api-key'] = $env:QDRANT_API_KEY }

$info = Invoke-RestMethod -Method Get -Uri $uri -Headers $headers -TimeoutSec 10
$info.result | Select-Object status, points_count

$confirm = Read-Host "Type $collection to delete this exact synthetic test collection"
if ($confirm -ceq $collection) {
    Invoke-RestMethod -Method Delete -Uri ($uri + '?wait=true') -Headers $headers -TimeoutSec 30
} else {
    Write-Output 'Deletion skipped.'
}
```

If the GET fails or times out, no deletion is attempted. Do not change any other collection.

### Corrected runner — merged in Core PR #88

Core PR #88, [Isolate synthetic Qdrant rehearsal from operator database](https://github.com/Somos-Felices/veridical-mind-core/pull/88), merged at `1cc9744a9fcddc6fdab2bbd23a50f12424bff5e3`.

The replacement no longer accepts `--source-url` and cannot contact the operator's Qdrant. It starts two disposable Qdrant 1.19.1 containers from the exact immutable image digest pinned in `compose.production.yaml`, connects them on an internal Docker network, uses tmpfs for Qdrant storage/snapshot paths, and binds test REST ports only to host loopback. It creates three synthetic points, snapshots them, restores into the second container, validates exact count/vector configuration, then removes both containers (including anonymous volumes) and the network. It records a precise failing stage and sanitized error; a failed run preserves only its synthetic snapshot and summary.

PR-head Core CI run #340 passed **650 tests**, including the PowerShell parser job. Secret Scan #368 passed. The post-merge Core CI and Secret Scan were queued at the time this status was recorded.

New operator command after pulling Core `main`:

```powershell
python scripts/rehearse_synthetic_qdrant_restore.py --execute
```

Do not pass `--source-url`. Docker Desktop/Engine must be running. This validates snapshot mechanics only; it is not recovery of the historic 1 December private snapshot and does not establish host backup encryption, ACL, schedule, retention or RPO/RTO.

### Backup storage inspection result

The first read-only inspection showed that the requested `qdrant-backups` directory did not yet exist; the ACL inspected was inherited from its existing parent `VeridicalMind`. It showed `Yashas` FullControl, `SYSTEM` and `BUILTIN\\Administrators` FullControl, and `CodexSandboxUsers` ReadAndExecute. The latter principal is not confirmed as part of the approved two-person boundary. No backup folder was created and no ACL was changed. The expected daily scheduled task was `NOT_FOUND`.

The initial BitLocker cmdlet call returned a `CimException`, so encryption status remains **unverified**, not failed and not proven encrypted. Core PR #88 also adds a read-only `manage-bde -status` fallback. Re-run the inspection after pulling main and review the full ACL. Do not create the backup destination or schedule backups until volume encryption and the owner-approved ACL are proven.

## 22 December 2026 — Qdrant startup diagnostics correction merged

Core PR #89, [Preserve Qdrant rehearsal startup diagnostics](https://github.com/Somos-Felices/veridical-mind-core/pull/89), merged to Core main at `8b5e4c384acf935418e67bd6806fc14341813255`.

The follow-up isolated rehearsal from the PR #88 runner reached internal Docker network creation but the disposable source Qdrant container did not become HTTP-ready within the 90-second readiness window. The run did not create its synthetic source collection or snapshot. Cleanup reported no warnings; subsequent inspection found no containers carrying the run label and no rehearsal network. Docker Desktop/Engine was available (Docker Desktop 4.88.1; Engine 29.7.2, Linux/x86_64), and the pinned Qdrant image was present with the expected digest and linux/amd64 platform. Host TCP port 6333 accepted a connection, which is only a TCP reachability signal, not proof of Qdrant application or collection health.

The diagnostic defect in the first isolated runner is corrected in PR #89: on failure, it preserves the original failing stage and last HTTP probe error, captures disposable-container state and published-port mapping, and records a bounded tail of the container's stdout/stderr logs before removing the disposable resources. Unit tests cover readiness-error retention, diagnostic capture and sanitization.

Validation: PR-head Core CI #342 passed; PR-head Secret Scan #370 passed. Post-merge Core CI #343 and Secret Scan #371 also passed. No live Qdrant or private-source operation was part of CI.

Next local action: after pulling Core main, run `python scripts/rehearse_synthetic_qdrant_restore.py --execute` with Docker Desktop running. If readiness fails again, inspect the new run's `summary.json` under `%LOCALAPPDATA%\VeridicalMind\qdrant-recovery`; it should now include `container_diagnostics`. Do not pass `--source-url`. The prior guarded GET for the exact possible orphan `vm_synthetic_restore_5089fad81dff` failed and deletion was not attempted; its presence remains unverified. Do not inspect or delete any other collection.

The backup storage findings remain unchanged: BitLocker is unverified, `CodexSandboxUsers` ACL membership is unresolved, the daily backup task is absent, and no backup folder, ACL or schedule has been modified. Private-snapshot recovery and external beta remain blocked.

## 22 December 2026 — isolated Qdrant networking correction merged

Core PR #90, [Run synthetic Qdrant control plane inside internal network](https://github.com/Somos-Felices/veridical-mind-core/pull/90), merged to Core main at `dc51dce4f7019f2f7f989168109d5ad83497de20`.

The second Windows attempt provided the missing evidence. The disposable Qdrant 1.19.1 process was healthy and listening on `0.0.0.0:6333`, but Docker reported `6333/tcp: []` (no published host port). The old harness had attached the container only to a Docker `--internal` network while asking Docker to publish a host port. That host-to-container path is not provided by an internal-only network; the host-side readiness probe therefore failed with `URLError`. This was a harness networking defect, not a Qdrant startup failure. The exact possible orphan collection `vm_synthetic_restore_5089fad81dff` returned HTTP 404 on the guarded GET; no deletion was attempted.

PR #90 removes host port publishing entirely and places a digest-pinned Python controller plus both disposable Qdrant containers on the same internal Docker network. All Qdrant REST operations now originate inside that network via the generated container names. The target fetches the synthetic source snapshot directly over the internal network, with SHA-256 verification and snapshot priority. Each container has only the internal network attached; Qdrant storage/snapshot paths and controller work area are tmpfs. No operator Qdrant, existing collection, private content, credentials or hosted provider is used. The Python 3.11 Alpine controller image is pinned by immutable digest. Docker pre-pulls the verified images before creating the internal network if they are not cached, then container starts use `--pull=never`.

PR-head validation: Core CI #348 passed; PowerShell parser passed; Secret Scan #376 passed. Post-merge Core CI #349 and Secret Scan #377 were queued immediately after merge and are not yet recorded as passed here.

Next local action after pulling Core main: rerun `python scripts/rehearse_synthetic_qdrant_restore.py --execute`. A successful run should verify a green restored collection with three exact synthetic points and clean up all three containers and the internal network. On failure, inspect the run's `summary.json`; diagnostic logs and controller stage are preserved, and any generated snapshot is copied out of tmpfs for diagnosis. No `--source-url` argument is accepted or needed.

Backup-storage blockers remain unchanged: BitLocker is unverified, `CodexSandboxUsers` membership in the two-person ACL boundary is unresolved, and the daily backup task is missing. No backup directory, ACL or schedule was modified. Historical 1 December private snapshot recovery remains unproven; external beta remains NO-GO.

### Post-merge CI confirmation

After Core PR #90 merged, post-merge Core CI run #349 completed successfully: **656 tests passed in 10.50 seconds**, and the PowerShell parser job passed. Post-merge Secret Scan #377 also passed. Core PR #90 is merged and the internal-network controller correction is now on `main`. The local Docker rehearsal remains the only next step for validating the live synthetic snapshot/restore path; CI does not run Docker or access an operator Qdrant service.
