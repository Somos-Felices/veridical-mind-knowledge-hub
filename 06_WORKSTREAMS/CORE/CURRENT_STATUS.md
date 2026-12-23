# Core Engineering and Evidence-Governed Engine — Current Status

**Snapshot:** 23 December 2026 (Asia/Kolkata).  
**Core main:** `e92913983378945f569a67722635c4bd613a923b`.

## Current provider and policy state

- Normal Core generation defaults to `LLM_PROVIDER=off`.
- Category C suppresses LLM invocation before provider use.
- While Cristian's 19 Dec pause is in force, hosted generation is permitted only for the repository's isolated synthetic public E2E fixtures, where every selected evidence item has `source_type=synthetic_e2e_test` and `metadata.sensitivity_level=synthetic_public`.
- Source-level external-processing metadata, historic owner-evaluation markers and a configured API key do not override the latest owner pause.
- The owner-evaluation runner explicitly stops real-corpus OpenAI requests. Do not weaken the pause or mutate source metadata/manifest to force a run.
- The optional local Ollama provider remains an explicit opt-in; it must stay on loopback. Local processing does not grant source approval or public/Investor audience permission.
- Embeddings and optional NLI evaluation remain local.

## Current Core implementation

The inspected request path is FastAPI -> identity/request validation -> QueryService -> local embedding -> Qdrant retrieval -> IR ranking -> MCG / optional facet evidence gate -> GenerationGateway or deterministic RPA -> MRM. Source governance is fail closed. Investor query routes resolve identity and corpus on the server, filter exact corpus/approval/permission fields, and serialize sanitized evidence.

Category A/B can reach generation only when provider and data gates permit it. Category C is a control-flow refusal and never invokes the generation adapter. Avatar orchestration revalidates consent scopes before media work; Category C does not invoke TTS or renderer.

## FMT factual evaluation

`evals/phase6/fmt_factual_catalog.jsonl` contains 20 stable FMT factual cases. All remain `EVIDENCE_DEPENDENCY_UNAVAILABLE` because approved source/version/locator mappings are absent. Synthetic adversarial turns exercise fail-closed and abstention paths but do not count as FMT factual acceptance. Do not change frozen IDs/labels/thresholds to obtain a result.

The owner-evaluation path for historical five-source private first-person material is not currently usable for hosted processing: Cristian's 19 Dec direction is local/synthetic only until separate written approval, and the script explicitly blocks real-corpus OpenAI. Do not modify data/markers to bypass the policy. Local factual evaluation still requires the actual authorized local source package, manifest and Qdrant point map.

## Remaining Core work, in priority order

1. **P0 acceptance evidence:** preserve frozen benchmark; complete independent Q43 adjudication and human answer/source/locator/language review when Cristian supplies the promised reviewer register, criteria and secure transfer path.
2. **FMT local slice:** obtain/verify owner-approved text source/version/exact locator package before factual activation. Implement against synthetic/local fixtures in the meantime. Preserve biography, first-person representation and language.
3. **Privacy/operations:** session-only flow, minimal/redacted logs, deletion request handling, backup/restore with revocation replay and incident containment.
4. **Provider tests:** ElevenLabs/local comparison and HeyGen free test-avatar spike only on safe synthetic data; no participant upload, paid plan or provider activation.
5. **Release safety:** external beta must use individual accounts, role controls, stronger admin auth, per-avatar permissions and server-side expiry/revocation; internal shared-code app remains internal only.

## Latest verified CI (19 December 2026)

Current Core main `e92913983378945f569a67722635c4bd613a923b` passed Core CI #359 (**673 tests in 8.63 seconds**), PowerShell parsing, and full-history Secret Scan #388. This is repository automation, not a run against the private FMT corpus or local Windows/Qdrant environment.



## 19 December 2026 — session lifecycle hardening merged

Core PR #47 merged at `c79fdd1030089db0136a151d994f860723be56fc` after full CI and Secret Scan passed on PR head `65078f45db80c1c6fff7dc7bbec17930fd37d7e7`.

Runtime changes:
- Session operations now acquire a registered record with consistent manager-to-session locking, preventing expiry/removal from racing state transitions.
- `begin_turn` checks the conversation state before consuming the final event ID; invalid-state attempts can be retried without being treated as duplicates.
- Event IDs must be nonblank and no longer than 256 characters.
- Expired avatar sessions cancel active presentation and clear runtime/VAD state, with a bounded presenter-cancel wait.
- New regression tests cover each of these behaviours.

