# Current Project Status — Evidence Snapshot

**Snapshot date:** 19 December 2026 (Asia/Kolkata).  
**Authority:** Cristian's latest explicit owner decisions relayed on 19 December; current main-branch code; dated validation results.  
**Evidence qualification:** This is a reviewed repository/status snapshot, not a live deployment check. No Windows runtime, private environment secrets, local Qdrant data or participant-source files were accessed in this GitHub review.

## Current owner direction

Cristian's 19 December decisions are controlling for current implementation and supersede conflicting older release/provider plans:
- One complete Cristian/FMT vertical slice first, then replicate.
- The 31 December 2026 beta date is withdrawn as unrealistic.
- No changes to biography, first-person representation or language.
- Local/synthetic LLM processing only pending separate written approval. Future production provider account must be company-owned (Veridical Mind SpA), approved first-person text only, with hard cap and per-request logging.
- Evaluate ElevenLabs versus local voice. Cristian creates and verifies his own voice clone first; paid subscriptions remain on hold.
- Free HeyGen test-avatar spike only, synthetic data only. No participant footage or purchases.
- Shared access code is internal demo only. External beta needs individual accounts, roles, stronger admin auth, per-avatar permissions, session expiry and revocation.
- Stay local; research hosting options only.
- Session-only memory; no cross-session personal memory, raw audio/video retention, minimal audit logs and deletion on request.
- No medical/clinical claims until Cristian appoints the FMT reviewer.
- No purchases without a written provider/plan/cost/data-terms request and written approval; auto-renew and auto-reload off.
- Cristian owns permissions, participant revocation and emergency shutdown. Yashas owns technical operations, monitoring and backups.

See `08_DECISIONS/2026-12-19_CRISTIAN_OWNER_DECISIONS_AND_ENGINEERING_RESUMPTION.md`.

## Current repositories and engineering baseline

| Repository | Default branch / SHA | Reviewed state |
|---|---|---|
| Core | `main` / `d1e6f24fdd83b7822284e9363831acd255927399` | 19 Dec review confirms provider factory defaults to `LLM_PROVIDER=off`, Category C suppression and a hosted-provider pause for real corpus. |
| Investor Demos | `main` / `9d9269ec4aed479276b5a7fd29b03b81fb8e027b` | 19 Dec review confirms shared-code internal demo, signed session cookie/rate limiting and media unavailable/provider_not_configured. |
| Knowledge Hub | `master` / `29c2910e8602e79ab19346806f13c4ee0dde58c7` | Owner decision record PR #19 merged; latest status/change-history snapshots updated. |

Previously reported results include 485 Core tests and 41 Investor tests passing, plus a synthetic E2E pass. In addition, the complete Core CI and Secret Scan passed on both PR #47 and PR #48 heads and post-merge `main`. Investor Application CI and Secret Scan also passed on PRs #9 and #10 and post-merge `main`. PR #11 also passed both checks after its expiry-sweep correction and was merged. Synthetic E2E covers plumbing and synthetic data only; it does not prove FMT corpus correctness, external-beta readiness or live media.

## P0 and FMT state

P0 formal acceptance remains **OPEN** pending independent adjudication and human validation. The FMT 20-case factual catalogue in Core remains `EVIDENCE_DEPENDENCY_UNAVAILABLE` because approved FMT source/version/locator references are absent. The synthetic adversarial suite is useful control evidence but does not count as FMT factual acceptance. Do not alter frozen labels, thresholds or evaluation data to force a pass.

The owner-evaluation script explicitly blocks real-corpus OpenAI processing under the current pause. Do not enable OpenAI for real first-person material, even where historic scope artifacts contain purpose-bound metadata. Local-only processing is the current route once the exact permitted source files, manifest and point mapping can be verified.

## Current FMT slice status

**Ready to implement on synthetic/local fixtures:** local pipeline, source governance, server-side identity routing, Category A/B/C control, Category C suppression, synthetic adversarial validation, internal demo session path, minimal audit and provider-neutral media contracts.

**Blocked by owner/source evidence:** production FMT factual acceptance until approved first-person source package and exact locators are available; any clinical claims until reviewer is named; provider-backed voice/avatar using participant assets; hosted LLM until separate written approval; external beta until individual-account/roles/admin/per-avatar/expiry/revocation requirements pass.

## Current operations

- Keep normal Core generation off.
- Remain local; no cloud resource provisioning or provider subscription.
- Maintain current internal demo as internal-only.
- No cross-session personal memory or raw A/V retention.
- Implement/verify deletion, backup and restore interactions before external beta.
- Emergency containment may disable an affected service/identity; restart requires Cristian's written approval.
- The incident/shutdown procedure is in the 19 December owner-decision record.

## Proposed engineering dates (not approved commitments)

| Target | Milestone |
|---|---|
| 15 Jan 2027 | P0 human review and owner disposition proposal |
| 29 Jan 2027 | P0 accepted baseline + approved FMT text/source freeze proposal |
| 26 Feb 2027 | Local FMT text vertical-slice proposal |
| 19 Mar 2027 | Synthetic/local voice and avatar evaluations |
| 9 Apr 2027 | FMT internal integration candidate |
| 30 Jun 2027 | External-beta readiness candidate |

