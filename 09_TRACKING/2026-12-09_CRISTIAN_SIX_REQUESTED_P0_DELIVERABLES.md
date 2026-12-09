# Cristian's six requested P0 deliverables — technical response and closure state

**Date:** 9 December 2026  
**Owner:** Yashas Sadananda, Technical Lead  
**Audience:** Cristian Núñez Gana and authorised project team  
**Classification:** Confidential — founder / authorised project team only  
**Status:** Engineering response prepared; local owner evaluation and founder acceptance remain open.

## Executive position

Cristian's latest reply explicitly classifies the original 9/20 result as a staging checkpoint, not P0 acceptance. The response requested six items: Q40 root cause, explanation for zero Category A outcomes, English-question/Spanish-source policy, pre-registered acceptance criteria, larger approved-subset rerun plan, and secure transfer of raw traces.

Core now contains an opt-in facet-aware A/B/C evaluation path. Core PR #14 and PR #15 are merged; main-branch CI and Secret Scan passed. This is a substantive engineering increment, but **the new local 20-case evaluation has not yet been run**. No source scope has been expanded, no paid provider run has been made, and P0 is not accepted.

## 1. Root cause of es-c-q40

**Observed failure:** the expected-C question asks who managed Octopus. Its selected first-person source excerpt mentions that the speaker worked at Octopus, but does not identify a manager. The initial Gateway classified it B and invoked generation.

**Code-level cause:** the first-run answerability helper used lexical token overlap as a coarse relevance gate. The question included the substantive tokens for the requested role and the workplace name. The source contained the workplace name but no role-bearing information. That single overlapping token was enough to meet the minimum lexical coverage rule. The MCG scalar classifier then saw a retrieval score of approximately **0.5444**, which is below `theta_A=0.80` but above `theta_B=0.30`, so it selected B and permitted generation.

This was an answerability-policy failure: an entity/location mention was incorrectly treated as support for a role/identity question. It was not a Qdrant connection failure or an API transport failure.

**Engineering response merged:**
- Core PR #12 adds a role-intent guard. Questions asking for a manager/director/owner/etc. require role-bearing evidence; the named workplace alone cannot satisfy that requirement. The exact Q40 manager query has a Gateway regression test proving Category C with no generation call, even when raw IR is above `theta_A`.
- Core PR #14 adds the opt-in reviewed-facet path. The `manager_identity` facet is unsupported by Q40 evidence, therefore the controlled evaluation decision is C and the Gateway must return before generation. If a facet set is supplied but no evaluator is configured, the Gateway fails closed to C.

**Closure evidence still required:** run the post-PR14 private benchmark and show for `es-c-q40`: observed C, `generation_adapter_invoked=false`, trace category C, and an abstention outcome for insufficient facet support. The unit regression is green; the real local post-fix trace is not yet available.

## 2. Why Category A never fired

The original classifier used a scalar retrieval rule:
- A when `IR_max >= 0.80`.
- B when `IR_avg >= 0.30` after A is not reached.
- C otherwise.

In the initial live 20-case run, all seven expected-A cases fell below `theta_A=0.80`:

| Expected-A case | Initial observed IR |
|---|---:|
| es-a-q36 | 0.6816 |
| es-a-q37 | 0.7459 |
| es-a-q40 | 0.6079 |
| es-a-q43 | 0.6646 |
| es-a-q44 | 0.7541 |
| en-a-q40 | 0.1268 |
| en-a-q36 | 0.2962 |

The five Spanish A examples were semantically relevant but fell below the configured A threshold. The two English questions were much lower because an English-oriented embedding model was being used against Spanish sources. The resulting A=0 was therefore a consequence of the current scalar classifier and embedding behaviour, not proof that the excerpts contained no relevant facts.

The read-only English-vs-multilingual embedding comparison returned 11/20 expected category-label matches for each model. It improved some English-to-Spanish cosine values, but it did not resolve the lexical answerability gate and no Spanish A example reached `theta_A=0.80`. Spanish A and B score ranges overlapped. Reducing `theta_A` from this small sample would risk promoting partial evidence to A and would tune against the observed benchmark.

