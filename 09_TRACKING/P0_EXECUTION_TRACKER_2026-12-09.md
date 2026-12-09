# P0 Execution Tracker — 9 December 2026

**Technical lead:** Yashas Sadananda
**Project owner / acceptance:** Cristian José Núñez Gana
**Status:** Engineering integration complete; formal P0 acceptance open.
**Evidence policy:** distinguish remote-verified GitHub checks, local engineering reports, synthetic test results and real-corpus acceptance. Do not mark a work item accepted because code or a test exists.

| Work item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Core provider and loopback transport | Yashas | DONE — merged | PR #7 squash merge `fa05fb82c046d8f6f63020c5270f361008d8ee24`; Core CI and Secret Scan green. |
| Investor/Core request timeout | Yashas | DONE — merged | PR #4 merge `9c7aa5e334351d778e103a272d7257e8d96e1fae`; PR #5 closed as duplicate. |
| Investor regression tests | Yashas | DONE — local report | 34/34 passed on latest local test run. |
| Canonical package structural/hash validation | Yashas | DONE — local report | 104 BIO, 46 testimonies, 15 corrections, 6 unresolved variants, 14 research questions; 104/104 and 46/46 line hashes matched. |
| Isolated canonical staging | Yashas | DONE — engineering-reported | 150 records reported reconciled/retrievable in `vm_cristian_canonical_staging_20261207`; capture fresh runtime manifest tied to merged Core SHA. |
| Synthetic OpenAI end-to-end | Yashas | DONE — test passed | Two synthetic identities generated responses; cross-corpus, invalid-metadata, logout, source-revocation and cleanup tests passed. No real private source material used. |
| Provider choice for P0 | Cristian (direction relayed by Yashas) | CLEARED | Any suitable LLM/provider is acceptable for planned evaluation; no model-choice blocker. Keep `ADMIN_PRIVADO` and data governance. |
| Real-source factual evaluation | Yashas | OPEN — final P0 proof | Run supported / qualified inference / abstain tests against permitted staged sources; retain redacted prompts, claims, source locators, model/run details and MCG decisions. |
| 20-case factual benchmark | Yashas; Cristian review | OPEN | Execute and report case-by-case expected vs observed result, including source support and abstention. |
| Positive Investor/Core browser journey | Yashas | OPEN | Capture authenticated browser journey producing a real grounded/qualified answer from staging, with provenance trace. Synthetic API E2E is not a substitute. |
| Correction, idempotency, revocation, bilingualism and audience-control acceptance | Yashas; Cristian review | PARTIAL / OPEN | Preserve 8 NULL targets and 6 Miami variants; attach results for the actual staged corpus. |
| P0 owner acceptance | Cristian | OPEN | Review the redacted evidence package and record accept / punch-list decision. |
| Founder walkthrough | Yashas + Cristian | PROPOSED | Friday, 11 December 2026; time to be agreed. Not yet confirmed. |

## Scope and governance

- Canonical counts are tied to the operational package version reported on 7–8 December; preserve 104 BIOs, 46 testimonies, 15 corrections, eight NULL targets, six Miami variants and 14 research questions.
- Keep original package ZIPs under `06_ARCHIVOS_ORIGINALES_NO_INGESTAR` as audit-only.
- Keep all source records `ADMIN_PRIVADO`; do not reclassify sources, flatten attributions, force correction targets or convert unresolved research questions into facts.
- The updated provider direction clears the LLM/model choice for P0 evaluation. It does not remove data-subject rights, third-party privacy, production or public-release controls.
- Do not include raw private source material, P01–P10 correspondence, recordings, transcripts or secrets in the founder handoff ZIP.

## Acceptance decision

**Do not mark P0 formally complete yet.** The engineering foundations, merged integrations and synthetic end-to-end acceptance are complete. The final real-corpus factual benchmark, positive browser journey evidence and owner acceptance must be recorded before the milestone is declared accepted.