Full Core CI and Secret Scan also passed on PR #48 head `f71bbfbc6eaea3128fa86f853ee0be66d0ec024f` and post-merge `main`. This work closes a session-lifecycle correctness gap only; it does not satisfy source-backed FMT acceptance, Q43 independent review, external-beta authentication, deployment or provider-approval gates.

## 19 December 2026 — media-job registry and API concurrency fix

Core PR #48 merged at `d1e6f24fdd83b7822284e9363831acd255927399` after full CI and Secret Scan passed on the PR head and after merge. Registry state changes are protected by a re-entrant lock; synchronous job APIs now use thread-safe cancellation events, consistent snapshots and atomic event recording. A late failure cannot overwrite completed/cancelled state. The API no longer mutates job objects outside the registry. Concurrency tests cover capacity races and cancel-versus-complete ordering.

Investor Demos PR #9 merged at `ebfd1c62a83253b5bc45687455edfa86267ab84a`. It applies terminal-state idempotency to the browser/media job flow, discards buffered provider assets returned after cancellation, and removes a duplicate shadowed event handler. Full Investor Application CI and Secret Scan passed both on PR head and post-merge `main`.

The remaining blockers below are unchanged: source-backed FMT factual acceptance, independent Q43/human review, owner-approved external authentication/storage selection, environment verification and release authorization. These runtime fixes do not make the product ready for external beta.

## 19 December 2026 — provider governance and runtime closeout

Merged Core PRs #49–#60 on main (33565497a6ab6ea1e9b958fa1d236c08b8bc7c98):
- External Langfuse telemetry requires a separate explicit approval flag, non-placeholder approval reference, credentials and explicit HTTPS destination. It is default-off; credentials alone do not authorize telemetry. Source and built observer remain synchronized.
- MRM records are thread-safe across bounded in-memory retention, JSONL rotation/appends and audiovisual enrichment. Trace lookup is lock-protected.
- Avatar session state is returned only as immutable snapshots. State-checked event acceptance is atomic for VAD, partial and input-error events; invalid-state events do not consume IDs. Cancellation state is exposed as a boolean rather than a mutable internal Event.
- ElevenLabs and LiveAvatar require separate written approval references in runtime readiness and deployment validation; example settings keep them blank and providers disabled.
- First-Cristian sequence does not require future participants' voice IDs until their corpus mappings exist. Unconfigured identities remain not_configured.
- LiveAvatar LITE only accepts the official public Sandbox avatar ID; participant-specific avatar IDs are not used in LITE.
- Runtime provider readiness rejects embedded placeholder/synthetic/fake values.

Verified: PR #60 final head and post-merge main passed Core CI and Secret Scan; current Core CI reports 511 tests passed. These readiness tests make no external provider calls.

P0 source evidence, reviewer designation, confidentiality/secure channel, human validation and formal acceptance remain open. The Q36 source-owner disposition has been received; independent Q43 review remains pending. No new corpus data or labels were modified.

## 20 December 2026 — session, configuration and provider hardening merged

Merged Core PRs #61–#64 to main:
- PR #61: finite positive session TTL validation, oversized TTL rejection and strict positive-integer `max_sessions`.
- PR #62: robust Langfuse HTTPS URL parsing/validation before client initialization; source and built copies synchronized.
- PR #63: embedded placeholder/example/test-only/fake marker rejection across corpus IDs, permissions, disclosure labels, voice IDs and avatar IDs. Synthetic and fixture identifiers remain valid local/demo values.
- PR #64: finite timeouts capped at 120 seconds, retry backoff capped at 30 seconds, and strict integer validation for PCM chunk size, retry counts and LiveAvatar session duration.

Final Core main: `0b6cb3b85cec683f5cf843f3d855206b3679a597`. Post-merge Core CI passed (572 tests) and Secret Scan passed. All changes are constructor/configuration and API guardrails; no provider calls were made.

Q36 source-owner disposition has been received. Independent Q43 review remains pending Cristian's reviewer register, named reviewer, secure worksheet transfer and confidentiality terms. The approved FMT source package/version/manifest/hashes/locators and local Qdrant staging validation remain outstanding. Last recorded human-review counts remain 0/14 answer, 0/20 locator and 0/14 language reviews. The historical frozen benchmark remains unchanged and below the proposed Category A recall floor. No new corpus data or labels were modified.

## 20 December 2026 — synthetic voice harness and emergency shutdown merged