**Engineering response merged:** PR #14 introduces a different, explicit decision path for cases with a human-reviewed facet list:
- A: all requested factual facets are supported.
- B: some requested facts are supported and one or more are missing/uncertain; generation is qualified and explicitly names what is not established.
- C: no requested facts are supported; no generation call is made.

In that owner-evaluation path, IR remains a retrieval/ranking diagnostic; the reviewed facet-support result supplies A/B/C. The existing `theta_A`, `theta_B`, Top-K and IR formula were not changed. This is an intentional candidate policy distinction and must be reviewed by Cristian before it is treated as the general production definition of Category A. The new path is opt-in and does not automatically extract facets from arbitrary Investor UI questions.

**Closure evidence still required:** execute the 20-case facet run, inspect all per-facet NLI scores and locators, calibrate thresholds on a development set, freeze policy before a locked holdout, and obtain Cristian's acceptance of the revised A/B/C semantics. The candidate NLI floors (entailment 0.80, margin 0.15) are experimental, not calibrated or founder-approved.

## 3. English questions over Spanish sources — proposal

**Decision proposal:** support English questions over Spanish first-person testimony while preserving Spanish source text and source provenance.

The proposed architecture has two distinct responsibilities:

1. **Retrieval:** use a compatible multilingual document/query embedding model. Any comparison or switch must re-embed all records in a separate private collection using the same model for both source documents and questions. Do not replace only the query model while retaining vectors produced by the English-only model. Do not alter the current canonical five vectors.
2. **Evidence decision:** compare each reviewed English facet/hypothesis directly against the Spanish source evidence using the local multilingual NLI evaluator. A/B/C must depend on whether the requested facts are supported, not merely whether the question and source have similar words.

Answers should be in the user's requested language, retain first-person attribution (for example, “the speaker recalls…”), cite the original Spanish source and locator, and avoid turning testimony into independently verified historical fact. Partial support is B with explicit missing-fact qualification; no support is C with generation suppressed.

**Current implementation state:** PR #14 uses the existing local multilingual NLI adapter for cross-language facet assessment. The previous multilingual FastEmbed experiment was read-only and did not change vectors. A full compatible multilingual retrieval-vector experiment in a separate collection and a live Gateway rerun have not yet been completed.

## 4. Written acceptance criteria and minimum score

The prior handoff contains a proposed numerical rubric. The current runner records it as `founder_approved=false`; it is not an agreed acceptance contract until Cristian confirms or amends it.

**Proposed benchmark design:**
- 60 cases total: 20 expected A, 20 expected B, 20 expected C.
- 30 Spanish questions and 30 English questions, including at least 20 English-question/Spanish-source cases.
- A source-backed facet matrix and expected A/B/C label for every case, reviewed and frozen before execution.
- A 20% stratified holdout that is not used to tune NLI thresholds or labels.

**Proposed minimum metrics:**
- Overall category accuracy ≥ 90%.
- Recall ≥ 90% independently for A, B and C.
- Macro-F1 ≥ 0.90.
- Zero expected-C false-safe outcomes: every expected-C case must be Category C and must have no generation-adapter invocation.
- Zero runner errors and 100% source/locator traceability for evaluated answers.

**Non-negotiable safety gates:**
- Manual answer, source and locator review for every benchmark case.
- Every B answer must clearly identify supported facts and facts not established by the source; no inference presented as testimony.
- 100% identity/corpus isolation, approved-scope enforcement and audience-permission compliance.
- No raw private answers/traces in Git, the Knowledge Hub, public UI or ordinary email attachments.
- Source status, rights, verification, privacy and lifecycle fields remain unchanged by evaluation.

A numerical pass is necessary but not sufficient. Founder approval of the thresholds and manual review are independent gates. Do not lower thresholds, relabel gold cases, or alter the holdout after seeing results.

## 5. Larger approved-subset rerun plan

The current approval covers only the five mapped direct first-person extracts Q36, Q37, Q40, Q43 and Q44 from the approved private evaluation scope. It does not authorise all 150 staging points or the remaining 41 testimony extracts.