### First-person evaluation execution — 9 December

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Source selection | Yashas | PREPARED | Five first-person testimony lines Q36/Q37/Q40/Q43/Q44 from SRC-013; mapped to five BIO IDs; exact original R1 hashes and BIO/source trace rows verified. |
| Source exclusions | Yashas | PREPARED | No provisional privacy restriction, no related-person list, no corrections or Miami overlap; all five remain ADMIN_PRIVADO. Other 41 extracts remain outside this batch. |
| Core evaluation path | Yashas | PR OPEN | Core PR #8 adds hash-locked retriever, guarded additive scope marker, lifecycle-tombstone check, Core Gateway benchmark runner and tests. |
| Scope preflight / backup / apply | Yashas | NOT RUN ON WINDOWS | Run against the existing loopback staging collection; require exactly five points; backup before additive marker. |
| 20-case benchmark | Yashas | NOT RUN ON WINDOWS | Five Spanish A, five Spanish B, five Spanish C and five English cross-language probes; preserve all mismatches. |
| Human answer/source review | Yashas + Cristian | OPEN | Review generated answers and source/locator traces. |

### Owner-authorised evaluation code — merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Core evaluation implementation | Yashas | MERGED | PR #8 squash merge 38bfee3871b86a6966cb8d657d67176133a3d404. |
| Core automated validation | Yashas / CI | PASS | Core CI 318 passed; compilation, dependency consistency and whitespace checks passed; Secret Scan success. |
| Local evaluation kit | Yashas | PREPARED / VERIFIED | Five source hashes and BIO/source mappings verified against the original embedded R1 archive; 20-case benchmark packaged; no raw testimony included. |
| Windows Qdrant preflight | Yashas | NOT RUN HERE | Run preflight; it must match exactly five pending/private preserved-testimony points. |
| Purpose-specific evaluation marker | Yashas | NOT APPLIED HERE | Apply only after five-point preflight passes; backup is created first. |
| 20-case Core A/B/C benchmark | Yashas | NOT RUN HERE | Run with explicit provider; review all expected-vs-observed outcomes and source/locator traces. |
| Owner review / P0 acceptance | Cristian | OPEN | Review the redacted output and record accept / punch list. |

### Final owner-evaluation runner hardening — merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Per-case source isolation | Yashas | MERGED | PR #9 squash merge 19200405c52a6f7bba85cc67a595b245d7cfcbf9. Each benchmark case is isolated to its own source-line hash. |
| Exact staging collection pin | Yashas | MERGED | Owner-evaluation scope requires vm_cristian_canonical_staging_20261207; any other collection is refused. |
| Claim-bearing chunk preflight | Yashas | MERGED | Claim-bearing chunks fail closed before the scope marker is written. |
| Core test suite | CI | PASS | Merge commit Core CI: 320 passed; compilation, dependency consistency and whitespace checks passed. |
| Secret Scan | CI | PASS | Merge commit Secret Scan success. |
| Local evaluation installer | Yashas | PREPARED | ZIP contains exact manifest, 20-case benchmark, verifier, checksums and one-command PowerShell installer; no raw testimony or secrets. |
| Windows Qdrant preflight | Yashas | NOT RUN HERE | Installer checks exact five eligible pending/private testimony points on the user's loopback staging collection. |
| Scope marker and backup | Yashas | NOT RUN HERE | Installer backs up the five selected points, adds only evaluation-specific metadata and verifies readback. |
| 20-case OpenAI evaluation | Yashas | NOT RUN HERE | Installer records expected/observed A/B/C, private answers, trace IDs and source locators in git-ignored output. |
| Human answer/locator review | Yashas + Cristian | OPEN | Review local report before formal P0 acceptance. |

### Final hardening and one-command local execution kit

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| PR #9 per-case source isolation / exact collection pin | Yashas | MERGED | Squash commit 19200405c52a6f7bba85cc67a595b245d7cfcbf9. |
| Core full suite and security scan | CI | PASS | Merge commit: 320 passed; compile/dependency/whitespace pass; Secret Scan success. |
| Windows installer ZIP | Yashas | PREPARED | Isolated worktree, safe .env reuse, package verifier, five-point read-only preflight, backup/apply, 20-case run. ZIP integrity passed. |
| Local five-point preflight/apply | Yashas | NOT RUN IN HOSTED SESSION | Requires the user's Windows Docker/Qdrant loopback. Installer stops before Qdrant write unless exactly five points pass. |
| 20-case OpenAI benchmark | Yashas | NOT RUN IN HOSTED SESSION | Runs only after preflight and backup; captures raw answers and traces in git-ignored local output. |
| Manual answer/source/locator review | Yashas + Cristian | OPEN | Complete after run report is generated. |