Core PRs #65–#68 are merged to `main`:
- PR #65: opt-in, dry-run-default HeyGen LiveAvatar Free-plan smoke using the official public Sandbox avatar, generated non-speech PCM only, LITE, 120-second cap and no raw A/V persistence. The actual HeyGen account smoke remains unexecuted pending Free-plan confirmation and a local credential.
- PR #66: corrected Core's PCM16 mono 24 kHz maximum chunk to 24,000 bytes, exactly 500 ms, with the exact boundary tested.
- PR #67: offline-only MeloTTS evaluation harness with 40 synthetic prompts (20 EN/20 ES), clean reviewed engine checkout, local EN/ES model files and hash-verified license/terms record, pinned offline BERT cache, dry-run default and no provider calls. No model downloads or local benchmark run have occurred.
- PR #68: default-off `CORE_EMERGENCY_SHUTDOWN` switch blocks all non-probe routes with 503 plus request ID and retry hint; the runbook defines Cristian's shutdown/restart authority and the required operational checks.

Final Core main: `858288428a3e637f1f761c961dd0e68f68ca627d`. Post-merge Core CI passed (591 tests) and Secret Scan passed.

## 20 December 2026 — emergency shutdown latch merged

Core PR #69 merged at `354123d768164d4ac04c2f555407de4b48314726`. `CORE_EMERGENCY_SHUTDOWN=true` is now latched in app state on the first request after activation; changing the environment variable back to false in-process does not reopen routes. A process restart is required to clear the latch. The regression suite verifies that behavior. Post-merge Core CI passed with 592 tests and Secret Scan passed on main SHA `354123d768164d4ac04c2f555407de4b48314726`.

## Current Core status — 20 December 2026

Core main is cff2eaf766fea20f32336cb07f14463096c6dd0e. PRs #70–#72 are merged:
- PR #70: immutable model commit revisions and offline BERT tokenizer/config/vocabulary checks.
- PR #71: whole-process peak RSS and per-language CUDA VRAM telemetry; real BERT masked-LM weights or complete safe shards required; malformed/path-traversing shard-index values fail closed.
- PR #72: operator config checker defaults to generation off, 24,000-byte / 500 ms PCM documentation and exact synthetic smoke payload verification.
Post-merge Core CI passed 601 tests and Secret Scan passed. No open Core PRs remain.

Generation remains off by default. External generation is limited to the isolated synthetic public test fixture path; no real-corpus OpenAI processing. Provider adapters remain disabled. Core emergency shutdown is latched until process restart; Cristian owns written restart approval.

The local MeloTTS harness has not been run with real model assets; the HeyGen account smoke has not been executed. Approved FMT source/version/locator evidence and the local Qdrant staging mapping remain outstanding. Q36 disposition is received; Q43 reviewer/secure worksheet and human reviews remain pending. Frozen benchmark remains unchanged.

## Qdrant recovery status — 20 December 2026

The local infrastructure check on 1 December 2026 verified snapshot byte counts and SHA-256 values for both development collections, but the isolated restore attempt failed with Qdrant WAL deserialization errors. Snapshot creation/integrity is not equivalent to recovery verification. The restore blocker cannot be resolved via GitHub: the local Qdrant version/image digest, snapshot files and failure logs are required. No claim of successful backup/restore is made. Do not overwrite or modify the source collections. Production ingestion remains blocked pending a successful isolated restore plus encrypted off-host backup destination, access and retention decisions.

## Current Core main — 20 December 2026

Core PR #73 merged at `75c866ef28971746f63f05ff5915c46413513ed9`. The local MeloTTS evaluation report now records exact Python/platform and installed Torch, torchaudio, Transformers, NumPy and soundfile distribution versions. PR-head Core CI passed 602 tests; Secret Scan passed; post-merge Core CI passed 602 tests and Secret Scan passed. Core main has no open PRs.

## Session privacy cleanup — merged 20 December 2026

Core PR #74 merged at `47dd73fc80ba48b90ce68d1c7d318a4315f51626`. Core now binds Investor query traces to the opaque 24-character session ID provided by the trusted Investor server. Authenticated `POST /investor-demo/session/end` removes that session's in-memory MRM trace records (including vectors and source references) and session-owned media-job registry entries; active jobs are cancelled. Presentation metrics must match the exact bound session. Bounded logout tombstones make a query finishing after logout fail closed and self-purge rather than reattach its trace. Session deletion remains available during Core emergency shutdown.

Core CI passed 611 tests and Secret Scan passed on final main. Investor PR #22 is also merged; its server aborts active session queries and requests Core cleanup on logout, expiry and emergency shutdown. The cleanup retry queue contains opaque session IDs only.