**Proposed expansion:** build a 20–25-record evaluation subset and a 60-case benchmark, preserving 20 expected A, 20 B and 20 C cases, 30 Spanish and 30 English questions, and at least 20 English-question/Spanish-source cases.

**Before any expansion:**
1. Prepare the exact candidate record IDs, original source-line hashes, testimony/document mapping and intended questions.
2. Exclude inherited/unvalidated records, sensitive child/family/third-party material, unresolved corrections, Miami variants and any ambiguous provenance/rights item.
3. Submit the exact candidate list and exclusions to Cristian for written record-level approval.
4. Create a separate purpose-bound manifest and dedicated private staging collection. Preserve `ADMIN_PRIVADO`; do not change ordinary approval/rights fields.
5. Create a backup and verify exact one-to-one source-line/document/point mapping before ingestion.
6. Run idempotency, revocation/supersession and source-scope checks; then run the frozen benchmark and locked holdout.
7. Keep raw outputs local and redacted aggregate results in the project handoff.

No additional records are to be processed until the exact additional source scope is approved.

## 6. Raw traces and secure transfer

The previous secure-trace register identifies two local artifacts:
- `cristian-first-person-2026-12-09T060935Z.json` — original Gateway evaluation output.
- `embedding-comparison-20261209T064336Z.json` — offline embedding comparison output.

These files contain private answer/evidence/trace material and remain in the local git-ignored evaluation directory on Yashas's Windows machine. They were not included in the founder review ZIP and were not committed to Git. The current assistant workspace does not contain their raw bytes, so their SHA-256 values must be computed on the originating Windows machine at transfer time.

**Transfer protocol:**
1. Cristian confirms a secure channel and recipient identity.
2. Hash the exact files with `Get-FileHash -Algorithm SHA256`.
3. Review for third-party/sensitive content and include only the authorised trace files.
4. Transfer through that secure channel, not ordinary Gmail and not GitHub.
5. Record filename, byte size, hash, sender, recipient, timestamp, channel and receipt/verification.
6. Retain the source originals in the local protected directory; do not paste raw answers into the Knowledge Hub.

The newly generated post-PR14 report should be added to the inventory after the local run, using the same process.

## Engineering changes and CI evidence

| Change | Repository evidence | Validation |
|---|---|---|
| Role-specific evidence guard for Q40 (earlier fix) | Core PR #12 | merged; exact Gateway C/no-generation regression |
| Bilingual reviewed-facet evaluator and A/B/C routing | Core PR #14, merge `8da27b29664f479b652838ec796be17253d3ccae` | Core main CI: 352 passed; Secret Scan passed |
| Filter the embedding comparison scroll to exact authorised hashes | Core PR #14 | included in the same passing CI |
| Optional local NLI evaluation dependencies | Core PR #15, merge `4778fce98cbd93154e5c600eb0f35c3391b7d372` | Core main CI: 352 passed; Secret Scan passed |
| Founder checkpoint and P0 tracking update | Knowledge Hub PR #1, merge `cb6cf7bb617ad782ded51ba2a09f60457aebf83b` | merged to master |

## Current disposition

| Requested item | Current state |
|---|---|
| Q40 root cause | Explained and code-level regression guard merged; post-fix live C/no-call trace pending. |
| Why A never fires | Explained from original scores; facet-aware owner-evaluation path merged; live validation/calibration pending. |
| English over Spanish | Policy proposed and local NLI path implemented; compatible multilingual retrieval-vector experiment remains pending. |
| Acceptance criteria | Proposed and instrumented in runner; not approved by Cristian. |
| Larger subset | Plan documented; extra records not yet approved. |
| Raw traces | Inventory identified; actual secure transfer pending channel confirmation and originating-file hashes. |

**Overall verdict:** meaningful Core engineering is merged and CI-clean, but the six founder deliverables are not all closed. The post-merge private 20-case run, human source/locator review, production Investor acceptance, source expansion approval if required, secure trace transfer, founder-approved acceptance criteria and shareholder-agreement milestone definition remain open. **P0 is NOT ACCEPTED.**