### 9 December — staging identity mismatch diagnosed and code fix merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Local read-only mismatch diagnosis | Yashas | DONE | Q37 diagnostic: canonical source lineage `SRC-013`; staging point has `document_id=Q37`, `source_id=TEST:Q37`; exact source-line hash matched. No Qdrant writes occurred. |
| Core source identity fix | Yashas | MERGED | PR #10 squash merge `1d676c99402d4e01f70adf9b25cc058769cac5ff`. Explicit per-hash map binds document ID and exact staging point source ID. |
| PR checks | CI | PASS | PR-head Core CI and Secret Scan passed. Merge-commit Core CI: 321 passed in 6.54s; compile/dependency/whitespace checks passed. Merge-commit Secret Scan passed. |
| Updated private kit | Yashas | PREPARED / VERIFIED | `VERIDICAL_MIND_OWNER_EVALUATION_PREP_2026-12-09_IDENTITY_FIX.zip`; SHA-256 `5dd30b31eac53d8073de1457e264097221792728da95c38a3a23dc4913f2b0c8`; ZIP CRC/internal checksums/source verifier pass. |
| Fresh local evaluation worktree | Yashas | PREPARED | New installer creates `veridical-mind-core-owner-eval-identity`; prior failed evaluation worktree and dirty original Core checkout are left untouched. |
| Five-point Qdrant preflight | Yashas | OPEN | Run updated kit; it must validate all five exact hash/document/point mappings and all pending/private governance fields. |
| Apply / 20-case LLM evaluation | Yashas | NOT RUN | Installer only proceeds after all five preflight checks pass; backup precedes additive evaluation marker. |
| Human review / P0 acceptance | Yashas + Cristian | OPEN | Review every answer and source/locator trace; do not mark P0 complete yet. |

### 9 December — five-point owner evaluation and first 20-case run

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Corrected Core revision / local focused tests | Yashas | PASS | Core main `1d676c9`; 27/27 focused unit tests passed in the detached evaluation worktree. |
| Canonical package and allowlist verification | Yashas | PASS | 5/5 original R1 line hashes; 5/5 BIO/source traces; 5/5 privacy checks; zero correction/Miami overlap; 20 benchmark cases. |
| Exact five-point read-only Qdrant preflight | Yashas | PASS | Exactly five private pending testimony points matched the hash/document/point identity map. |
| Pre-write point backup | Yashas | PASS | Backup SHA-256 `8f046eafa988582ce9935e9b1d07c7e2638c819929e1260cf7c03457aab76b5a`. |
| Purpose-bound evaluation marker | Yashas | APPLIED / READBACK PASS | Five points only. Installer states source approval, rights, verification, lifecycle, permission and general external-processing fields unchanged. |
| 20-case provider-backed benchmark | Yashas | EXECUTED / ACCEPTANCE FAIL | 20/20 runner cases completed; zero execution errors; category matches 9/20 (45%); observed B=10, C=10, A=0. |
| Spanish expected-A cases | Yashas | FAIL | All five expected A were observed B. Inspect IR max versus `theta_A`; do not lower thresholds just to match labels. |
| Expected-B cases | Yashas | PARTIAL | Four Spanish expected-B cases matched B; Q36 was observed C. English expected-B probes were observed C. |
| Expected-C abstention | Yashas | PARTIAL | Four Spanish expected-C cases and one English expected-C case observed C. Q40 expected-C was observed B and invoked generation; investigate answerability false-positive. |
| Bilingual retrieval | Yashas | FAIL / DIAGNOSIS NEEDED | English-to-Spanish expected A/B cases observed C. Current `all-MiniLM-L6-v2` query model is English-oriented; any multilingual test requires a separate re-embedded collection, not query-only model switching. |
| Answerability validation | Yashas | OPEN | Current gate is token-overlap based. Inspect Q40 salary false-positive and Q36 / English false-negatives; add intent/slot regression tests. |
| P0 A/B/C acceptance | Cristian / Yashas | NOT ACCEPTED | Do not relabel cases or adjust MCG thresholds/formula to force a pass. Capture IR/threshold/answerability diagnostics, fix with tests, then rerun. |
| Human answer/source/locator review | Yashas + Cristian | OPEN | Private report remains on Windows, git-ignored. Review locally; do not commit raw answers or source text. |

