# Cristian's P0 staging-checkpoint reply — 9 December 2026

**Recorded:** 9 December 2026 (Asia/Kolkata)  
**Recorded by:** Yashas Sadananda, Technical Lead  
**Evidence form:** Typed message from Cristian supplied by Yashas in the project coordination conversation. This is a transcription/quotation supplied by the recipient, not an independently exported mailbox record.  
**Classification:** Confidential — founder / authorised project team only

## Founder response

Cristian acknowledged receipt of the P0 handoff and the explicit statement that the initial 9/20 result was not acceptance. He said he is treating the result as a staging checkpoint, not formal P0 acceptance.

He reviewed the per-case A/B/C file and reported:
- Spanish B and C mostly work (8/10).
- A never fires (0/7 across both languages).
- `es-c-q40` invoked generation on an unsupported question; he identified this as the first priority because it violates the pre-generation guarantee.

Cristian requested six follow-up deliverables:
1. Root-cause analysis for `es-c-q40`.
2. Explanation of why complete support does not reach Category A.
3. A decision proposal for English questions over Spanish sources.
4. Written acceptance criteria and minimum score defined before the next run.
5. A plan for a larger approved-subset rerun.
6. Raw traces delivered through a secure channel so he can review them.

He also stated that formal acceptance will follow once the milestone definitions are settled in the shareholder agreement, and that no paid provider spend is authorised without a written estimate first.

## Engineering interpretation and response boundary

- The original 20-case result remains a staging checkpoint: 9/20 expected A/B/C matches (45%), no runner errors. It is not accepted.
- The priority safety defect is the expected-C manager question `es-c-q40`. The source mentions a workplace but does not identify its manager. A location/entity match is not role evidence.
- The current scalar IR decision cannot separate all-supported from partially-supported questions when their score distributions overlap. Preserve the existing MCG thresholds and IR formula while evaluating a facet-aware approach.
- English questions over Spanish testimony need compatible multilingual retrieval vectors and bilingual evidence assessment. A query-only model change must not be mixed with existing vectors. Any vector-model experiment uses a separate isolated collection and keeps the canonical vectors unchanged.
- Acceptance thresholds in the previously sent document are proposals only. They are not founder-approved until Cristian confirms them.
- The current source authorisation remains limited to the five mapped direct first-person testimony records (Q36, Q37, Q40, Q43, Q44), for the approved private evaluation purpose. It does not authorise the remaining testimony records, all 150 staging points, or sensitive/inherited/ambiguous material.
- All source material remains `ADMIN_PRIVADO`. Raw answers and traces must not be committed to Git, copied into general project documentation, or sent as ordinary email attachments. Transfer only through a secure channel agreed with Cristian and record the hashes and transfer receipt.
- Do not initiate paid provider calls until a written cost estimate is provided and Cristian approves the spend. Prefer the local Ollama evaluation path meanwhile.

## Requested closure evidence

| Ref | Deliverable | Closure evidence |
|---|---|---|
| C-P0-01 | `es-c-q40` root cause and regression | Source-backed explanation; Category C; zero generation calls in Gateway test and post-fix live trace. |
| C-P0-02 | A/B completeness explanation | Human-reviewed facet definitions; evaluator validation; calibration/holdout results. |
| C-P0-03 | English-question/Spanish-source policy | Written decision; compatible embedding experiment; bilingual facet scoring; isolated vector collection if needed. |
| C-P0-04 | Acceptance criteria | Frozen, versioned criteria with Cristian's written approval before holdout execution. |
| C-P0-05 | Larger approved-subset plan | Exact source IDs, exclusions, corpus/scope manifest and explicit additional record-level approval before ingest/run. |
| C-P0-06 | Secure raw trace transfer | Confirmed secure channel/recipient, SHA-256 inventory, redaction/rights check, transfer receipt and access-limited storage. |

## Status

This message does not grant broader corpus approval, production consent, public disclosure, permission to clone or transmit voice/likeness, or payment approval. It does not itself constitute P0 acceptance.

Formal P0 acceptance remains open pending technical evidence, human source/locator review and settlement of milestone definitions in the shareholder agreement.