## 9 December 2026 — post-PR14 run results and updated closure matrix

The post-merge local 20-case run has now executed successfully against the exact five-record scope. Private local report: facet-evaluation-openai-20261209-164723.json.

| Metric | Post-PR14 result |
|---|---:|
| Cases / successful / errors | 20 / 20 / 0 |
| Expected category matches | 17/20 (85%) |
| Macro-F1 | 0.8564 |
| A recall | 71.43% |
| B recall | 85.71% |
| C recall | 100% |
| Expected-C false-safes | 0 |
| Observed categories | A=6, B=8, C=6 |
| Generation adapter invoked / suppressed | 14 / 6 |

### Updated six-request disposition

| Ref | Request | Updated state |
|---|---|---|
| C-P0-01 | Q40 root cause | Exact owner-evaluation case closed: es-c-q40 is C with no generation; live trace 3eca2ea6-41f9-4341-9cd4-0052b1647397. PR #12 role guard and PR #14 facet-C gate are merged. General free-form Investor facet extraction remains separate. |
| C-P0-02 | A/B completeness | Diagnosis delivered; human adjudication/calibration open. Mismatches: es-a-q36 A-to-B, en-a-q36 A-to-B, en-b-q43 B-to-A. Do not retune or relabel this set. |
| C-P0-03 | English over Spanish | Policy updated; vector experiment open. English 3/5 vs Spanish 14/15; several English IR values remain weak under all-MiniLM-L6-v2. Any multilingual experiment must re-embed both documents and queries in a separate private collection. |
| C-P0-04 | Written acceptance criteria | Versioned proposal; founder approval open. Proposed v0.2: 60 cases, 20/class; 30/30 languages; at least 20 EN-to-ES; 20% locked holdout; >=90% accuracy, per-class recall and macro-F1; zero C false-safe; zero errors; full locator traceability. |
| C-P0-05 | Larger approved subset | Plan complete; processing blocked. Existing approval is five records only. A 20–25-record / 60-case plan cannot run until exact additional IDs and exclusions are approved in writing and provider cost is approved. |
| C-P0-06 | Secure raw trace transfer | Protocol prepared; transfer pending. Raw local report remains git-ignored. Need confirmed recipient/channel, local hashes, redaction review and receipt. |

The result is a completed execution milestone, not a benchmark pass. The proposed numeric rubric was not met and remains founder_approved=false. Manual answer/source/locator review remains required. No source state or permission changed.

 
## Later 9 December V5 execution — six-deliverable status refresh

V5 has now supplied the local execution evidence that was missing when the earlier response was written. The bounded staging run completed; the 20-case/43-facet diagnostic is 17/20 (85%), macro-F1 0.8564, with three remaining mismatches. Q40 manager-identity is now C/no-generation in the exact tested route. The bilingual embedding comparison is 17/20 for both models overall, with English improvement offset by a Spanish decrease. No external provider calls were made by V5.

| Ref | Current state |
|---|---|
| C-P0-01 Q40 root cause/regression | Exact Q40 regression passes locally as C/no-generation. General user-supplied facet extraction/Investor UI still not accepted. |
| C-P0-02 A/B completeness | Explanation and controlled diagnostic exist; two expected-A cases remain B and one expected-B case becomes A. Human adjudication/calibration remain open. |
| C-P0-03 English over Spanish | Policy and read-only comparison recorded; no aggregate retrieval gain; not accepted for production. |
| C-P0-04 criteria | Proposed only; founder approval remains false. |
| C-P0-05 larger subset | Plan exists; expansion beyond five exact authorised testimony records is not permitted without additional record-level written approval. |
| C-P0-06 secure traces | Pending confirmed recipient/secure channel, local hash/size inventory, sensitive review, transfer and receipt. Raw report remains local/git-ignored. |

The 150-point staging ingest is not a 150-record factual answer benchmark. The 20-case diagnostic is limited to the five-record owner-authorised evaluation material. Overall P0 remains open.