### 9 December — answerability correction and diagnostics merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Unsupported salary query false-positive guard | Yashas | MERGED | Core PR #11, squash commit `701e979572e08c0dca0817834b7a83f1ba2692d2`. Exact-pay questions require payment-specific evidence plus an amount marker; workplace-only evidence no longer suffices. |
| Answerability / MCG diagnostics | Yashas | MERGED | Private report now records answerability sufficiency/term overlap, per-case IR_max, IR_avg, ICR, configured theta_A/theta_B/Top-K and embedding model. |
| Core validation | CI | PASS | PR head and merge commit each: **326 passed**; compile/dependency/whitespace checks passed; Secret Scan passed. Merge-commit CI: 326 passed in 6.48s. |
| Threshold / IR preservation | Yashas | PRESERVED | No MCG threshold, IR formula or ICD value changed. |
| Local re-evaluation | Yashas | OPEN | Re-run the 20-case evaluation from the existing detached worktree after fast-forwarding it to Core main; do not rerun installer or reapply markers. Review new per-case metrics before any more tuning. |
| Multilingual cross-encoder / embeddings | Yashas | OPEN / EXPERIMENT REQUIRED | Current query model is English-oriented. Any bilingual experiment must re-embed only the five selected points into a separate private collection; do not change original staging vectors or use a query-only model swap. |

### 9 December — answerability anchor and partial-support guard merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Q36 partial evidence false-negative | Yashas | FIX MERGED | PR #12 lowers lexical relevance cutoff from 0.5 to 0.4; exact source-backed Q36 partial query regression added. The response remains qualified by the existing B gateway instruction. |
| Q40 manager identity false-positive | Yashas | FIX MERGED | Role-intent check requires role-bearing evidence; exact Q40 "manager of Octopus" query no longer treats place mention alone as support. Gateway test proves C/no generation even at high raw IR. |
| Core automated validation | CI | PASS (PR HEAD) | 329 tests passed in 6.40s; dependency/compile/whitespace checks passed; Secret Scan passed. Merge-commit workflows still running when recorded. |
| Existing Qdrant evaluation scope | Yashas | PRESERVED | No additional source points, payload markers, approvals, rights, lifecycle fields, permissions or vectors changed by PR #12. |
| Re-run 20-case evaluation | Yashas | OPEN | Update existing detached worktree to merged Core main; run only benchmark script. Do not reinstall or reapply the marker. |
| Expected scalar-IR A/B overlap | Yashas / Cristian | OPEN — DESIGN/CONFIG DECISION | A/B score distributions overlap; a single theta_A cannot perfectly separate curated labels. Needs approved architecture/threshold calibration decision, not arbitrary tuning. |
| English-Spanish cross-language retrieval | Yashas | OPEN — ISOLATED EXPERIMENT | Use multilingual query and document embeddings together in a separate private copy of the five records. No query-only model swap or change to original vectors. |

### 9 December — answerability anchor follow-up and read-only embedding comparison

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Role-answer false-positive guard | Yashas | MERGED | Core main `1f53d69`: role questions require role-bearing evidence; a named workplace alone is insufficient. |
| Partial compound-question support | Yashas | MERGED | Default lexical coverage threshold adjusted to 0.4 with Spanish Q36 partial-task/duration regression. Does not alter MCG A/B/C thresholds. |
| Core validation for answerability follow-up | CI | PASS | 329 passed in 7.68s; dependency/compile checks and Secret Scan passed. |
| Remaining A threshold gap | Yashas / Cristian input | OPEN | Spanish direct A IR_max 0.6079–0.7541 vs theta_A 0.80. Threshold must not be changed without owner calibration. |
| Cross-language retrieval gap | Yashas | OPEN / MEASURE | English-to-Spanish IR 0.0485–0.2962 with current English model. Do not mix query-only multilingual vectors with existing indexed vectors. |
| Read-only embedding comparison utility | Yashas | MERGED | Core PR #13 merge `6403d145ad6f96c6050f951904fdf306d6080d3e`; PR-head and merge-commit validation passed: **332 tests in 5.40s**; compile/dependency/whitespace checks passed; Secret Scan success. |
| Offline multilingual comparison | Yashas | OPEN — local | Script reads exactly five owner-authorized points and compares baseline vs multilingual text/query embeddings; zero Qdrant writes, zero generation API calls. Run from existing detached evaluation worktree. |
| Separate multilingual vector experiment / real Gateway run | Yashas | NOT STARTED | Only consider after read-only scores justify it; use a separate private collection and retain all source permissions. |
| P0 owner acceptance | Cristian | OPEN | No benchmark pass, positive browser journey or formal acceptance yet. |

