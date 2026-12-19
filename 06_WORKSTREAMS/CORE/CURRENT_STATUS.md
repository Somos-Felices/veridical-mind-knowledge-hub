# Core Engineering and Evidence-Governed Engine — Current Status

**Snapshot:** 19 December 2026 (Asia/Kolkata).  
**Core main:** `d1e6f24fdd83b7822284e9363831acd255927399`.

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

## Prior verification report (not rerun in this update)

The last recorded clean main validation was 485 passing Core tests; Investor Demos 41 passing tests; synthetic E2E passed in the separate report. This GitHub documentation update did not execute those suites or a local Qdrant runtime.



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