All downstream dates depend on P0 acceptance in January, source availability, owner and reviewer response, and passing the corresponding acceptance gates. The dates are engineering proposals and have not been confirmed by Cristian.

## Historical snapshots

Older dated content below is retained as history and must not be treated as the current state where it conflicts with the 19 December owner update or current main-branch code.


## 19 December 2026 — PRs merged and CI verified

The continuation documentation has now been merged into the two application repositories:
- Core PR #46 merged to `main`: `f1dd1421ac7093a355a18786797e560c47d356c5`. Core CI and Secret Scan both passed on the PR head.
- Investor Demos PR #8 merged to `main`: `16af617ebd5e4e4c6e6985dfc06bd2cdf143b885`. Investor Application CI and Secret Scan both passed on the PR head.
- Knowledge Hub PR #19 was already merged to `master`.

These are documentation-only application PRs. Passing CI verifies repository checks, not local Qdrant factual FMT acceptance, external-beta readiness, production deployment or provider approval. No runtime tests against private local assets were possible through GitHub.


## 19 December 2026 — Core session lifecycle implementation merged

Core PR #47 was merged to `main` as `c79fdd1030089db0136a151d994f860723be56fc` after the full Core CI suite and Secret Scan passed on PR head `65078f45db80c1c6fff7dc7bbec17930fd37d7e7`.

The merge contains actual runtime changes, not just documentation:
- `src/avatar/session.py`: session operations now acquire the registered session in a consistent manager-to-session lock order; expiry, removal and active operations no longer race across separate map/session locks.
- `begin_turn` validates state before recording the final-event ID, so a rejected transition no longer consumes that ID and blocks a valid retry.
- Event IDs reject blank values and are capped at 256 characters.
- `src/avatar/orchestrator.py`: expiry cancels active presentation, bounds the cancel wait, and clears stale runtime and VAD endpoint state.
- Added regression tests for retry-safe event handling, expiry cancellation/capacity reclamation, event-ID validation and orchestrator runtime cleanup.

This improves session correctness but does not close the FMT source-evidence, P0 human-review, external-beta identity-provider or production-deployment gates. The post-merge Core CI and Secret Scan runs were in progress when this entry was written.

## 19 December 2026 — media job lifecycle fixes merged and verified

**Core PR #48**: https://github.com/Somos-Felices/veridical-mind-core/pull/48 — merged to `main` at `d1e6f24fdd83b7822284e9363831acd255927399`.

- `src/avatar/jobs.py` now uses a re-entrant lock around registry reads, creates, pruning, cancellation and state transitions. Cancellation uses `threading.Event`, because Core's job API handlers are synchronous/threadpool handlers. Atomic snapshots and event recording prevent late playback events from replacing terminal states.
- Core avatar status, registration, playback-event and presentation-report routes use those registry methods rather than mutating shared job objects.
- Regression tests cover concurrent capacity admission, cancel-versus-complete races, event idempotency and session ownership.
- Full Core CI and Secret Scan passed on PR head `f71bbfbc6eaea3128fa86f853ee0be66d0ec024f` and post-merge `main`.

**Investor Demos PR #9**: https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/9 — merged to `main` at `ebfd1c62a83253b5bc45687455edfa86267ab84a`.

- Terminal media-job states are now idempotent; contradictory late failure/interruption events cannot overwrite a completed/cancelled/failed job.
- Provider work returned after cancellation/session teardown is discarded before protected buffers are stored.
- Duplicate shadowed event handler removed. Browser acknowledgement handling only applies state/cleanup for matching terminal outcomes.
- Added integration tests for late failure after completion and a provider that returns buffered output after cancellation.
- Investor Application CI and Secret Scan passed on PR head `77fc90082961fb3e4382a04835b7855747fb633e` and post-merge `main`.

These are code-level lifecycle correctness fixes. They do not satisfy the FMT source/version/locator evidence gate, independent human review, external-beta identity-provider selection, or production deployment requirements. The deployment topology remains one replica while state is process-local.

## 19 December 2026 — Investor application expiry and memory-scrubbing follow-through

**Investor Demos PR #10** merged at `11b0ecf6fca28e8b574d588299f27c42170ae77f` (provider-owned buffers are zeroed after protected copies are made; intermediate stream chunks and aggregation buffers are scrubbed; integration test confirms protected playback survives until terminal deletion). CI and Secret Scan passed.

**Investor Demos PR #11** merged at `9d9269ec4aed479276b5a7fd29b03b81fb8e027b`: https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/11. A periodic bounded cleanup sweeps expired in-memory protected media even without incoming requests, revokes expired server sessions, aborts/removes their jobs, expires jobs at TTL and clears the timer on server close. An injected-clock integration test checks that stored buffers are zeroed, entries/jobs disappear and the expired session is rejected. The final PR head `b3ed5c5027f6d9330cd0610f2b140c6a4d8e268c` passed Investor Application CI and Secret Scan.

This closes a real cleanup gap in the in-memory single-instance demo. It does not replace persistent multi-replica storage or meet external-beta account, source, clinical, reviewer or deployment gates.