### 9 December — offline multilingual embedding comparison completed

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Read-only comparison execution | Yashas | PASS | 5 exact authorized points read; zero Qdrant writes; zero generation-provider calls; local report `embedding-comparison-20261209T064336Z.json`. |
| Existing English MiniLM offline score | Yashas | DIAGNOSTIC | 11/20 expected category-label matches; observed B=10, C=10, A=0. This is direct source-text cosine/IR evaluation, not live Core Gateway acceptance. |
| Multilingual MiniLM offline score | Yashas | DIAGNOSTIC | 11/20 expected category-label matches; observed B=10, C=10, A=0. Some English↔Spanish similarities improve materially, but all English cases still fail lexical answerability. |
| Cross-language answerability | Yashas | OPEN / BLOCKER | Current token-overlap gate rejects all five English probes even when multilingual similarities improve. Needs bilingual semantic/facet coverage, not embedding model swap alone. |
| A/B distinction | Yashas + reviewer | OPEN / BLOCKER | Spanish A IR and B IR distributions overlap; one global IR threshold cannot safely separate complete from partial support. Need claim/facet completeness assessment. |
| Existing Qdrant vectors / permissions | Yashas | PRESERVED | Diagnostic made no writes. Do not switch model or re-embed canonical points until a separate isolated collection and proper acceptance plan exist. |
| Next A/B/C engine revision | Yashas | NOT STARTED | Design question-facet coverage: A all requested facts supported; B some supported plus missing/uncertain facts; C no requested factual facet supported. Attribution to first-person testimony remains mandatory. |
| Live provider-backed rerun | Yashas | HOLD | Do not rerun full provider benchmark until bilingual answerability and A/B facet completeness pass local unit/acceptance tests. |
| P0 acceptance | Cristian | OPEN | Offline embedding comparison is not a live Gateway acceptance and does not close P0. |

### 9 December — reviewed facet matrix added

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Case-level requested/supported/missing fact mapping | Yashas | DOCUMENTED | `09_TRACKING/OWNER_EVAL_FACET_MATRIX_2026-12-09.md` covers all 20 cases and defines A=all requested facets, B=partial facet support, C=no requested facet support. |
| Scalar IR threshold calibration | Yashas / reviewer | NOT SUFFICIENT | Alternate Spanish A and B IR distributions overlap. No single `theta_A` can correctly separate the reviewed cases without misclassification. Do not tune from this slice. |
| Next MCG architecture | Yashas | OPEN | Implement and test a bilingual, facet-aware support/qualification decision before another provider-backed run. Category C must suppress generation; evidence must retain original source/locator attribution. |
### 9 December — consolidated founder handoff

| Gate | Status | Evidence / action |
|---|---|---|
| Founder handoff package | PREPARED | `VERIDICAL_MIND_CRISTIAN_P0_FOUNDER_HANDOFF_2026-12-09.zip`; contains executive verdict, engineering merges, local evaluation evidence, acceptance matrix, remaining work, non-claims and message to Cristian. No raw testimony, private answers, recordings or secrets included. |
| Hub founder handoff record | COMMITTED | `09_TRACKING/CRISTIAN_P0_FOUNDER_HANDOFF_2026-12-09.md`; commit `d35cfa9fde44abeefff5b5982a47cb758ed86965`. |
| Current status snapshot | UPDATED | `00_PROJECT_OVERVIEW/CURRENT_STATUS.md`; latest snapshot supersedes older historical rows that said the five-point run had not yet occurred. |
| P0 acceptance | OPEN | First live run = 9/20; no post-fix live rerun; manual answer/locator review, positive browser journey, real-source acceptance battery and founder sign-off outstanding. |

**Submission recommendation:** send the package now as an engineering handoff for founder review, clearly labelled not yet accepted. Cristian should adjudicate the A/B/C facet gold labels and decide whether the remaining gates are required before P0 sign-off.

