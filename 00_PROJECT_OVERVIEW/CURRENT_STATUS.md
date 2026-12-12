# Current Project Status — Evidence Snapshot

**Snapshot date:** 12 December 2026 (Asia/Kolkata). Historical entries below retain their original dates.  
**Latest relevant communication:** Cristian's WhatsApp approval at 09:08 on 9 Dec, supplied as screenshot excerpts and user transcription; record `COMMS-2026-12-09-01`.  
**Evidence type:** mixture of source-documented engineering code, dated test reports and engineering-reported local staging. This is not a live deployment check.

 
## Latest P0 engineering snapshot — 12 December 2026

**Disposition: Core engineering implementation integrated; P0 formal acceptance remains OPEN.** This note supersedes the older engineering-state summaries below where they conflict with later repository evidence; it does not supersede source-owner or audience permissions.

- Core main: `e6d1955c1628e3d42d42b8637e3f9a0a4b718929` (latest runtime/provider-policy code: `96bc35a702f85b9b4eeefc2154f017a0a93c655e`; later commits are docs-only).
- PR #35: OpenAI API default generation provider; Ollama explicit local opt-in; per-source external-provider guard; `460 passed` on PR CI and Secret Scan passed.
- PR #36: request-local external-processing capability for the exact owner-evaluation scope only; `461 passed` on PR and merge-commit CI; Secret Scan passed.
- Investor routes enforce synthetic-only evidence and negative tests exclude records missing either synthetic marker.
- Embeddings and optional multilingual NLI remain local. OpenAI API is used for model generation; this does not mean every source may be sent externally.
- Prior synthetic E2E passed on Core SHA `5372546f627d7b6440a57741c99952a2ce5c4380`, using only synthetic fixture content and OpenAI. A fresh synthetic E2E on the current main (including PR #35/#36) is still required from the local Windows/Qdrant runtime; this Hub has not run that local command.
- Real-corpus owner evaluation can use OpenAI only if its exact local scope manifest already authorizes it with `allow_external_provider=true`, a non-empty separate provider approval reference and matching point-level markers. The code does not change or infer these permissions. Do not widen the five-source scope.
- Real-corpus Investor mode remains disabled/synthetic-only and is not part of this E2E.
- The 18/20 owner-evaluation result remains a development result, not an independent holdout. No retuning/relabeling of the frozen 20-case benchmark.

**Still open:** current-main local synthetic OpenAI E2E; owner-evaluation report integrity and human answer/source/locator review; Q36 source-owner adjudication; independently designated reviewer and confidentiality/secure-channel/cost approval for any new development set; independent acceptance holdout; written milestone definitions and Cristian's formal P0 disposition. No full P0 acceptance or production readiness is claimed.

The copy/paste local execution instructions are in the Core repository at `docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md` and are indexed in `09_TRACKING/2026-12-12_P0_AGENT_CLOSEOUT_HANDOFF.md`.

## Historical P0 snapshot — 9 December 2026, 12:20 IST

**Current verdict: ENGINEERING HANDOFF READY FOR FOUNDER REVIEW; P0 ACCEPTANCE NOT COMPLETE.** This current snapshot supersedes older statements below that the local five-point evaluation had not yet run.

- Canonical archive and five selected source-line hashes validated.
- Exact five-point Qdrant preflight passed locally; pre-write backup created; purpose-bound evaluation marker applied without changing approval, rights, verification, lifecycle, permission or general external-processing fields.
- First live provider-backed 20-case run: 20 executions, zero runner errors, **9/20 expected category matches**. This is a failed category acceptance result, not a pass.
- Core PRs #10–#13 are merged; latest merge Core CI 332 passed; Secret Scan passed.
- Offline embedding comparison: baseline 11/20 and multilingual 11/20; zero Qdrant writes/provider calls. No model switch made.
- The later payment/role/partial-evidence corrections are merged, but a fresh live Gateway benchmark after those fixes has not run.
- Positive Investor browser journey, full real-source acceptance battery, human answer/locator review and written owner acceptance remain open.

**Founder handoff:** `09_TRACKING/CRISTIAN_P0_FOUNDER_HANDOFF_2026-12-09.md`.

The raw private answers/traces remain in the local git-ignored evaluation folder; they are not in the Hub or founder handoff attachment.


| Workstream | Documented state | Evidence qualification |
|---|---|---|
| Core | PRs #10–#13 merged; latest merge Core CI 332 passed and Secret Scan passed | Code CI verified; first private real-corpus run completed but A/B/C category acceptance failed 9/20. |
| Investor application | Implemented/tested; 33 tests reported in baseline | Not rerun; production entry point does not register a media adapter. |
| Evidence/MCG | Live 20-case provider run executed (9/20); payment/role/partial-evidence fixes merged; offline embedding comparison completed (11/20 for each model) | No post-fix live rerun; no general facet-aware bilingual decision component; human answer/locator review open. |
| Canonical staging | 104 BIO + 46 testimony input package validated; five selected testimony points passed local Qdrant preflight and evaluation marker application | Five-point local state directly evidenced by Windows output; full 150-point acceptance battery is not closed. |
| Owner evaluation approval | Narrow five-record first-person slice evaluated under purpose-bound private scope | Five points remain ADMIN_PRIVADO and pending/unverified; first live run completed 20/20 executions with 9/20 category matches; post-fix live rerun and formal acceptance open. |
| R1 audit copy | R1 ZIP listed under 06_ARCHIVOS_ORIGINALES_NO_INGESTAR | Audit copy only; do not ingest as a fresh source set. |
| Four identities | Four server-side logical identity keys exist | Investor README reports Cristian development target, Karen onboarding pending, Demian and Marcela not onboarded. |
| Voice/avatar | Provider-neutral contracts, jobs and synthetic tests exist | Live provider-backed synchronized browser playback not accepted; app registers no production adapter. |
| Carey opportunity | Public-source, one-practice-area legal pilot discussed | Discovery proposal only; no signed partnership or approved data access evidenced. |
| Legal/IP | Active verification required | Patent/assignment/corporate/PCT issues need counsel and official records. |
| Production privacy | Open | Hosting, processors, retention/deletion, backup/restore and incident controls need evidence. |

## 8 December canonical staging update

At 18:09 on 8 Dec, Yashas reported that the 6 Dec package's 104 BIO and 46 testimony records (150 total) had been reconciled, preserved and made locally retrievable in isolated staging, with security/regression checks reportedly passing. The remaining dependency was Cristian's review/approval of a defined subset for private local answer evaluation. The same message says the records remain ADMIN_PRIVADO and the work does not authorise external API processing or third-party transfer.

This is an engineering-reported update from the communication export, not an independently executed runtime check by this Knowledge Hub review.

## Immediate release gates

1. Apply the 9 Dec owner approval by producing the exact local manifest of Cristian's direct first-person testimony records and confirming the 11 inherited unvalidated records, sensitive child/family/third-party material, unresolved corrections and Miami variants are excluded.
2. Capture reproducible staging evidence (package digest, Core commit, runtime, run ID, collection/point counts) without disclosing private content.
3. Run real-evidence supported/qualified/abstain tests locally, with no external API.
4. Complete participant-specific onboarding and negative identity-isolation tests.
5. Resolve participant media consent/provider terms and live browser E2E.
6. Close production hosting, processor, retention/deletion, backup/restore and incident-response gates.
7. Confirm patent/PCT/assignment/corporate matters with counsel.
8. Resolve the conflicting beta-ready and February POC schedule language with an explicit owner decision.


## 9 December owner approval update

Cristian's 9 Dec WhatsApp message authorises a first batch of **his direct first-person testimony records** for private local evaluation only. It excludes the 11 inherited unvalidated records, sensitive material concerning children/family/other people, unresolved corrections and Miami variants. All material stays `ADMIN_PRIVADO`; no external APIs or third-party transfer are authorised.

This supersedes the 8 Dec statement that all evaluation approval was pending, but only for the narrow category and purpose above. The authorisation is not for all 150 records and does not reclassify any data. Before execution, Yashas must identify the exact eligible source IDs locally, produce an exclusion manifest, fail closed on ambiguity and confirm no external calls. The evaluation has not yet been reported as run.

## 9 December payment and company-formalisation update

Cristian said he would send $150 for the current month; receipt is unverified and the payment category/continuing terms are unspecified. He also said he is arranging lawyer funding for both companies, shareholder structure and Yashas's formal inclusion. This is intent/planning only; no incorporation, appointment, equity, employment or executed agreement is evidenced.

## 9 December 2026 — post-merge integration and provider update

### Verified repository integration
- Core PR #7, `Add loopback-only local Ollama generation path`, is squash-merged to `main` as `fa05fb82c046d8f6f63020c5270f361008d8ee24`. The final PR-head workflows and the merge-commit workflows both report Core CI and Secret Scan as completed successfully. The PR-head security fix explicitly bypasses environment proxies for loopback Ollama traffic and rejects redirects.
- Investor PR #4, configurable upstream Core timeout, is merged as `9c7aa5e334351d778e103a272d7257e8d96e1fae`. PR #5 was a duplicate and is closed.
- Investor's latest local test report is 34/34 passing. Treat this as a local execution report, not a fresh run performed by this Hub update.

### Synthetic end-to-end result
- The isolated synthetic Investor/Core E2E was subsequently completed with explicit OpenAI selection (`gpt-4.1-mini`): both synthetic identities received generated responses; identity/corpus separation, invalid metadata refusal, session revocation, source revocation and temporary-collection cleanup passed; the production `veridical_udv` collection count was unchanged.
- This was a synthetic-data integration test. It does not establish factual correctness against Cristian's private corpus, nor replace the 20-case real-evidence benchmark or a live positive browser demonstration.

### Latest provider direction (relayed by Yashas)
- Yashas reports that Cristian has since confirmed that the team may use any suitable LLM/provider and proceed with the planned P0 evaluation without a model-provider restriction. This later direction supersedes the earlier no-external-API restriction for the evaluation work covered by that approval.
- Keep source data classified `ADMIN_PRIVADO`. This provider decision does not itself change classifications, ownership, attribution, third-party rights, or the previously stated exclusions for ambiguous/inherited or sensitive third-party material.

### Current P0 position
- The 104 BIO + 46 testimony (150-point) isolated staging state remains an engineering-reported local result from 8 Dec; this Hub has not connected to the local Windows Docker/Qdrant runtime.
- P0 engineering integration is substantially complete and the provider-selection blocker is removed. Formal P0 acceptance still requires the real-evidence evaluation run and its redacted traces/benchmark, the positive Investor/Core browser journey evidence, and Cristian's milestone acceptance.
- Proposed founder walkthrough date: Friday, 11 December 2026, subject to the local real-evidence run and owner scheduling. This is a proposal, not a confirmed booking.

## 9 December correction — historical real-staging A/B/C traces

A further review of the 7 December local engineering session found a prior in-process Core run against the then-existing 150-point canonical staging collection. It reported Category A, B and C trace IDs:
- A: `81b294f8-0eab-473f-bb62-6845cc96ac06`
- B: `90524428-58a0-4c38-916d-14f3b8870738`
- C: `165fb519-afa6-4a43-b993-44dc5a828586`

The run used the local deterministic extractive adapter; no external provider was called. The session log says an initial A attempt was conservatively classified B, then the A probe was narrowed; it also records a later transient Qdrant timeout after A/B results were captured. The underlying raw trace payloads, questions, full answer text and per-claim locators are not present in the accessible handover record. Treat the three IDs as **historical local execution evidence (agent-reported)**, not independently re-played evidence.

A later 7 December metadata-only reconciliation changed all 150 staging points from an erroneous legacy approved state to pending/unverified, rights pending, lifecycle pending, `ADMIN_PRIVADO`, with external processing denied. The ordinary approved-only retriever then returned zero answer-eligible results; a separate diagnostic retriever returned pending-labelled candidates without invoking the Gateway. Thus the earlier A/B/C traces prove that the decision/generation plumbing was exercised before the governance correction, but they do not prove accepted A/B answers on the current post-reconciliation corpus state.

For current evaluation, use Cristian's 9 December approved narrow first-person testimony scope only, with record-level exclusions and a new redacted trace package. Keep all sources `ADMIN_PRIVADO`.

## 9 December — exact first-person evaluation allowlist and Core PR

- The first private evaluation batch is restricted to five direct first-person testimony records, all from source SRC-013: Q36, Q37, Q40, Q43 and Q44. Their linked canonical BIO IDs are BIO-000038, BIO-000039, BIO-000042, BIO-000045 and BIO-000046.
- The five original R1 source-line SHA-256 values were independently recomputed from the embedded audit ZIP and match the canonical package declarations. The five BIO-to-source trace rows match their declared Q locators. Each selected BIO has the direct-testimony classification, no provisional privacy restriction flag, no related-person list, ADMIN_PRIVADO, and public authorisation false.
- None of the five selected Q records appears in the 15 correction records or the six Miami variants. The other 41 testimony extracts are outside this first batch; this is not a finding that they are permanently ineligible.
- A private local preparation kit contains the scope manifest, 20-case Spanish/English A/B/C benchmark and a standard-library package verifier. It contains no raw testimony text and is not committed to Git.
- Core PR #8 (feat/p0-owner-authorized-evaluation-scope) adds a separate purpose-bound retriever, guarded read-only preflight/apply script, evaluation runner, unit tests and operator documentation. The normal approved-only retriever remains unchanged.
- PR #8 is open and CI is in progress. The Windows loopback Qdrant preflight, metadata-marker application and live provider evaluation have not yet been run from the current hosted environment. Do not mark the five-source evaluation complete until its local report and trace IDs are attached.

## 9 December — owner-evaluation code merged

Core PR #8, Add purpose-bound owner-authorized private testimony evaluation, was squash-merged into Core main as commit 38bfee3871b86a6966cb8d657d67176133a3d404.

Remote verification:
- Core CI: 318 passed; Python compilation, dependency consistency and patch-whitespace checks passed.
- Secret Scan: success.
- The normal approved-only QdrantRetriever was not changed.
- New path: OwnerEvaluationRetriever restricts every query to exact source-line hashes, one-to-one private pending testimonial points, the specific scope ID and approval reference, ADMIN_PRIVADO, current pending source/rights/lifecycle states, no claim-bearing chunks and no source-lifecycle tombstones.
- The authorisation script is read-only by default. Apply mode backs up only the five selected point payloads/vectors before adding purpose-specific metadata fields. It does not change approval, rights, verification, lifecycle, access or the general external-processing flag.
- The evaluation runner uses Core QueryService and GenerationGateway with the existing MCG config, captures per-case A/B/C and source/locator trace data, and saves private answers only under git-ignored local data/intake/cristian/private_eval_runs.

The five-record scope and 20-case benchmark were verified against the uploaded canonical archive and embedded original R1 ZIP: 5/5 original source-line hashes, 5/5 BIO/source trace mappings, 5/5 privacy checks, zero correction/Miami overlap. The private evaluation preparation ZIP contains no raw source text.

**Not yet run:** the apply step and the 20-case generation run against the existing Windows loopback Qdrant staging collection. Remote CI does not substitute for that local runtime execution. P0 remains in progress until the local run report and manual source/answer/locator review are complete.

## 9 December — per-case source isolation merged and local runner prepared

Core PR #9, `Isolate each owner-evaluation case to its approved source line`, was squash-merged to Core main as `19200405c52a6f7bba85cc67a595b245d7cfcbf9`.

Merge-commit validation:
- Core CI: **320 passed**; compile, dependency and whitespace checks passed.
- Secret Scan: success.
- The runner constructs a separate retrieval scope for each benchmark case, so each question can retrieve only its own allowed source-line hash.
- The exact staging collection is now pinned in the owner-evaluation scope; the authorizer and runner refuse any other collection.
- Claim-bearing chunks are refused during the read-only preflight before any metadata write.

A private local Windows installer kit is prepared as `VERIDICAL_MIND_OWNER_EVALUATION_PREP_2026-12-09.zip`. It contains the five-hash scope manifest, 20-case benchmark, source package verifier, checksum list and PowerShell installer. It contains no raw testimony content or credentials. Its verifier was run against the uploaded canonical package and embedded original R1 archive: 5/5 source-line hashes, 5/5 BIO/source trace mappings, 5/5 privacy checks and zero correction/Miami overlap.

The installer creates a separate detached Core worktree at fetched origin/main, leaves the existing dirty main worktree untouched, copies the existing local configuration without printing secrets, runs tests and archive verification, then runs the five-point read-only Qdrant preflight. It applies the purpose-bound marker and runs the 20-case OpenAI benchmark only if exactly five eligible private pending testimony points are found.

**Still not run from this hosted environment:** the user's Windows loopback Qdrant preflight, five-point metadata marker application, and real-model 20-case evaluation. The installer is prepared for that local runtime. P0 remains in progress until the local report, category outcomes, answers, source/locator traces and manual review are complete.

## 9 December — final hardening PR merged

Core PR #9 was squash-merged as `19200405c52a6f7bba85cc67a595b245d7cfcbf9`. The merge-commit CI is green: **320 passed**, compilation/dependency/whitespace checks passed, and Secret Scan succeeded.

PR #9 ensures a benchmark question can retrieve only the exact source-line hash assigned to that case, pins the collection name in the scope manifest and both scripts, and refuses claim-bearing chunks before the metadata marker is applied.

The private five-record evaluation kit now includes an installer script that creates a separate detached worktree from `origin/main`, leaves the existing dirty Core worktree untouched, reuses its current Python environment and local config, verifies the source archive, checks exactly five points in loopback Qdrant, backs up/applies the separate evaluation marker, and runs the 20-case OpenAI benchmark. The kit contains no testimony text or credentials.

The hosted environment cannot execute the user's Windows loopback Qdrant. Therefore the five-point preflight, apply, 20-case run, and manual review remain not run here. P0 is still IN PROGRESS / NOT FORMALLY ACCEPTED until the generated private local report is reviewed.

## 9 December — Windows installer path-discovery fix

The first Windows installer attempt stopped before any repository or Qdrant operation. PowerShell unwrapped the single result from the candidate-path pipeline into a scalar string; indexing `$candidates[0]` therefore returned the first character `C`, which Resolve-Path could not resolve.

A corrected local kit was rebuilt with explicit `List[string]` candidate handling. It is `VERIDICAL_MIND_OWNER_EVALUATION_PREP_2026-12-09_FIXED.zip` (SHA-256 `013b1c27bfddb1827afe0d512f1892d9b9c75cd7cca2d07f8b4cb32b77350192`). ZIP CRC passed. Canonical package verifier passed: five original R1 line hashes, five BIO/source mappings, privacy checks, zero correction/Miami overlap and 20 benchmark records.

User must extract the FIXED ZIP into a new temporary directory; do not reuse the previous extracted installer. The original attempt failed before git fetch/worktree creation, before environment copying, before Qdrant access and before any LLM call. No source or staging state was changed by the failed attempt.

## 9 December — owner-evaluation source identity correction

The first Windows execution of the owner-evaluation installer fetched Core main, created its isolated worktree, passed the focused tests (26/26) and verified the canonical archive package. Its read-only Qdrant preflight stopped on `source_id_mismatch`; no evaluation marker was applied and no provider was called.

A subsequent read-only diagnostic identified the reason for Q37: the canonical archive record maps testimony Q37 to originating source `SRC-013`, while the staging point uses `document_id=Q37` and point-level `source_id=TEST:Q37`. These are distinct identity layers. The source archive confirms Q37's `fuente_original=SRC-013` and the exact R1 line hash. The code had incorrectly compared the archive-level source ID directly to the point-level ID.

Core PR #10, **Bind owner evaluation to canonical testimony point identities**, was squash-merged as `1d676c99402d4e01f70adf9b25cc058769cac5ff`. It adds an explicit per-hash identity map and validates the exact testimony document ID plus staging point ID in both preflight and retrieval. The ordinary approved-only retriever is unchanged; no source metadata or approval/privacy state is rewritten. Merge-commit Core CI: 321 passed in 6.54s; compile, dependency and whitespace checks passed. Merge-commit Secret Scan: success.

A corrected private kit was rebuilt as `VERIDICAL_MIND_OWNER_EVALUATION_PREP_2026-12-09_IDENTITY_FIX.zip` (SHA-256 `5dd30b31eac53d8073de1457e264097221792728da95c38a3a23dc4913f2b0c8`). Its package verifier again reports 5/5 original R1 line hashes, 5/5 BIO/source trace mappings, 5/5 privacy checks, zero correction/Miami overlap and 20 benchmark cases. ZIP CRC and internal SHA256SUMS checks pass. The manifest explicitly binds each hash to its testimony document ID and staging point ID.

The updated installer uses a fresh detached worktree `veridical-mind-core-owner-eval-identity`; it does not overwrite or remove the earlier `veridical-mind-core-owner-eval` worktree and does not modify the user's existing dirty Core checkout.

**Still outstanding:** execute the identity-fix kit against the Windows loopback Qdrant. Its five-point read-only preflight must match all exact source hashes, document IDs and point IDs before any evaluation marker is applied. The metadata apply, 20-case LLM run, positive browser journey and manual answer/source/locator review are not yet evidenced. P0 remains open and is not formally accepted.

## 9 December — first owner-authorised 20-case evaluation executed

The corrected Windows identity-fix kit successfully:
- fetched Core main at `1d676c99402d4e01f70adf9b25cc058769cac5ff`;
- created a separate detached worktree and passed its focused tests (27/27);
- re-verified the canonical package, 5/5 original R1 testimony hashes, 5/5 BIO/source trace mappings, 5/5 privacy checks, zero correction/Miami overlap and all 20 benchmark cases;
- passed read-only Qdrant preflight for exactly five private pending points;
- created a pre-write backup (SHA-256 `8f046eafa988582ce9935e9b1d07c7e2638c819929e1260cf7c03457aab76b5a`);
- applied only the purpose-bound evaluation marker to five points. Source approval, rights, verification, lifecycle, permission and general external-processing fields were reported unchanged.

The 20-case provider-backed run completed with 20 successful cases and zero runner errors, but **category acceptance failed at 9/20 (45%)**. Observed categories: B=10, C=10, A=0. Mismatch pattern from the redacted local console summary:
- all five Spanish expected-A cases were observed B;
- one Spanish expected-B case (Q36) was observed C;
- four other Spanish expected-B cases were observed B;
- four Spanish expected-C cases were observed C, but Q40 expected-C was observed B and invoked generation;
- all five English cross-language probes were observed C (one expected-C case correctly abstained; four expected-A/B cases did not retrieve/qualify).

For all observed Category C cases, the console summary reports `generation_adapter_invoked=false`; observed A/B outcomes invoked the generation adapter. The private report remains local at `data/intake/cristian/private_eval_runs/cristian-first-person-2026-12-09-20261209T060935Z.json`; it contains private question/answer/trace data and was not committed or uploaded.

### Technical diagnosis — next work

Core's current default query embedding is `sentence-transformers/all-MiniLM-L6-v2`, which FastEmbed labels English-only. This is a likely explanation for the English-to-Spanish failures and may contribute to the Spanish similarity scores. FastEmbed supports `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (384 dimensions) as a multilingual alternative. The selected five points currently carry vectors from their ingestion model; changing the query model alone would create an invalid mixed vector space. Therefore, any multilingual experiment must re-embed a copy of only the five approved records into a separate, dedicated private evaluation collection, leaving the canonical staging collection and its vectors untouched.

The runner enables the current `assess_answerability` gate, but that function is a lexical token-overlap heuristic, not semantic entailment. The observed Q40 salary case (expected C, observed B, generation invoked) is a false-positive signal requiring inspection of the exact local evidence text and answerability decision. The Q36 English/Spanish negative cases show false-negative risk. Do not lower `theta_A`/`theta_B`, change the patent-aligned IR formula, relabel benchmark expectations, or enable an experimental NLI critic without separate evaluation and owner approval.

**Current P0 status: NOT ACCEPTED.** The current run is successful execution evidence, not successful A/B/C acceptance. Required next steps: capture redacted per-case IR/threshold and answerability diagnostics; confirm the exact point embedding model and configured MCG thresholds from local metadata/config; design a separate five-point multilingual-vector experiment; strengthen answerability intent/slot checks with regression tests; rerun only after those diagnostics and code tests pass. Keep all five points `ADMIN_PRIVADO`. The original canonical collection and original five vectors must remain unchanged.

## 9 December — answerability false-positive guard and per-case diagnostics merged

Core PR #11, `Guard exact payment answerability and expose MCG evaluation diagnostics`, was squash-merged as `701e979572e08c0dca0817834b7a83f1ba2692d2`.

The change:
- requires an explicit payment statement plus an amount marker for exact salary/payment questions, preventing a place name or street number from being treated as pay evidence;
- returns the answerability decision (sufficiency, matched terms, query terms and coverage) on the gateway response;
- records per-case `IR_max`, `IR_avg`, `ICR`, answerability diagnostics, active MCG thresholds/Top-K and embedding model in the private local evaluation report;
- leaves MCG thresholds, IR formula, normal embedding default and generation-before-classification policy unchanged.

PR-head CI: 326 passed in 6.15s; PR-head full Git-history Secret Scan passed. Merge-commit CI: **326 passed in 6.48s**; merge-commit full Git-history Secret Scan passed.

This correction is regression-tested with Spanish and English payment questions against workplace-only evidence. It is a targeted false-positive guard, not a claim that the entire 20-case benchmark now passes. The English cross-language retrieval limitation remains open; the current `all-MiniLM-L6-v2` embedding is English-oriented, and any multilingual experiment must re-embed a copy of only the five permitted points in a separate collection so the original staging vectors remain unchanged.

**Next local step:** update the existing detached evaluation worktree to Core main `701e979` and rerun the 20-case script only (do not rerun the installer, reapply metadata markers or recreate the source collection). The new private report will include the missing IR and answerability diagnostics. The earlier 9/20 result remains the only completed local benchmark result until a fresh run is recorded. P0 is still NOT ACCEPTED.

## 9 December — answerability anchor / partial-support correction merged

Core PR #12, `Tighten answerability anchors and preserve partial evidence`, was squash-merged as `1f53d69bdc3b1606127f4ec99ca3c6442c1a8fcc`.

Observed defects addressed:
- Q36 partial Spanish prompt had relevant task evidence but fell just below the previous 0.5 lexical overlap cutoff (0.4286); default relevance cutoff reduced to 0.4 so it can be qualified rather than refused.
- Q40-C asks for the manager of Octopus. The prior lexical gate counted the place name Octopus as evidence despite no manager/role information. A role-intent gate now requires role-bearing terms in evidence and returns insufficient evidence otherwise.

Regression tests use the exact Q36 and Q40 first-person extracts, including a Gateway test proving that the unsupported manager query is Category C with no generation call even when the raw IR would otherwise clear theta_A. PR-head Core CI: **329 passed in 6.40s**; Secret Scan passed. Merge-commit CI and Secret Scan were still running when recorded.

No MCG threshold, IR formula, source metadata, privacy classification, original vector or canonical collection was modified.

**Next verification:** rerun the existing 20-case benchmark from the already-authorized five-point set using Core main `1f53d69`. This run is required to confirm that Q36-B changes to qualified B and Q40-C changes to abstention C. It will not by itself fix the five A/B scalar-IR overlap or English cross-language retrieval. P0 remains NOT ACCEPTED pending that rerun and a separate multilingual-vector experiment.

## 9 December — answerability anchor fix and multilingual embedding experiment tool

A follow-on Core main commit `1f53d69bdc3b1606127f4ec99ca3c6442c1a8fcc` tightened answerability handling after review of the first 20-case report:
- Questions asking for a person's role (manager/gerente, director, owner, etc.) now require role-bearing evidence; a named workplace alone is only a retrieval anchor.
- The default lexical coverage for partially supported compound questions was adjusted from 0.5 to 0.4, with Spanish partial-task / missing-duration regression tests. The Gateway remains responsible for Category C suppression when the answerability gate fails.
- Core CI: **329 passed in 7.68s**; dependency and compilation checks passed; Secret Scan passed.

The measured first-run A-category misses remain distinct: the five Spanish expected-A cases have IR_max values from 0.6079 to 0.7541, below the unchanged `theta_A=0.80`. The English-to-Spanish cases have substantially lower IR (0.0485–0.2962). Do not lower MCG thresholds or change the IR formula to force expected labels.

Core PR #13, **Add read-only multilingual embedding comparison for owner evaluation**, was squash-merged as `6403d145ad6f96c6050f951904fdf306d6080d3e`. PR-head checks: **332 passed in 5.40s**, Secret Scan success. Merge-commit Core CI: **332 passed in 5.40s**; compile/dependency/whitespace checks passed. Merge-commit Secret Scan: success.

The new `scripts/compare_owner_eval_embeddings.py` reads and revalidates exactly the five authorized points from the loopback staging collection, re-embeds those five point texts and the 20 questions under the existing English model and FastEmbed's multilingual MiniLM model, and compares cosine similarity, IR, answerability and unchanged MCG outcomes. It performs **zero Qdrant writes and zero generation-provider calls**, writes a redacted local report under git-ignored private evaluation output, and does not change canonical vectors.

**Next local diagnostic:** update the existing detached worktree to Core main and run the read-only embedding comparison script. This is not a new installer run, does not repeat the 20-case OpenAI benchmark and does not apply any markers. Use the results to decide whether a separate re-embedded copy and real Gateway rerun are justified. The original canonical staging vectors remain unchanged. P0 remains NOT ACCEPTED pending successful source-backed A/B/C acceptance, manual answer/locator review, positive browser journey and owner acceptance.

## 9 December — read-only multilingual embedding comparison completed

Local execution of Core's `scripts/compare_owner_eval_embeddings.py` completed against the already-purpose-authorized five-point private slice.

**Execution boundary verified by the script output:**
- `AUTHORIZED_POINTS_READ=5`
- `QDRANT_WRITES=0`
- `GENERATION_PROVIDER_CALLS=0`
- MCG remained `theta_A=0.80`, `theta_B=0.30`, `Top-K=10`.
- Private report: `data/intake/cristian/private_eval_runs/embedding-comparison-20261209T064336Z.json`.

**Results from the comparison's offline direct source-text cosine/IR calculation (not a live Gateway run):**
- Existing English MiniLM: 11/20 category-label matches; B=10, C=10, A=0.
- Multilingual MiniLM: 11/20 category-label matches; B=10, C=10, A=0.
- The alternate model improved some English-to-Spanish similarities: Q36 A probe 0.2962 → 0.6142; Q43 B probe 0.0485 → 0.3453; Q44 B probe 0.2833 → 0.6019. Q40 A probe improved 0.1268 → 0.3646. All English probes were still rejected by the current lexical answerability gate (`ALT_ANSWERABLE=False`).
- Spanish expected-A IR values under the alternate model were Q36 0.7385, Q37 0.7186, Q40 0.4771, Q43 0.6560, Q44 0.6970. None reached `theta_A=0.80`.
- Spanish expected-B values and A values overlap substantially, so a single IR threshold cannot safely separate full from partial support.

**Decision:** do not switch the existing staging embedding model or re-embed the canonical collection based on this comparison. The multilingual model is promising for cross-language similarity but did not improve total benchmark-category agreement, and the lexical answerability gate remains the dominant blocker for English questions. The comparison script re-embeds the exact five source texts in memory and computes direct source/query cosine; it is explicitly offline model selection evidence, not retrieval/Gateway answer acceptance.

### Required architecture work before another full run

1. Replace the current boolean keyword-overlap gate as the final A/B/C arbiter. It can detect some obvious missing slots (salary/manager/brand/street) but does not decompose compound questions into supported versus unsupported requested facts.
2. Add question-facet / claim-level support assessment so A means all requested factual facets are supported, B means at least one requested facet is supported but one or more are missing/uncertain, and C means none are supported. This must remain attribution-aware for first-person recollection.
3. Add bilingual semantic evidence handling; merely changing the embedding model cannot fix a language-blind lexical gate.
4. Validate against the five Q36/Q37/Q40/Q43/Q44 excerpts with independently reviewed facet annotations, negative cases and Category C no-generation assertions before running another provider-backed benchmark.
5. Preserve the existing `theta_A`, `theta_B`, IR formula and five original Qdrant vectors until a properly labelled calibration set justifies a model/policy change.

The last completed live provider-backed run remains the 20-case run at 9/20 before the latest answerability corrections. The 11/20 numbers above are an offline comparison score, not a new live-run acceptance. No source metadata, permissions, vector collections or live query results were changed by this diagnostic. **P0 remains NOT ACCEPTED.**

A source-grounded question-facet matrix is now recorded at `09_TRACKING/OWNER_EVAL_FACET_MATRIX_2026-12-09.md`. It maps the 20 A/B/C cases to requested, supported and missing fact facets and defines the next decision contract: A=all requested facets supported; B=some supported and some missing; C=none supported. This clarifies why the scalar IR threshold alone is insufficient and supplies a reviewable acceptance matrix for a future facet-aware MCG component.


## 9 December — Cristian staging checkpoint and facet-aware Core merge

Cristian replied to the founder handoff and explicitly confirmed that the 9/20 result is a staging checkpoint, not formal P0 acceptance. His requested closure items and wording are recorded in `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_P0_STAGING_CHECKPOINT_REPLY.md`. His top priority is the unsupported manager question `es-c-q40` invoking generation. He also requests an A-category explanation, English-question/Spanish-source policy, frozen criteria, larger approved subset plan and secure trace transfer. He stated that no paid provider spend is allowed without a written estimate; formal acceptance follows settlement of milestone definitions in the shareholder agreement.

### Core implementation now merged

Core PR #14, **P0: add bilingual facet-aware evidence routing for owner evaluation**, merged to Core main as `8da27b29664f479b652838ec796be17253d3ccae`.

- Adds opt-in reviewed-facet NLI support for controlled owner evaluation.
- A = every reviewed requested factual facet is supported by retrieved documentary evidence.
- B = some facets supported and some missing/uncertain; the qualified prompt names the supported and not-established facets.
- C = no requested facets supported; Gateway abstains before generation. Missing evaluator with a supplied facet set fails closed.
- The runner can accept a private local JSONL facet mapping and reports per-case generation flags, confusion matrix, accuracy, per-category precision/recall/F1, macro-F1, language metrics, Category-C false-safes and trace/locator IDs.
- The default legacy Gateway path remains backward-compatible when no reviewed facets are supplied. This is an opt-in owner-evaluation path; it does not automatically extract facets for arbitrary production Investor queries.
- The read-only embedding comparison's Qdrant scroll now filters by exact corpus ID and authorized source-line hashes, fixing the P1 scope-read concern on PR #13.
- No source approval/rights/permission field, vector, collection or MCG threshold was changed.

**Validation:** Core CI on the merge commit completed successfully: **352 passed in 6.22s**. Secret Scan also succeeded.

Core PR #15, **P0: declare isolated local NLI evaluation dependencies**, merged as `4778fce98cbd93154e5c600eb0f35c3391b7d372`. It adds an optional pinned NLI evaluation dependency group (PyTorch 2.14.1, Transformers 5.17.0, SentencePiece 0.2.1) and CPU-only Windows setup instructions. These remain excluded from the base production runtime / Docker dependency set. PR CI: 352 passed; Secret Scan succeeded.

### Immediate execution state

- 20-case owner-evaluation facet mapping (43 reviewed facts) exists only in the private local artifact directory and is deliberately not committed to Git.
- The existing Windows owner-evaluation worktree, five-point Qdrant staging collection, source manifest, exact source-line hashes, backup and purpose-bound marker are to be reused; do not rerun installation or reapply the marker.
- The next run must use local CPU NLI inference and local Ollama generation, not a paid provider. The NLI model download is public model weight retrieval only; testimony/questions remain local.
- No post-PR14 live run is recorded yet. Candidate entailment/margin floors are experimental and are not founder-approved acceptance thresholds.

### P0 remains NOT ACCEPTED

Still open: post-merge local 20-case result; calibration/freeze and founder confirmation of criteria; manual answer and locator review; authenticated real-corpus Investor positive browser journey; full real-source acceptance battery; secure transfer of raw local Gateway/embedding traces; exact additional source-record approval for any larger subset; formal shareholder-agreement milestone definitions and founder disposition. No 100% acceptance claim is supported.

## 9 December 2026 — post-PR14 five-source live facet evaluation (superseding earlier 'not yet run' statements)

A post-merge local evaluation was run against the exact owner-authorised five-point scope using the Core facet_nli path.

- Private local report: facet-evaluation-openai-20261209-164723.json.
- 20/20 cases completed; zero runner errors.
- Expected category matches: 17/20 (85%); macro-F1 0.8564.
- Observed A=6, B=8, C=6; A recall 71.43%, B recall 85.71%, C recall 100%.
- Expected-C false-safes: 0. All six expected-C cases abstained; generation invoked for 14 A/B cases and suppressed for six C cases.
- Provider/model: OpenAI gpt-4.1-mini; local NLI model MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7.
- Five allowlisted source lines / five Qdrant points verified. All remain ADMIN_PRIVADO; source approval/rights state did not change.

Three mismatches remain: es-a-q36 A-to-B, en-a-q36 A-to-B, and en-b-q43 B-to-A. The Q36 activity facet is an NLI false-negative candidate (Spanish entailment 0.664310; English entailment 0.445854). The English Q43 tent-brand meta-hypothesis is a false-positive candidate (entailment 0.820690 although the generated answer says the brand is not present). These are diagnostics; no labels or thresholds were changed after observing the run.

Disposition: execution PASS; benchmark quality NOT-PASS. The proposed rubric is not founder-approved and was not met. Human source/facet/answer/locator adjudication and calibration on a development set remain open. This is not formal P0 acceptance.

The live Q40 manager case es-c-q40 now observed C with generation_adapter_invoked=false (trace 3eca2ea6-41f9-4341-9cd4-0052b1647397), closing the requested regression for this exact owner-evaluation case. The standard Investor free-form path remains a separate limitation; PR #14 does not auto-extract facets from arbitrary UI questions.

English subgroup: 3/5 (60%, macro-F1 0.6667). Spanish subgroup: 14/15 (93.33%, macro-F1 0.9327). Existing all-MiniLM-L6-v2 retrieval remains weak for several English-to-Spanish queries. Any multilingual-vector experiment must use a separate private collection and both document/query embeddings; do not overwrite canonical vectors.

The redacted handoff contains no raw answers/traces. Raw files remain local and must be transferred only after Cristian confirms recipient and secure channel.

## 9 December 2026 — KittyKills PRECERT staging importer merged

Core PR #17 is merged to `main` as `c281a691d378f4449a2ccac7557d64d621877b97`. Merge-commit Core CI passed **363 tests**; dependency consistency, Python compilation and whitespace checks passed; full Git history Secret Scan passed.

The merged runner implements Cristian's latest explicit staging instruction for 104 canonical BIOs and 46 preserved testimony extracts. It uses the dedicated `vm_cristian_precrt_staging_20261209` collection, preserves all records as ADMIN_PRIVADO/unapproved/pending, excludes the five original ZIPs from fact indexing, keeps correction targets/variant states unchanged, and blocks external network/provider processing from the runner. Core main and Investor collections are asserted unchanged.

**Local execution status: NOT YET RUN.** The runner requires Yashas's Windows loopback Qdrant and locally cached model artifacts. The CI pass validates code, not the user's local Qdrant ingestion or acceptance battery. The new local run must produce the private acceptance report before the 104+46 staging battery can be called executed.

This staging scope is not permission to run provider-backed answers against the 104+46 package. The prior five-source OpenAI facet result (17/20, macro-F1 0.8564, zero Category-C false-safes) remains a separate historical diagnostic. No OpenAI/Ollama calls are part of the newly merged PRECERT runner.

P0 remains **not formally accepted** pending local runtime evidence, human answer/claim/locator review, any separately approved user-facing Investor journey and Cristian's formal disposition.


## 9 December 2026, 19:04 IST — local PRECERT Qdrant timeout recovery merged

The first actual V5 Windows execution completed package validation, 104 BIO / 46 testimony mapping checks, local FastEmbed preparation, offline multilingual NLI loading, and bilingual embedding comparison. It then stopped in the local Qdrant apply phase with `ResponseHandlingException: timed out`. The previous runner lacked operation-level progress markers, so the exact timed-out Qdrant request cannot be determined from that log. The error was not an OpenAI/Ollama response and no external generation provider was called.

Core PR #19 has now merged as `9f75caf9efc726aea9a2abd8c5e18864a88391f3`; PR-head CI: 366 passed; Secret Scan passed. It installs a local Qdrant resilience shim before the PRECERT runner imports QdrantClient: 180-second local request timeout, retry of repeat-safe transport failures, deterministic upsert batches of 16, scroll pages capped at 32, and operation-level Qdrant progress logging. Collection-create timeouts are checked for server-side completion.

The failed V5 log does not establish whether a pinned PRECERT staging collection or some points were partially written. The existing deterministic point IDs/fingerprints make a retry reconciliation safe: matching existing points are retained, missing points are inserted, and conflicts/unexpected points are rejected. Re-run the same V5 wrapper; it fetches current Core main and updates its clean dedicated worktree.

The no-external-provider rule remains intact. The runner uses local FastEmbed and local multilingual NLI plus an in-process recording adapter. Cristian's explicit no-external-API-with-this-data instruction remains controlling; a configured OpenAI key does not override it. Local staging execution and the acceptance report remain pending.


 
## Later 9 December 2026 — V5 local PRECERT execution

The later V5 Windows operator execution supersedes earlier same-day status text that the local staging run had not yet occurred. The local transcript reached the runner's completion banner and returned to PowerShell; the private report status is `EXECUTED; HUMAN REVIEW REQUIRED`. This is operator-provided local runtime evidence; the Hub did not independently connect to Windows/Qdrant.

The dedicated collection `vm_cristian_precrt_staging_20261209` contains 150 staged points (104 BIO + 46 preserved testimony). Package/audit integrity, initial ingestion, deterministic idempotency (150 remained 150), source ablation, synthetic-fixture revocation, audience-negative retrieval, correction preservation, and unchanged Core/Investor collection counts passed. External API/provider calls were zero. All source records remain `ADMIN_PRIVADO`, pending/unapproved, with no public, external-processing or Investor permissions.

The separate 20-case / 43-facet diagnostic scored 17/20 (85%; macro-F1 0.8564), with zero expected-C false-safes. Q40 manager-identity returned C with no generation-adapter invocation. Three mismatches remain: es-a-q36 A→B, en-a-q36 A→B, en-b-q43 B→A. The read-only bilingual embedding comparison returned 17/20 top-1 source hits for each model; the multilingual model improved English 4/5→5/5 but Spanish fell 13/15→12/15. No canonical vectors changed.

**Current disposition:** V5 PRECERT local staging milestone complete within its tested scope. Overall P0 remains OPEN / NOT FORMALLY ACCEPTED pending human review, criteria approval/locked holdout, any additional source approvals, real-source revocation evidence, positive Investor browser E2E after permissioning, secure trace transfer and Cristian's formal disposition. Full redacted ledger: `09_TRACKING/2026-12-09_PRECERT_V5_LOCAL_EXECUTION_AND_P0_CLOSURE.md`.
