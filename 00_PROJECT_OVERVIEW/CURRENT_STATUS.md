## 23 December 2026 — Avatar Guard follow-up

Core PR #94 merged the Cristian custom LiveAvatar configuration/readiness preparation. Core PR #101 then fixed the Avatar Guard standalone smoke-script import-path failure and merged to `main` at `a9aada47d21df3f6544ff419ea4cd21751d16f05`. PR CI #361 passed **674 tests in 9.62 seconds**, PowerShell parsing passed, and Secret Scan #390 passed. Post-merge Core `main` CI #362 then passed **674 tests in 7.20 seconds**, PowerShell parsing passed, and Secret Scan #391 passed. Issue #100 is closed. The regression test launches the script by file path from an external working directory with `PYTHONPATH` removed and verifies the expected no-network dry-run JSON.

No provider API call, participant media upload, purchase or avatar creation was part of this fix. The real Cristian/mother live avatar and source-driven session path remain open under Core #96 and Investor #26; account/provider entitlement and the exact approved source register remain external dependencies.

---

# Current Project Status — Evidence Snapshot

## 23 December 2026 — cross-repository engineering closeout

All four tracked repositories have been reviewed for open pull requests. **Open PR count: zero.** The canonical repository/issue status is in `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md`.

| Repository | Current default branch SHA | PR disposition / validation |
|---|---|---|
| Core | `a9aada47d21df3f6544ff419ea4cd21751d16f05` | PRs #94 and #101 merged; old PR #82 closed as superseded. Post-merge Core CI #362: 674 tests passed in 7.20s; PowerShell parser and Secret Scan #391 passed. |
| Investor Demos | `4ff68136758be7011ad08a9d12709d607677d0a8` | No open PR; latest available CI 72/72 tests and Secret Scan passed. Production media remains unconfigured. |
| Public site | `9c8de8941433a29d0d8ad2eeb333618202d552c9` | PRs #1 and #4 merged; post-merge Site CI #8 and Namecheap deployment #9 passed; npm audit reports 0 vulnerabilities. |
| Knowledge Hub | master updated after PR #41 and #43; closeout docs synchronized | PR #41 and #43 merged; this repository is documentation/memory infrastructure. |

### What changed
- Core PR #94 refreshes Cristian's custom LiveAvatar LITE preparation onto current Core main. It adds separate owner-media and provider/plan approval references, server-selected avatar/configuration, fail-closed readiness and deployment validation, and deterministic regression tests. It does not create a live avatar or activate provider flags.
- The stale Core PR #82 is closed as superseded by #94; it is no longer an open review request.
- Public site PR #1 removes an unused Render API build variable and unused local Core proxy, adds pull-request lint/build CI, updates the README and runs lint before FTPS deployment.
- Public site PR #4 refreshes compatible dependency lockfile versions; post-merge `npm ci` and `npm audit --audit-level=low` pass with 0 vulnerabilities. Site issue #3 is closed; issue #2 remains open for the manual production/accessibility smoke.

### Remaining work
Active issues are assigned and cross-linked in the repository issue register: Core #95–#99, Investor #26–#27, Site #2 (Site #3 closed), and Hub #42. P0 remains OPEN; external beta remains NO-GO. The first avatar demo target remains 11–15 January 2027, not a completed milestone.

No provider call, paid upgrade, media upload, Render shutdown, private-source ingestion, or budget change occurred in this repository closeout.

---

## 23 December 2026 — owner follow-up, provider research and Render audit

Cristian's latest follow-up is recorded in `02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_ACCOUNTS_SOURCE_RENDER_FOLLOWUP.md`. Execution checklist: `09_TRACKING/2026-12-23_CRISTIAN_FOLLOWUP_EXECUTION.md`.

### Owner direction received
- Use the existing paid HeyGen and ElevenLabs accounts under `somosfelicesai@gmail.com`; do not create accounts. Cristian will invite `yxshas565@gmail.com`, or provide a restricted Drive API key if a plan cannot add members.
- Verify actual plan features, API access, seat types, voice cloning, data retention and incremental cost. No extra purchase without an itemized estimate and written approval.
- Cristian will place the exact 38-record register in the restricted `VM P0 Review` Drive folder before 4 January 2027.
- Draft the 60 cases and expected A/B/C categories from those approved records for Cristian's review and approval.
- Inspect the Render Core service, its data and billing owner; stop it only if verified unnecessary.
- Budget reconciliation is being handled separately by Yashas; no funding balance is asserted in this Hub update.

### New preparation artifacts
- `12_RESEARCH/2026-12-23_PROVIDER_PLAN_AND_DATA_HANDLING_REVIEW.md` — official plan and feature comparison, architecture, workspace/API considerations and data-retention constraints.
- `09_TRACKING/2026-12-23_P0_CASE_DRAFTING_PROTOCOL.md` — source-bound case authoring, A/B/C semantics and holdout lock protocol.
- `09_TRACKING/2026-12-23_P0_60_CASE_ALLOCATION_TEMPLATE.csv` — 60 blank slots: 20 A, 20 B, 20 C; 30 English and 30 Spanish questions; 20 English-question/Spanish-source slots. No question, answer, source ID, hash or locator has been invented.
- `09_TRACKING/2026-12-23_RENDER_SERVICE_INVESTIGATION.md` — GitHub source-level audit, URL discrepancy and safe Render inspection/shutdown sequence.