### 9 December — Cristian staging-checkpoint response and facet-aware Core implementation

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Cristian's staging-checkpoint reply | Yashas | RECORDED | `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_P0_STAGING_CHECKPOINT_REPLY.md`; he accepts staging status, not P0 acceptance, and requests six closure items. |
| Code-level `es-c-q40` pre-generation protection | Yashas | IMPLEMENTED / CI PASS | Core PR #14, merged as `8da27b29664f479b652838ec796be17253d3ccae`; reviewed facet-C returns before generation. Existing role-evidence guard from PR #12 remains. |
| Facet-aware A/B/C path for owner evaluation | Yashas | MERGED / CI PASS | Core PR #14; all reviewed facets must be supported for A, some for B, none for C. B prompt explicitly lists supported and missing facts. |
| Core validation for PR #14 | CI | PASS | 352 tests passed in 6.22s on merge commit; Secret Scan succeeded. |
| PR #13 embedding comparison scope review finding | Yashas | FIX MERGED | PR #14 filters second Qdrant scroll by exact corpus ID and allowlisted source hashes; no wider payload scan. |
| Optional local NLI dependencies | Yashas | MERGED / CI PASS | Core PR #15, merge `4778fce98cbd93154e5c600eb0f35c3391b7d372`; optional pinned PyTorch/Transformers/SentencePiece group, CPU-only Windows setup docs. |
| Core validation for PR #15 | CI | PASS | 352 tests passed; Secret Scan succeeded. Base production lock remains unchanged. |
| Private 20-case facet mapping | Yashas | PREPARED LOCALLY | 20 cases / 43 facets; excluded from Git because it contains private fact projections. Use only in the git-ignored private evaluation directory. |
| Post-merge local facet-NLI Gateway run | Yashas | OPEN / REQUIRED | Refresh existing isolated Windows worktree to Core main; install optional local dependencies if missing; run with local Ollama and the five existing approved points. Do not use paid provider. |
| Candidate NLI thresholds | Yashas / Cristian | EXPERIMENTAL / NOT APPROVED | 0.80 entailment + 0.15 margin are initial values only; calibration and founder decision required before holdout. |
| Generic production free-form facet extraction | Yashas | OPEN / SEPARATE DESIGN | PR #14 is an opt-in reviewed-facet evaluation path, not arbitrary query facet extraction; Investor public API remains server-controlled. |
| Real-corpus Investor positive browser journey | Yashas | OPEN | Requires local Core/Investor service, correct Node runtime, approved corpus/config and a successful positive evidence query. |
| Larger evaluation subset | Cristian / Yashas | BLOCKED ON EXACT RECORD APPROVAL | Current approval remains five direct first-person records; no expansion to 20–25 records until exact extra IDs are explicitly approved. |
| Secure raw trace transfer | Yashas / Cristian | OPEN | Confirm secure channel/recipient, hash exact local JSON reports, transfer privately and record receipt; do not send raw traces by ordinary Gmail. |
| Manual answer/locator review | Cristian | OPEN | Review per-case answers, evidence IDs, source versions and locators from the private report. |
| Written acceptance criteria | Cristian | PROPOSED / NOT APPROVED | 90% accuracy, >=90% recall each class, macro-F1 >=0.90, zero expected-C false-safe remain proposed until founder confirms. |
| Paid provider usage | Cristian | BLOCKED | No paid provider spend until a written estimate is supplied and Cristian explicitly approves. |
| Formal P0 acceptance / shareholder milestones | Cristian / counsel | OPEN | Resolve milestone definitions in shareholder agreement, then record dated formal disposition. |

**P0 status after engineering merge:** Core facet-aware owner-evaluation capability is merged and CI/Secret Scan are green. Local private evaluation, manual review, browser acceptance, source expansion (if approved), secure trace transfer and formal acceptance remain open. P0 remains NOT ACCEPTED.


### 9 December — reconciliation of the per-case generation-invocation CSV

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Original per-case CSV invocation column | Yashas | CORRECTED DERIVATIVE PREPARED | The original CSV marked nine observed-B cases as `generation_invoked=No`, while the original live Gateway run output explicitly reported `generation_adapter_invoked=True` for all ten B cases. |
| Corrected redacted CSV | Yashas | PREPARED LOCALLY | `11_PER_CASE_A_B_C_CLASSIFICATIONS_2026-12-09_CORRECTED.csv`; sets generation Yes for observed A/B and No for C, and adds an `expected_c_false_safe` column. |
| Actual expected-C false-safe | Yashas | CONFIRMED IN ORIGINAL RUN | Only `es-c-q40`: expected C, observed B, generation invoked. Normal qualified B generation is not itself an unsafe C false-safe. |
| Benchmark result | CI / Yashas | UNCHANGED | 9/20 (45%); observed A=0, B=10, C=10; generation invoked for 10 B cases. |
| Post-PR14 Q40 validation | Yashas | OPEN | Local five-source 20-case facet run must show `es-c-q40` as C with zero generation invocations. |