Persistent MRM JSONL and optional Langfuse records remain aggregate-only. In-memory MRM/session/job state is process-local; retain one Core replica. A multi-replica deployment requires a separately reviewed shared state and session ownership design.

## 22 December 2026 — P0 implementation baseline after PRs #77–#81

Live default-branch head checked: `b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82`.

- PR #77: partial-evidence B behaviour, bilingual response routing, aggregate audit archive and retention/deletion policy.
- PR #78: strict owner manifest, 60-case A/B/C evaluation catalogue, locked holdout tooling and local evaluator.
- PR #79: exact source-line hash → source-version/document/point-source/locator binding and live Qdrant payload validation/preflight.
- PR #80: loopback-only, bearer-protected, exact-scope owner FMT query route; local Ollama required; hosted generation/external telemetry rejected; scope echo returned; no media.
- PR #81: P0 aggregate audit metrics including denominators, per-class precision/recall/F1, macro-F1, confusion matrix, EN/ES subgroup metrics, sanitized review counts, source/locator traceability and safety violations.

PR #80 head passed 634 tests and Secret Scan; PR #81 validated head passed 638 tests and Secret Scan. These are repository CI results on PR heads and synthetic fixtures, not private-source factual evaluation or local user-machine validation.

The current owner-approved scope remains exactly 38 records (28 BIO, 10 testimonies), 21 pending and all others excluded. Exact source register, immutable source versions, line hashes, locators and Qdrant point identity mapping are not yet verified here. The local owner route remains disabled until the exact source and owner-scope gates are complete. The private-source LLM path remains local-only; no hosted provider processing.

P0 remains OPEN. Outstanding work includes exact source mapping, frozen 60-case real-source evaluation, owner and independent human reviews, Qdrant preflight, isolated encrypted restore rehearsal, operational checks and written owner disposition by the 31 January target.


## 23 December 2026 — current-main PR and CI closeout

**Current Core main:** `a9aada47d21df3f6544ff419ea4cd21751d16f05`.

Core PR #94 is merged and supersedes the old draft PR #82, which is now closed. PR #94 refreshes the Cristian-only custom LiveAvatar LITE path onto current main. The change keeps all media flags false and requires separate owner-likeness and provider/plan approval references. It is preparation code; no provider key, voice ID, custom avatar ID, live session, participant media or provider request was used.

Post-merge Core CI run #359 passed **673 tests in 8.63 seconds**; PowerShell parse passed; full-history Secret Scan #388 passed.

Active work:
- [Core #95](https://github.com/Somos-Felices/veridical-mind-core/issues/95): exact 38-record register, source/version/hash/locator/Qdrant mapping, frozen 60-case evaluation and reviews.
- [Core #96](https://github.com/Somos-Felices/veridical-mind-core/issues/96): Core session route, A/B/C → TTS → LiveAvatar LITE integration and lifecycle tests.
- [Core #97](https://github.com/Somos-Felices/veridical-mind-core/issues/97): private Qdrant restore and operational backup controls.
- [Core #98](https://github.com/Somos-Felices/veridical-mind-core/issues/98): real local bilingual TTS asset/license/quality evaluation.

P0 remains OPEN. The owner source register has not yet been received; do not infer source identities from counts or staging points.


## 23 December 2026 — Avatar Guard direct-runner fix merged

The operator's 22 December Avatar Guard run had 4/5 checks pass. Core compilation, the then-current PR #82 full test suite (651), Core whitespace check and Investor tests (72) passed. The default LiveAvatar Sandbox dry-run failed with `ModuleNotFoundError: No module named 'src'` because direct script execution from the temporary worktree did not put the repository root on Python's import path. No provider call was made.

Core issue [#100](https://github.com/Somos-Felices/veridical-mind-core/issues/100) is closed by Core PR [#101](https://github.com/Somos-Felices/veridical-mind-core/pull/101), merged at `a9aada47d21df3f6544ff419ea4cd21751d16f05`. The fix uses a script-relative repository-root bootstrap and adds an external-working-directory subprocess regression test with `PYTHONPATH` removed. PR CI #361 passed **674 tests in 9.62 seconds**, PowerShell parsing passed and Secret Scan #390 passed. Post-merge Core `main` CI #362 then passed **674 tests in 7.20 seconds**, PowerShell parsing passed and Secret Scan #391 passed. PR #94's separate 673-test evidence is for the earlier provider-configuration preparation.