### Provider findings requiring account verification
- Standard HeyGen and LiveAvatar are separate paid/credit products. A paid standard HeyGen subscription does not prove LiveAvatar entitlement. LiveAvatar LITE is the target mode because Core must remain the answer authority; the existing standard account, separate LiveAvatar plan, credits and custom-avatar entitlement must be inspected after invitation.
- ElevenLabs clone creation and runtime TTS have different data-handling constraints. Cristian must create and verify his own PVC. Official provider documentation says voice-cloning endpoints are not Zero Retention Mode eligible; only selected Enterprise customers have ZRM for eligible TTS/API calls. Core's current ElevenLabs adapter requires the ZRM approval gate. Do not bypass this or send private-source answer text to a non-approved endpoint.
- No provider credentials, media, API calls, clone, purchase or live session have been made.

### Render source review
The current public site repository `main` at `915d72307105d3495c3e8fa1299efbe77c74925e` is a static React site deployed by FTPS to Namecheap. The inspected runtime source does not call the Render Core URL. The deployment workflow sets `VITE_API_BASE_URL` to `veridical-mind-core.onrender.com`, but the inspected app does not consume it. Cristian's message names `veridical-mindcore.onrender.com` (without the hyphen between `mind` and `core`), so there is also a hostname discrepancy.

This does not prove the Render instance is unused by Investor Demos, another client, a job or an operator. Live service status, persistent disk/database contents, dependent consumers and billing owner are unknown until read-only Render workspace access is granted. No service was stopped or deleted.

### Current repository and test baseline
- Core `main`: `379492205e3827cff9e4101bf235a10d84a95312`; latest 660-test GitHub CI and Secret Scan passed. Core PRs #91–#93 merged and corrected the disposable synthetic Qdrant restore controller/cleanup path.
- Investor Demos `main`: `4ff68136758be7011ad08a9d12709d607677d0a8`; latest CI reported 72/72 tests passing and Secret Scan passed.
- Public site `main`: `915d72307105d3495c3e8fa1299efbe77c74925e`; latest reviewed deployment workflow run previously succeeded; no fresh live browser audit is claimed.
- Knowledge Hub update is being prepared on a documentation-only branch.

### Recovery rehearsal — successful synthetic result, private recovery still open
The final operator-run isolated synthetic Qdrant restore passed on 22 December at 10:01:55 UTC (run `20261222T100155Z-cc9d78e9`). Source and target were Qdrant 1.19.1; restored collection was green with 3/3 points, 8-dimensional Cosine vectors. Snapshot size was 8,539,136 bytes and SHA-256 `ef49c937575563e9773422a164a85b22e97a4a1dc2987f2f04fb775986e79c89`. Only disposable containers/internal Docker network were used; operator Qdrant was not contacted, and ephemeral resources were cleaned. This does not prove recovery of the historical 1 December private snapshot; its WAL deserialization issue remains unresolved. Backup encryption, ACL, daily schedule, retention, revocation replay and measured RPO/RTO remain open.

### P0 and release boundary
P0 remains **OPEN**. The exact register is not yet available, so the 60 case rows are allocation placeholders only. The historical 20-case diagnostic remains unchanged and is not the new acceptance holdout. Owner reviews, independent Q43/language review, exact source/locator traceability and Cristian's final written disposition remain required. External beta remains **NO-GO**. The first internal avatar demonstration remains an engineering target for 11–15 January 2027, not a promise or external-release authorization.

No Render, provider, account, source, budget or production setting was changed by this preparation.

---

## Independent engineering closeout — 22 December 2026

The independently mergeable Core and Investor engineering changes are merged, and the local one-command closeout was executed successfully on the operator's Windows machine.

### Merged repository changes

- **Core PR #83** — [one-command independent engineering closeout](https://github.com/Somos-Felices/veridical-mind-core/pull/83), merge commit `d8d024c6482e268564284a32e104b2a4f9d03ef1`. Adds the Windows closeout runner, sanitized JSON/Markdown reports, synthetic-public OpenAI E2E orchestration and PowerShell parser validation. PR-head Core CI run #323 and Secret Scan run #351 passed.
- **Core PR #84** — [restore PowerShell PATH after closeout](https://github.com/Somos-Felices/veridical-mind-core/pull/84), merge commit `e6a547e7e63b5ceef60fca493de510130e165d19`. Core CI run #325 and Secret Scan run #353 passed.
- **Investor Demos PR #25** — [loopback-only synthetic E2E mode](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/25), merge commit `4ff68136758be7011ad08a9d12709d607677d0a8`. Investor Application CI run #72 and Secret Scan run #104 passed on the PR head; post-merge CI run #73 and Secret Scan run #105 also passed.
- **Knowledge Hub PR #32** and **PR #33** merged the prior and current engineering status/plan updates.

### Local closeout result

The operator updated Core and Investor to the latest `main` branches and ran `scripts/RUN_INDEPENDENT_ENGINEERING_CLOSEOUT.ps1` on 22 December 2026.

**Result: `INDEPENDENT_CHECKS_PASS` — 8 passed, 0 failed, 0 blocked, 0 skipped.**

| Check | Result |
|---|---:|
| Python 3.11 runtime | PASS — 3.11.9 |
| Core dependency consistency (`pip check`) | PASS |
| Core compilation | PASS |
| Core full test suite | PASS — **638 passed** |
| Core `git diff --check` | PASS |
| Investor Node runtime | PASS — 26.13.0 |
| Investor `npm test` | PASS — **72 passed, 0 failed** |
| Synthetic OpenAI end-to-end | PASS |