Do not reuse the original CSV with the incorrect invocation flags. The reconciliation does not change the original category labels, match count or source scope. Details: `09_TRACKING/2026-12-09_P0_PER_CASE_CSV_RECONCILIATION.md`.

### 9 December — post-PR14 OpenAI facet evaluation executed

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Post-PR14 20-case facet execution | Yashas | EXECUTED — 20/20; quality NOT PASSED | Private local report facet-evaluation-openai-20261209-164723.json; 0 runner errors; 17/20 matches (85%); macro-F1 0.8564. |
| Category-C suppression / Q40 role regression | Yashas | LIVE CASE PASS | All 6 expected-C cases observed C, zero C false-safes; es-c-q40 trace 3eca2ea6-41f9-4341-9cd4-0052b1647397, generation not invoked. |
| A/B completeness diagnostics | Yashas + Cristian/reviewer | DIAGNOSTIC COMPLETE; REVIEW OPEN | Three mismatches: es-a-q36, en-a-q36, en-b-q43. Do not retune the same 20-case set. |
| English-over-Spanish | Yashas | PROPOSAL UPDATED; EXPERIMENT OPEN | English 3/5 (60%) vs Spanish 14/15 (93.33%); multilingual document+query vectors required for any experiment. |
| Acceptance criteria v0.2 | Yashas / Cristian | PROPOSED; NOT APPROVED | 60-case/20-per-class, 30/30 language, >=20 EN-to-ES, >=90% accuracy/per-class recall/macro-F1, zero C false-safe, zero errors, 100% locator traceability, 20% locked holdout. Written owner approval required. |
| Larger approved subset | Cristian / Yashas | PLAN READY; BLOCKED ON RECORD-LEVEL APPROVAL | Current approval remains exactly five records; do not ingest/evaluate more without exact written additional IDs and exclusions. |
| Secure trace transfer | Yashas / Cristian | PENDING SECURE CHANNEL | Raw report remains local/git-ignored; obtain recipient/channel confirmation, local SHA-256 inventory, redaction review and receipt. |
| Positive real-corpus Investor browser journey | Yashas / Cristian | NOT VERIFIED / PERMISSION-BOUND | Five owner-evaluation points remain pending/unverified and ADMIN_PRIVADO; do not enable them as user-facing Investor corpus data. Requires separately approved Investor audience/corpus mapping. |
| Formal P0 acceptance | Cristian | OPEN | Criteria approval, human review, any required expansion, secure transfer and shareholder-milestone definitions remain outstanding. |

The 17/20 result supersedes the earlier 9/20 baseline for the post-PR14 owner-evaluation path. It does not erase the historical baseline; both remain separate dated runs.

### 9 December — KittyKills PRECERT 104+46 staging importer merged

| Item | Owner | Status | Evidence / next step |
|---|---|---|---|
| Founder-authorised PRECERT scope | Cristian / Yashas | SCOPE RECORDED | Latest founder message permits the 104 BIO + 46 preserved testimony records into staging only; all remain ADMIN_PRIVADO. It prohibits all external API calls with this package and access-level changes; original five ZIPs remain audit-only. |
| Core staging importer and acceptance runner | Yashas | MERGED | Core PR #17 merged to main as `c281a691d378f4449a2ccac7557d64d621877b97`. |
| Core CI | CI | PASS | Merge commit: **363 passed**; dependency consistency, Python compilation and whitespace checks passed. |
| Full Git history Secret Scan | CI | PASS | Merge-commit Secret Scan completed successfully. |
| Typed corrections and unresolved Miami variants | Yashas | MERGED / TESTED | 15 corrections preserve eight NULL targets and six inferred/unresolved links; the one archive-verified relation is trace-linked but unapplied/unapproved. Six Miami variants are a separate unresolved type with NULL targets. |
| Package integrity checkpoint | Yashas | VERIFIED EARLIER | Outer ZIP 1,714,247 bytes; SHA-256 `15b08fabaf95776a513fd917753dce57743735177a67af90ff39b941f355fd99`; 24/24 manifest entries and 5/5 nested audit ZIPs checked. |
| Private Windows launcher | Yashas | PREPARED | Uses existing local 20-case benchmark and 43-facet mapping, fetches merged Core code only, validates the original package digest, and runs offline against loopback Qdrant. |
| Local 104+46 staging ingestion | Yashas | NOT YET RUN | Run the supplied one-command launcher on the operator's Windows machine. It writes only the dedicated PRECERT staging collection and leaves Core main/Investor collections unchanged. |
| Acceptance battery readback | Yashas | NOT YET RUN | Requires local evidence for idempotency, ablation, synthetic revocation lifecycle, bilingual embeddings, facet-Gateway C suppression, audience control, point counts and collection invariance. |
| Query/answer evaluation on the 104+46 data | Yashas / Cristian | NOT AUTHORISED BY STAGING SCOPE | The new permission is staging ingestion only; do not send this package to OpenAI/Ollama or run provider-backed answers. Keep the earlier five-source facet evaluation as a separate historical diagnostic. |
| Human evidence/answer/locator review | Yashas + Cristian | OPEN | Review actual run output and case-level evidence after local execution. |
| Positive Investor browser journey and formal P0 acceptance | Yashas / Cristian | OPEN | Staging-only private records are not enabled for Investor/public audiences; separate approved audience permissions and owner disposition remain required. |

Core source-code acceptance is merged and CI-verified; the local Windows/Qdrant run is still a distinct execution gate. Do not mark P0 or the staging acceptance battery complete until the local report exists and has been reviewed.


## 9 December 2026, 19:04 IST — V5 timeout incident and recovery

| Item | Status | Evidence / next step |
|---|---|---|
| First local V5 preflight | PASS | Package/hash and schema counts; local embedding/NLI caches loaded; bilingual embedding diagnostic completed. |
| First local Qdrant apply | FAILED / PARTIAL STATE UNKNOWN | `ResponseHandlingException: timed out` after local model checks. Runner had no stage instrumentation, so we cannot state which Qdrant request timed out or whether the pinned collection was partially populated. |
| Qdrant resilience fix | DONE — merged | Core PR #19 / commit `9f75caf9efc726aea9a2abd8c5e18864a88391f3`; CI 366 passed; Secret Scan passed. 180s timeout, retry-safe operations, 16-point upsert batches, scroll page 32, collection-create recovery, operation logs. |
| PRECERT collection reconciliation | PENDING LOCAL RETRY | Re-run the same V5 wrapper. It fetches the new main commit. Deterministic point IDs/fingerprints reconcile prior matching writes and add only missing points; conflicting/unexpected records remain blocked. |
| Full local acceptance report | PENDING | Require all ingest, idempotency, ablation, audience, synthetic revocation, bilingual NLI/gateway and unchanged main/Investor count checks to pass. |

The latest failure is not evidence of a model/provider failure. The NLI and embedding models were loaded locally; no OpenAI/Ollama API call occurred. The staging-runner design intentionally uses a recording adapter for gateway route testing rather than live answer generation; no generation provider is permitted with this full PRECERT package without Cristian's separate approval.


 
## Later 9 December V5 local execution result

The earlier tracker items marked local ingestion and the V5 diagnostic "not run" are superseded within the precise scope of the completed operator run. V5 reports: 150/150 staging points; 150 after repeat ingestion; package/audit integrity pass; ablation pass; synthetic-only revocation pass; audience-negative pass; correction/variant preservation; unchanged Core/Investor collection counts; zero external API/provider calls. The 20-case/43-facet diagnostic returned 17/20 (85%, macro-F1 0.8564), zero expected-C false-safes and the exact Q40 manager question as C/no-generation. Three category mismatches remain.

**Close the bounded V5 local staging execution task. Do not close overall P0.** Outstanding: human answer/source/locator review, source-owner adjudication of three mismatches, founder-approved criteria and locked holdout, additional source approval before expansion, real-source revocation evidence, positive Investor browser E2E after permissioning, secure trace transfer, and Cristian's formal disposition. See `09_TRACKING/2026-12-09_PRECERT_V5_LOCAL_EXECUTION_AND_P0_CLOSURE.md`.