The synthetic E2E used generated synthetic-public fixtures and a loopback Qdrant target. It verified the app → Core → isolated Qdrant retrieval → explicit OpenAI generation path, including cross-corpus and invalid-metadata refusals, sourced responses for the two synthetic identities, logout/session revocation and synthetic source revocation. Both temporary synthetic collections were removed, and the existing `veridical_udv` production collection point count was unchanged. No private Cristian/FMT source data was used or sent to OpenAI. The sanitized local reports were written under `%LOCALAPPDATA%\VeridicalMind\independent-closeout\20261222-135634\`; the report files themselves remain local.

A separate earlier Avatar Guard preparation worktree reported 651 Core tests; the authoritative latest-main closeout in this run reported 638. These are different code revisions and are not conflicting counts. The LiveAvatar public Sandbox check performed earlier was a dry-run only, not a provider session.

### What this closes — and what remains

The independent **repository code, automated regression, CI/secret-scan and synthetic app/Core/Qdrant/OpenAI integration tranche is complete** for the current Core and Investor baseline.

This is not 100% project completion. Remaining work is:
- **Qdrant recovery/operations:** the historical 1 December isolated restore failed with WAL deserialization errors. Source/target versions, image digests, original snapshot artifacts and full logs are needed to diagnose it. Verify local backup encryption/ACL, daily schedule, 30-day retention, deletion/revocation replay and measured RPO/RTO. Do not restore private data without Cristian's written approval.
- **MeloTTS:** the offline harness is implemented and CI-tested, but the actual EN/ES model/BERT assets and human-reviewed asset/license record must be verified before execution. No real-asset latency, quality or human-listening result is evidenced.
- **Device/accessibility validation:** manual iPhone Safari and Android Chrome checks remain; automated tests do not substitute for physical-device review.
- **P0/FMT owner acceptance:** the exact 38-record register and mapping, owner-adjudicated 60-case catalogue/holdout, Cristian's 14 answer and 20 locator reviews, independent Q43/14 language reviews, and final written owner disposition remain outstanding.
- **Legal/hosting/release:** data-location and legal decisions, formal agreements and external-beta identity/operations gates remain open.

P0 remains **OPEN** and external beta remains **NO-GO**. Synthetic results and green CI do not substitute for owner/reviewer acceptance or private-source evidence.

The Cristian-specific avatar preparation PR #82 remains draft/unmerged and is deferred to the January work window beginning the week of 4 January 2027, as requested.

---

**Snapshot date:** 22 December 2026 (Asia/Kolkata).  
**Authority:** Cristian's latest explicit owner decisions supplied on 21 December; current default-branch code; dated GitHub Actions evidence.  
**Evidence qualification:** This is a reviewed repository/status snapshot, not a live deployment check. No Windows runtime, private environment secrets, local Qdrant data or participant-source files were accessed in this GitHub review.

## 22 December 2026 — real-time avatar authorization and January execution

Cristian has explicitly authorized a Cristian-specific real-time avatar workstream in parallel with P0. The dated owner message is recorded in `02_FOUNDER_COMMUNICATIONS/2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md`; the operative decision is in `08_DECISIONS/2026-12-22_REALTIME_AVATAR_AND_VOICE_WORKSTREAM.md`; the detailed work plan is `09_TRACKING/2026-12-22_JANUARY_P0_AND_AVATAR_EXECUTION_PLAN.md`.

- **Media authorization:** use only Cristian's own Spanish/English voice recordings and own video footage to create his voice clone/avatar. This narrowly supersedes the earlier synthetic-only media restriction for Cristian's own media and this internal avatar use. No other person's media.
- **Audience:** Cristian and his mother only. Mother is first avatar tester, not the independent P0 reviewer. Independent Q43 and language review remains separate. No external sharing or other users.
- **Agent/source scope:** exact 38 approved records (28 BIO, 10 testimonies) only, once IDs, immutable source versions, hashes, locators and Qdrant mappings are verified. 21 pending records remain pending; all other records remain excluded.
- **A/B/C:** Core remains the source and answerability authority. A is grounded; B is qualified; C is clean abstention. Category C must suppress generation and all downstream voice/avatar calls.
- **Providers and technical ownership:** Yashas owns agent, HeyGen, ElevenLabs, account/service setup, integration and testing. If Cristian's paid HeyGen workspace is used, use scoped team/API access only; never request or use a password. Provider feature entitlements and data terms still require verification.
- **Processing boundary:** 19 December local/synthetic-only LLM restriction remains binding for private-source content. The avatar authorization does not grant hosted LLM permission.
- **Budget:** previously allocated project funds are the initial planning envelope for one-person scope; remaining balance and itemized provider costs are not verified. No new paid plan, credits, upgrades or purchases without an itemized written estimate and Cristian's written approval. Additional transfer only if the approved scope exceeds available funds.
- **Schedule:** active implementation resumes week commencing 4 January 2027. First internal avatar demo target: 11–15 January (engineering target, not owner-confirmed commitment). P0 owner disposition remains 31 January 2027. 31 December beta remains withdrawn.
- **Implementation status:** authorization and plan are recorded, not implementation. No provider setup, purchase, live provider request, voice clone, personalized avatar, participant-media upload or live demo has occurred. P0 remains OPEN.

All 21 December P0 acceptance, source, reviewer, privacy, local-only and external-beta restrictions remain operative except where the 22 December authorization explicitly narrows the prior media restriction.


## 21 December 2026 — latest owner response and operative controls

Cristian's 21 December response supersedes earlier conflicting P0 scope and release/provider assumptions. The full supplied message and interpretation are recorded in 02_FOUNDER_COMMUNICATIONS/2026-12-21_CRISTIAN_OWNER_RESPONSE.md; the frozen acceptance contract is in 09_TRACKING/2026-12-21_P0_ACCEPTANCE_CONTRACT_OWNER_APPROVED.md.

- P0 source scope: 38 owner-approved first-person records (28 BIO, 10 testimonies); 21 pending further owner review; all remaining records excluded. The exact record register, IDs, versions, locators and point mapping are still pending. Do not infer or process sources from counts.
- P0 evaluation: 60 human-adjudicated cases (20 A / 20 B / 20 C), 30 EN / 30 ES, at least 20 EN-question / ES-source; at least 20% stratified holdout locked before calibration. Frozen gates: accuracy ≥85%; A recall ≥80%; B/C recall ≥90%; zero expected-C false-safe; zero overclaims; zero runner errors; 100% required source/locator traceability; human review and A/B/C demo.
- Reviews: Cristian owns 14 answer and 20 source/locator reviews. Independent bilingual reviewer owns Q43 and 14 language reviews after accepting written confidentiality terms. Reviewer identity, terms and restricted Drive access are pending. Review materials/traces/source inventory stay only in the restricted project Drive folder shared to named emails.
- Cristian is the final P0 acceptance authority. Independent report first; then his written email acceptance. P0 disposition target is 31 January 2027, not beta launch approval.
- FMT first slice: text-first, Cristian-only local/internal real-source journey. The separate Core/Investor owner-only authentication and scope-enforced route are implemented, but remain disabled until the exact register, source versions, locators, point mapping and local Qdrant scope are verified. All owner flags remain false/blank. Shared access code alone does not prove Cristian's identity. All other integration tests remain synthetic.
- Exact AI disclosure: "This is an AI representation of Cristian based on approved sources. It is not Cristian himself." Responsive web only; iPhone Safari and Android Chrome, portrait first. Spanish first, English second, Chilean Spanish target. No native app for the first slice.
- Karen, Demian and Marcela remain gated in Investor until FMT_FIRST_SLICE_ACCEPTED=true and their own individual verification/consent passes. No clinical claims until a clinical reviewer is named.
- Temporary session data ≤24 hours; aggregate audit records 12 months; deletion requests ≤7 days; backups 30 days; private-source restore requires Cristian's written approval, and revocations/deletions must be reapplied after restore. Local encrypted backups only, Cristian/Yashas access, internal RPO 24 hours / RTO 48 hours.
- Hosting region remains undecided pending legal data-location review. Future infrastructure/provider accounts under Veridical Mind SpA; Cristian holds credentials. No spend without a written per-item estimate and owner approval; monthly ceiling remains pending. External beta requires individual accounts, admin-controlled invites, admin MFA, roles, per-identity grants, expiry/revocation and admin audit; initial group about 10.

## Current owner direction — 19 December decisions retained where not superseded

Cristian's 19 December decisions remain operative where consistent with the 21 December response:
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
| Core | main / b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82 | PRs #77–#81 merged. PR #80 head CI passed 634 tests (run #298); PR #81 head CI passed 638 tests (run #302); Secret Scan passed on both. |
| Investor Demos | main / 247f65c2afb267fa75c51776ab8342acf39c9b79 | PR #23 and #24 merged. Separate local owner authentication and identity freeze are implemented but default-disabled. PR #24 head CI passed 71 tests and Secret Scan passed. |
| Knowledge Hub | master / current 21 Dec status snapshot | PRs #28–#30 merged; PR #31 refreshes the snapshot for latest Core/Investor changes. |

Core PR #78 (https://github.com/Somos-Felices/veridical-mind-core/pull/78) is merged to main at 0dd37be8fd23a92d34991957ccecd62d47a98c64. Its validated PR head 9492688a44f22d74665ab588e9c1f3381726a02d passed Core CI (623 tests) and Secret Scan. This validates repository code and synthetic fixtures only; it does not prove local Qdrant, private source validity, owner-only authentication, review completion or restore readiness. Post-merge CI on the squash commit was not separately confirmed in this snapshot.

## 21 December 2026 — additional merged FMT engineering

Core PR #79 bound the owner evaluation to exact source-line hash → source-version/document/point-source ID/locator mappings. The live Qdrant payload validator and local preflight now reject mismatched versions or unapproved locators.

Core PR #80 added the dedicated `/investor-demo/fmt-owner/query` route. It is loopback-only, bearer-protected, exact-scope-bound, validates the exact owner manifest and live private/pending Qdrant points, requires local Ollama, rejects hosted generation/external telemetry, returns a scope echo and never invokes media. Core PR #80's validated head passed 634 tests and Secret Scan.

Investor PR #24 added a distinct owner credential and short-lived owner session; a shared preview code alone no longer authorizes Cristian's queries or media paths. Investor validates Core's exact scope echo. K/D/M remain gated until the FMT first slice is accepted and individual grants are checked. PR #24's validated head passed 71 tests and Secret Scan.

Core PR #81 completed the P0 aggregate audit: explicit metric numerators/denominators, per-class precision/recall/F1, macro-F1, confusion matrix, EN/ES subgroup metrics, sanitized human-review counts, source/locator traceability and safety violations. It enforces local Ollama and the exact language-specific B section headings. Its validated head passed 638 tests and Secret Scan.

All new source/identity switches in environment examples remain disabled/blank. No real owner record has been loaded, authorized, queried or reviewed in these changes. These are code/test controls, not real-source acceptance or deployment evidence.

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

## Latest engineering snapshot — 19 December 2026, after Core PRs #49–#60 and Investor PRs #10–#16

Core main: 33565497a6ab6ea1e9b958fa1d236c08b8bc7c98. PRs #49–#60 are merged. New controls cover default-off Langfuse external telemetry requiring an explicit approval flag, non-placeholder written approval reference, explicit HTTPS host and credentials; MRM thread-safe retention/JSONL/AV enrichment; immutable session lifecycle API snapshots and atomic state-checked event acceptance; provider readiness requiring separate written approval references; actual configured identity-count reporting; first-Cristian-only readiness without demanding IDs for unconfigured participants; and rejection of placeholder/synthetic provider IDs. LiveAvatar LITE readiness is constrained to the official public Sandbox avatar ID and marks per-participant avatar IDs as unused in LITE mode. Core CI (511 tests) and Secret Scan both passed on this main SHA.

Investor Demos main: 4bec84873355759d244158f15996f94e6c064e3e. PRs #10–#16 are merged. Further work covers provider-input/stream/intermediate buffer zeroization; scheduled TTL expiry and session revocation; late provider outputs returned after timeout/cancellation; abort-raced async stream chunks and iterator-finalizer return buffers; transactional audio/video pair insertion with rollback/scrubbing; and terminal cancellation when the browser disconnects during media generation. Investor CI (52 tests) and Secret Scan both passed on this main SHA.

The Investor runtime remains single-process and in-memory. Session state, rate limits, media jobs and protected media are not yet durable across replicas. The production entrypoint still has no enabled media provider; the app remains an internal shared-code demo. No external provider, paid plan, participant media, production deploy, or external beta was exercised.

No change to formal P0/FMT acceptance: approved FMT source/version/locator evidence, the owner source register, the independent Q43 review materials, confidentiality/secure-transfer arrangements, human review and formal acceptance remain open. The Q36 source-owner disposition has been received. These code changes harden the software boundary but cannot manufacture source evidence or owner approval.

## Latest engineering snapshot — 20 December 2026, after Core PRs #61–#64 and Investor Demos PRs #17–#19

Core main: `0b6cb3b85cec683f5cf843f3d855206b3679a597`. PRs #61–#64 are merged:
- PR #61 validates finite positive session TTLs and integer session capacity.
- PR #62 parses and validates Langfuse HTTPS destinations before creating the client; the source and built observer copies remain synchronized.
- PR #63 rejects embedded placeholder/example/test/fake markers in server-side identity configuration while retaining valid synthetic/fixture identifiers for local demo mappings.
- PR #64 bounds ElevenLabs and LiveAvatar timeouts, retry counts, PCM chunk sizes, retry backoff and session-duration configuration before client creation.

Core CI passed with 572 tests and Secret Scan passed on this main SHA.

Investor Demos main: `c23b194e370f89a7a4368d934796230e608a1b48`. PRs #17–#19 are merged:
- PR #17 separates active from terminal job counts, exposes capacity/retention metrics, and expires terminal records on a bounded schedule.
- PR #18 caps default terminal-job retention at the configured media TTL.
- PR #19 stamps the fallback failed-job transition and verifies failed records expire after the terminal-retention interval.

Investor Application CI passed with 55 tests and Secret Scan passed on this main SHA.

No provider was activated, no paid provider call or subscription was made, no participant media was uploaded, no hosting was purchased, and no production deployment or external beta was performed. The Investor app remains an internal single-process/in-memory demo; passing synthetic CI is not evidence of real-corpus correctness or external-beta readiness.

## FMT source and review disposition — 20 December 2026

The Q36 source-owner disposition has been received. Q43 remains with the independent-review process pending Cristian's reviewer register, named reviewer, secure worksheet transfer and confidentiality instructions. Last recorded human-review counts remain 0/14 answer reviews, 0/20 locator reviews and 0/14 language reviews; the GitHub connection cannot verify the private worksheet or local evidence.

The exact approved Cristian/FMT first-person source package, version manifest, hashes, locator evidence and local Qdrant staging mapping remain outstanding. The historical frozen benchmark remains unchanged at 20 cases, 18/20 category matches, 0.9000 accuracy, 0.9028 macro-F1 and Category A recall 0.7143; it is not a passing acceptance result. Do not rerun or relabel it without approved evidence.

These changes improve code-level lifecycle/configuration correctness only. They do not change owner text, language, biographies, source content, benchmark labels, clinical scope, provider approvals or release authorization.

## Latest engineering snapshot — 20 December 2026, after Core PRs #65–#68 and Investor Demos PRs #20–#21

Core main at the PR #68 snapshot: `858288428a3e637f1f761c961dd0e68f68ca627d`. Core PR #65–#68 merged: public HeyGen Free-plan dry-run smoke harness; 500 ms PCM contract; offline synthetic MeloTTS harness; owner-controlled emergency shutdown. Core CI passed with 591 tests and Secret Scan passed on that snapshot. PR #69 subsequently merged; final Core main is `354123d768164d4ac04c2f555407de4b48314726` with 592 tests.

Investor Demos main: `cf5dba4da4766fe6f943d3b45b4395a1b1e98609`. PRs #20–#21 merged: one-hour default signed sessions with memory-only transcript clearing on logout/expiry; latched emergency shutdown aborting in-flight Core/media work, revoking sessions and deleting session-owned protected media. Post-merge Investor CI passed with 61 tests and Secret Scan passed.

The local TTS harness has not been run against local model assets; the HeyGen smoke has not been run against a live account. No external provider calls, model downloads, participant uploads, cloud account/resource creation, purchase or production deployment occurred. Hosting research is limited to the owner-nominated DigitalOcean BLR1 and AWS Lightsail Mumbai options; remain local.

Emergency shutdown: Core blocks non-probe routes when `CORE_EMERGENCY_SHUTDOWN=true`; Investor latches `INVESTOR_EMERGENCY_SHUTDOWN=true` until process restart, aborts active requests/jobs, revokes sessions and removes session-owned media. Cristian owns shutdown and written restart approval.

FMT source and human-review blockers remain unchanged: Q36 owner disposition received; Q43 independent review pending; approved source/version/locator mapping and local Qdrant validation outstanding; last review counts 0/14 answers, 0/20 locators, 0/14 language. Frozen benchmark unchanged (20 cases; 18/20; Category A recall 0.7143). External beta remains NOT READY.

## Current repository status — 20 December 2026

Core main: cff2eaf766fea20f32336cb07f14463096c6dd0e. Core PRs #70–#72 are merged:
- #70: immutable EN/ES MeloTTS asset revisions and pinned offline BERT tokenizer/config/vocabulary checks.
- #71: process peak RSS and per-language CUDA VRAM metrics; require actual BERT masked-LM weights or complete safe shard indexes, rejecting malformed/path-traversing indexes.
- #72: operator config checker defaults to LLM_PROVIDER=off, PCM documentation corrected to 24,000 bytes per 500 ms, exact synthetic HeyGen smoke payload assertion.
Core CI passed 601 tests and Secret Scan passed. No open Core PRs.

Investor Demos main: cf5dba4da4766fe6f943d3b45b4395a1b1e98609. PRs #20–#21 are merged; final Investor CI passed 61 tests and Secret Scan passed. Signed sessions are one-hour by default; browser transcript is memory-only and cleared on logout/expiry. Latched emergency shutdown cancels in-flight Core/media work, revokes in-memory sessions and removes session-owned protected media.

Knowledge Hub PR #23 is merged; current Knowledge Hub master includes the Core #70–#72 synchronization and Qdrant recovery blocker. The offline MeloTTS harness is CI-tested but not run with local model files. The HeyGen public Sandbox smoke remains unexecuted against a live account. No provider call, model download, participant upload, hosting purchase or production deployment occurred.

Governance blockers remain: exact approved Cristian/FMT source package/version manifest/hashes/locators, local Qdrant staging mapping validation, human review (last recorded 0/14 answers, 0/20 locators, 0/14 language), and independent Q43 reviewer/secure worksheet materials. Q36 source-owner disposition has been received. Frozen benchmark remains unchanged at 20 cases, 18/20 category matches, 0.9000 accuracy, 0.9028 macro-F1 and Category A recall 0.7143. External beta remains NOT READY. Hosting remains local; DigitalOcean BLR1 and AWS Lightsail Mumbai are research-only.

## Qdrant backup and recovery status — 20 December 2026

Core deployment documentation records a local infrastructure check dated 1 December 2026: snapshot byte counts and SHA-256 values were verified for both development collections, but the isolated restore attempt failed with Qdrant WAL deserialization errors. This means snapshot creation/integrity was observed, but restore/recovery is not verified. Do not claim a tested backup or disaster-recovery capability. The local logs/environment and exact Qdrant version are needed to diagnose the failure. Production ingestion remains blocked until encrypted off-host backup storage, access controls, retention policy and a successful isolated restore test are evidenced.

## Latest Core main — 20 December 2026

Core PR #73 merged at `75c866ef28971746f63f05ff5915c46413513ed9`. The local MeloTTS evaluation summary now records Python/platform and installed Torch, torchaudio, Transformers, NumPy and soundfile versions. PR-head Core CI passed 602 tests and Secret Scan passed; post-merge Core CI passed 602 tests and Secret Scan passed on final main.

Core main is `75c866ef28971746f63f05ff5915c46413513ed9`. PRs #70–#73 are merged; no open Core PRs. The local TTS harness remains unexecuted on actual model assets.

## Qdrant restore plan clarified — 20 December 2026

Official Qdrant snapshot rules have been checked. Collection snapshots are version-bound (same minor version, target patch equal/newer, or next minor); multi-node collections require a snapshot per shard-owning node; aliases are not part of collection snapshots; and the restore API can overwrite existing collection data. The prior matching byte-count/SHA-256 check does not establish successful restore. The WAL deserialization error remains undiagnosed.

Next attempt is blocked until local source/target image digests/versions, original snapshots and full restore/startup logs are available. The only acceptable test target is a fresh isolated Qdrant instance and a new collection name absent from that instance. No source collection, current snapshot, or live storage directory may be overwritten. Production ingestion remains blocked pending successful recovery and approved encrypted off-host backup/access/retention/RPO/RTO controls. Official source: https://qdrant.tech/documentation/operations/snapshots/


## Superseding release decision — 20 December 2026

External beta is NO-GO / NOT READY. Cristian withdrew the 31 December 2026 target as unrealistic on 19 December. First complete P0/FMT owner and human acceptance in January 2027; there is no owner-approved external-beta date. The proposed 30 June 2027 candidate is not a commitment. The current frozen 20-case evaluation is still NOT PASSED (18/20; Category A recall 0.7143), human review remains at 0/14 answers, 0/20 locators and 0/14 language items, and Q43/source approval/Qdrant restore/external identity/provider/operational gates remain open. See [Core's dated beta-readiness assessment](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/BETA_READINESS_ASSESSMENT_2026-12-20.md).

## Latest repository status — 20 December 2026

Core PR #74 merged at `47dd73fc80ba48b90ce68d1c7d318a4315f51626`. It binds Core MRM traces to the opaque signed Investor session ID; adds authenticated `POST /investor-demo/session/end`; deletes only that session's in-memory traces/query vectors/source references and session-owned media-job records; requires presentation telemetry to match session ownership; and uses bounded tombstones to prevent a late synchronous query from recreating data after logout. The cleanup route remains available during Core emergency shutdown. Core CI passed 611 tests and Secret Scan passed on final main.

Investor PR #22 merged at `eaeb1e040f75f304c042a176eae933b72bfeabd2`. The Investor server forwards the opaque session ID only server-to-server, aborts in-flight requests on logout/expiry/emergency shutdown, removes session media/jobs, and retries Core deletion when unavailable while retaining only opaque session IDs. The health response exposes only the pending cleanup count. Investor CI passed 65 tests and Secret Scan passed on final main.

Latest main: Core `47dd73fc80ba48b90ce68d1c7d318a4315f51626`; Investor `eaeb1e040f75f304c042a176eae933b72bfeabd2`. Both PRs merged; no related open PRs. Persistent MRM JSONL and optional Langfuse telemetry remain aggregate-only; no conversation transcript is stored. These session/job stores are in-process and single-instance; multi-replica deployment remains unsupported until shared state/ownership is designed and approved.

Qdrant backup/recovery is still not verified: snapshots had matching sizes/SHA-256, but the isolated restore attempt failed with WAL deserialization errors. Official snapshot version/overwrite constraints are now recorded in the incident runbook; local versions, digests, artifacts and logs are still required. Production ingestion remains blocked. The offline MeloTTS harness is not run with actual model assets; HeyGen live smoke and ElevenLabs remain gated. External beta remains NOT READY.

## Latest Core main and release decision — 20 December 2026

Core PR #76 merged at d333771ba2b79faadec6ff47313db6d46b61ef7e. It adds the dated external-beta NO-GO assessment and makes Cristian's 19 December direction explicit in the FMT acceptance schedule: the 31 December 2026 target was withdrawn, P0/FMT owner and human acceptance in January 2027 is first priority, and no external-beta date is owner-approved. The proposed 30 June 2027 candidate remains non-binding. Core PR CI passed and Secret Scan passed.

Latest Core main: d333771ba2b79faadec6ff47313db6d46b61ef7e. Core PRs #74–#76 and the Qdrant runbook PR #75 are merged; no open Core PRs. Latest Investor main remains eaeb1e040f75f304c042a176eae933b72bfeabd2. Latest Knowledge Hub master before this sync: 6b8bbb545f14f3859b98d1e6ae38f8b72bea8bb8. All three repositories had no open PRs at the last status check.

Core's dated beta-readiness report is [BETA_READINESS_ASSESSMENT_2026-12-20.md](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/BETA_READINESS_ASSESSMENT_2026-12-20.md). The decision is NO-GO for external beta. The frozen 18/20 FMT result, human-review gaps, Q43/source mapping, Qdrant recovery, external identity, provider and operating controls remain blockers.

## Owner update — 21 December 2026

Cristian's latest response supersedes earlier P0 scope, acceptance, privacy and sequence details.

- Approved first-person source scope by owner declaration: **38 records (28 BIO, 10 testimonies)**. 21 records remain pending Cristian's review; the rest are excluded. This replaces the former five-record scope. The exact register/source IDs have not yet been delivered; no item can be selected or processed from counts alone.
- Cristian will review 14 answer items and 20 source/locator items. An independent bilingual reviewer will conduct Q43 adjudication and 14 language reviews after accepting written confidentiality terms. Reviewer identity/contact, terms and restricted Drive access are still to be delivered.
- Review materials, raw traces and source inventory may only be placed in the restricted Google Drive folder under Cristian's project account, shared with named email addresses. No email attachments, GitHub, WhatsApp or AI tools.
- P0 acceptance contract is APPROVED and FROZEN: holdout accuracy ≥85%; A recall ≥80%; B and C recall ≥90%; zero expected-C false-safe; zero unsupported factual overclaims; zero runner errors; 100% source/locator traceability; full human review and A/B/C demonstration. The old 90% proposed floors are superseded. The frozen historical 20-case result is not rewritten.
- Cristian has final P0 acceptance authority. Independent reviewer report first, then his written approval by email. P0 disposition target: **31 January 2027**.
- First FMT slice: text-first, 10-point scope, expandable source references, explained C abstention, and B answers separating established from unestablished facts. Show exact disclosure at start and throughout: “This is an AI representation of Cristian based on approved sources. It is not Cristian himself.”
- A real-source Investor journey is approved only local/internal, Cristian-only, and only using the approved register until P0 acceptance. Keep disabled until the register, exact source manifest and owner-only access guard are implemented and tested. All other integration tests remain synthetic.
- Responsive web only; no native app. Support iPhone Safari and Android Chrome, portrait first; landscape/tablet nice-to-have. Accessibility: readable contrast, scalable text, labeled controls.
- Voice direction: Spanish first, English second; natural Chilean Spanish target. Long-term target is a real-time conversational avatar; first slice remains text-first.
- Karen, Demian and Marcela remain outside active implementation until Cristian/FMT is accepted.
- Privacy defaults: temporary session data ≤24h; aggregate audit records 12 months; deletion requests completed within 7 days; backups retained 30 days. Private-source restore needs Cristian's written approval; deletions/revocations must be reapplied after each restore.
- Backups stay local and encrypted, accessible only to Cristian and Yashas. Internal RPO 24h, RTO 48h. Complete an isolated restore rehearsal; it is not yet evidenced.
- Hosting region waits for legal data-location review. Future infrastructure/provider accounts belong to Veridical Mind SpA and credentials are held by Cristian. No spending without a written estimate and per-item approval; monthly ceiling is pending.
- External-beta requirements: individual accounts, admin-controlled invitations, administrator MFA, roles, per-identity access grants, expiry/revocation, admin audit log; initial cohort about 10. No identity provider or plan is selected.
- Legal agreement milestone definitions must match the P0 contract and include IP assignment. No executed agreement is evidenced.
- No FMT clinical reviewer has been named; no-clinical-claims restriction remains binding.

See the new response record and approved contract in 02_FOUNDER_COMMUNICATIONS/2026-12-21_CRISTIAN_OWNER_RESPONSE.md and 09_TRACKING/2026-12-21_P0_ACCEPTANCE_CONTRACT_OWNER_APPROVED.md.

## Engineering implementation update — 21 December 2026

Following Cristian's owner response, implementation changes have been prepared on review branches. They are not treated as merged into the default branches until their PRs pass the repository checks.

| Repository | PR | Work | Validation snapshot |
|---|---|---|---|
| Core | [#77](https://github.com/Somos-Felices/veridical-mind-core/pull/77) | Owner-approved P0 contract copy, Category B established/unestablished prompt structure, English/Spanish response-language routing, Spanish deterministic abstention, configurable 365-day UTC aggregate audit archive, retention/backup documentation and Chilean-Spanish synthetic prompt set. | Secret Scan passed on current head. Core CI is being rerun on the corrected head after one new test fixture was fixed; do not call this PR green until current-head CI succeeds. |
| Investor Demos | [#23](https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/23) | Exact AI disclosure at entry and throughout, A/B/C presentation, expandable source/version/language/locator references, Spanish-localized B/C/source UI, responsive/mobile keyboard-focus improvements and regression coverage. | Investor Application CI and Secret Scan passed on the PR head. No manual iPhone/Android browser session is claimed. |
| Knowledge Hub | [#28](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/pull/28) | Records Christian's 21 December decisions and frozen P0 acceptance contract; updates founder registers, roadmap, current status and blocker register. | Documentation-only PR; no runtime validation applies. |

### Technical boundaries retained

- No participant source data, register, raw answer/trace, source inventory or review worksheet was added to GitHub. The Knowledge Hub stores only the owner decision record and acceptance contract text.
- The owner-only real-source Investor path is **not implemented**. The generic Core/Investor integration remains synthetic-only until the restricted approval register is received and reconciled and a verified Cristian-only authentication boundary is built.
- The 38-record scope is approved by count only; no source IDs have been guessed or used.
- The 365-day audit archive is code/configuration support, not proof of host encryption or ACL. It must be activated only on a locally encrypted volume with access restricted to Cristian and Yashas.
- Qdrant restore rehearsal, backup encryption/ACL verification, daily backup scheduling and measured RPO/RTO remain unverified. No local Qdrant data or snapshot was touched.
- The supplementary Chilean-Spanish prompt set is synthetic and supplemental; no MeloTTS model execution or human listening score is claimed.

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

Core PR #86 is merged at `2c5db2b4d174d558911c7abddaac576e7fa21e1e` (PR-head Core CI #329 and Secret Scan #357 passed); it records a specific Spanish BETO commercial-use license caveat. Public source research distinguishes the MIT license of the upstream MeloTTS library code from the separate licenses/terms applicable to the model checkpoints and BERT assets. The English BERT model card identifies Apache-2.0. The Spanish BETO model card states that its authors are unsure whether all training datasets have licenses compatible with CC BY 4.0, especially for commercial use. That is an unresolved commercial-use risk, not an automatically cleared asset.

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


## 23 December 2026 — latest owner message, public plan verification and issue audit

Cristian's later 23 December clarification is captured in `02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_LATEST_FOLLOWUP.md`. The operative checklist is `09_TRACKING/2026-12-23_CRISTIAN_FOLLOWUP_EXECUTION.md`.

- **LiveAvatar:** official public documentation confirms a Free tier (10 credits/month, full API access, preset avatars, watermark, one concurrent session, two-minute maximum session). LITE uses one credit/minute, so this is roughly 10 streaming minutes/month. It is suitable for a constrained integration test using a preset avatar, not for Cristian's custom likeness. Essential is US$99/month and includes one 720p custom avatar and 1,100 credits. No purchase; first inspect the owner's account, then send an exact cost for written approval. If approved, maximum one month and auto-renew off. The owner's estimated US$50–80 does not cover Essential.
- **ElevenLabs:** Cristian will create and verify his own Professional Voice Clone and share it. Current public pricing lists PVC at Creator and higher; actual subscription, API/voice sharing and ZRM entitlements must still be checked in the invited workspace. ZRM is select-Enterprise access; PVC creation/training is explicitly not ZRM-eligible. Private source-derived text remains blocked from unapproved provider traffic.
- **P0 source register:** Cristian will upload the exact 38-record register to restricted VM P0 Review before 4 January. The allocation is ready, but source-specific questions and expected A/B/C labels remain pending the approved record content.
- **Render:** Cristian will check workspace ownership and invite Yashas read-only if under his account; if Yashas created it, inspect directly. Do not stop/suspend/delete or remove data until contents, dependents, consumers and payer are verified and Cristian confirms the action.
- **Budget:** approximately US$50–80 remains per Cristian, not an exact audited balance. New Hub issue [#46](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/issues/46) tracks the exact 4 January balance, expense breakdown and restricted-Drive receipts/screenshots. No financial evidence should be committed to Git.
- **Mock pipeline audit:** current Core main already has deterministic orchestrator/media lifecycle tests (A/B, C suppression, invalid identity, provider/media failures, interruption, timeout, network recovery and cancellation) plus provider-adapter gates and endpoint tests. Investor main already has dependency-injected media-provider test coverage, protected media lifecycle, cancellation, expiry, zeroization and browser playback tests. These are mock/test foundations, not live provider wiring. Core still lacks the owner-scoped real-time audiovisual route; Investor production `createServer()` has no provider adapter and the browser mic/ASR plus real-time transport path remains incomplete.
- **Repository audit:** 0 open PRs across all four repositories. Active GitHub issues now total 10: Core #95–#99; Investor #26–#27; Site #2; Hub #42 and #46. Every current active workstream is tracked; no duplicate issues were opened for mock tests already present.

Public research note: `09_TRACKING/2026-12-23_LIVEAVATAR_AND_ELEVENLABS_PUBLIC_PLAN_RESEARCH.md`. Provider facts are public documentation only; exact account entitlements are unverified until invitations arrive.

Calendar is unchanged: resume week commencing 4 January 2027; internal avatar demo target 11–15 January; P0 owner-disposition target 31 January. External beta remains unauthorized / NO-GO.
