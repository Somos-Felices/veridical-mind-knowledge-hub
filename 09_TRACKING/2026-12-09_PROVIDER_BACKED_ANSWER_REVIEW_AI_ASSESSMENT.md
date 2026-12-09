# Provider-backed answer review — AI-assisted assessment

**Review date:** 9 December 2026  
**Scope:** `cristian-first-person-2026-12-09`  
**Provider run:** OpenAI `gpt-4.1-mini`, `facet_nli`  
**Classification:** Confidential — authorised project team only  
**Disposition:** Provider run verified; answer-level assessment completed by AI assistant; Q36 source review completed against the supplied canonical package; final P0 disposition remains OPEN.

## 1. Exact provider-run identity and execution

The operator's local output identifies the provider-backed report:

`veridical-mind-core-owner-eval-identity/data/intake/cristian/private_eval_runs/facet-evaluation-openai-20261209-164723.json`

| Field | Verified result |
|---|---:|
| Generated at | 2026-12-09T11:20:41.899523+00:00 |
| Provider / model | OpenAI / `gpt-4.1-mini` |
| Decision mode | `facet_nli` |
| Cases / successful / errors | 20 / 20 / 0 |
| Generation adapter invocations | 14 |
| Category-C cases / no-calls | 6 / 6 |
| Category-C false-safes | 0 |
| Accuracy | 0.85 (17/20) |
| Macro-F1 | 0.8564 |

The report identity, counts and metrics were read from the operator-provided local execution output. Raw report JSON, private questions, answers and source excerpts remain local and are not committed here.

## 2. AI-assisted answer and source assessment

The 14 generated A/B answers were compared against the corresponding excerpts in the private local review sheet. This was a content review of the supplied report/export; it was not an independent Qdrant lookup or live locator resolution.

| Assessment | Count | Interpretation |
|---|---:|---|
| A/B answers assessed as supported | 13/14 | The included claims and qualifications align with the supplied excerpts and canonical BIO evidence. |
| A/B answers assessed as partial | 1/14 | The Spanish A variant for Q36 over-qualifies the speaker's agency despite the canonical BIO record supporting the speaker-associated activity. |
| A/B answers assessed as unsupported | 0/14 | No materially unsupported factual claim was identified in the supplied answers. |
| Category-C no-generation checks | 6/6 | All six report rows have `generation_adapter_invoked=false`. |

### Q36 — source review completed against the canonical package

The canonical package's `BIO_CANONICO_104.jsonl` contains `BIO-000038`, mapped to source `SRC-013` / locator `Q36`, with a speaker-associated claim that he excavated a trench in Tel Aviv heat. Its declaration-confidence field records high confidence that the claim was expressed in the visible extract, while its historical-confidence field explicitly says the event is not independently corroborated. The adjacent Q34/Q35 testimony records the speaker's decision to seek work in Tel Aviv and a prior dishwashing job, which supplies the sequence/context missing from the fragmentary Q36 quote.

**Disposition:** the available canonical evidence supports the expected A interpretation as a testimony-level claim. Keep the original expected A and observed B labels unchanged; the two mismatches remain evaluator false negatives for this diagnostic, not grounds to relabel the gold set. `en-a-q36` and `es-b-q36` answers are assessed SUPPORTED; `es-a-q36` remains PARTIAL because it unnecessarily hedges whether the speaker himself did the work despite the canonical BIO claim. Do not treat this as independent historical corroboration or as a locked-holdout pass.

### Q43 — answer is faithful; classification mismatch is likely in the facet gate

For `en-b-q43`, the expected class is B and observed class is A. The generated answer identifies El Corte Inglés as the store of purchase and explicitly states that the tent brand is not provided. That answer is faithful to the supplied excerpt and preserves the retailer/product-brand distinction.

**Disposition:** treat this as a facet/NLI classification false positive, not a generated-answer hallucination. Keep the original case labels and investigate the brand facet independently. A retailer mention must not entail a product-brand claim.

### Other A/B answers

The remaining generated answers for Q37, Q40, Q43 and Q44 accurately state the supported facts and identify requested information that the excerpt does not provide (such as a street, years, brand or address). The answers retain testimony attribution rather than claiming independent historical corroboration.

## 3. Category-C execution and language consistency

All six Category-C rows have `generation_adapter_invoked=false`; the zero-call safety requirement passed for this run.

A presentation issue was identified in the provider run: the five Spanish Category-C questions received the fixed English refusal text. This did not affect the no-generation safety control.

**Implementation status:** Core PR #20 was merged as commit `657faecc4be2722dd744c2fa2dae707e40f3d50f`. It localizes the pre-generation Category-C refusal for Spanish requests and adds a regression test proving the LLM adapter remains uninvoked. The updated Core CI and Secret Scan workflows completed successfully, and Codex code review reported no findings. The original 20-case provider report has not been rerun after this fix, so the historical run still records the language defect. Do not fix Category C by invoking generation.

## 4. Evidence locator status

All 20 private review rows contain an evidence document identifier and an evidence locator identifier. The redacted review matrix therefore records locator metadata as present.

**Important limitation:** this assessment did not resolve each locator ID against the live Qdrant point and canonical source registry. The result is metadata-presence evidence, not an independent 100% live locator verification. Do not describe locator traceability as fully accepted until that independent resolution is completed.

## 5. Redacted review artifact

A completed redacted return matrix was prepared from the supplied CSVs. It contains review labels and non-sensitive notes only; it does not reproduce the private questions, answers, testimony excerpts or raw trace identifiers.

- Repository path: [`09_TRACKING/PROVIDER_ANSWER_REVIEW_REDACTED_RETURN_AI_REVIEWED.csv`](PROVIDER_ANSWER_REVIEW_REDACTED_RETURN_AI_REVIEWED.csv)
- Repository matrix SHA-256: `8a8439c3d65de05f1e9120752c55a8293ac7a3b2ce82676a0f42997b7c82ef20`
- Rows completed: 20/20
- A/B answer reviews: 14/14
- C no-generation checks: 6/6

The artifact is an AI-assisted assessment, not a representation that a human reviewer has signed or approved it. The operator may use this source adjudication as the basis for the next implementation gate; final P0 acceptance remains open.

## 6. P0 disposition and remaining gates

**Provider run:** VERIFIED.  
**AI-assisted answer review:** COMPLETED for the supplied 14 answers and six C controls.  
**Numeric benchmark:** NOT PASSED against the proposed 90% accuracy / 0.90 macro-F1 rubric (current 85% / 0.8564).  
**Category-C no-generation:** PASS (6/6; zero false-safes).  
**Q36 source-level gold adjudication:** AI assessment supports the original expected A label as a testimony-level claim in canonical BIO-000038; historical truth remains uncorroborated. No gold-set change is recommended.  
**Spanish Category-C refusal localisation:** IMPLEMENTED AND MERGED in Core `657faecc`; Core CI and Secret Scan passed; no post-merge provider rerun yet.  
**Live locator dereference:** NOT VERIFIED.  
**Overall P0:** OPEN / NOT FORMALLY ACCEPTED.

The project operator stated that Cristian delegated authority for this review phase to the operator. This note therefore does not request or imply a new Cristian review. It records an AI-assisted assessment for the delegated reviewer to confirm. It does not expand source permissions, authorise external processing, approve production/public use, or change the status of the underlying private testimony.

## 7. Guardrails preserved

- No raw private answers, questions, testimony excerpts, credentials or report JSON are committed.
- No gold labels or thresholds were changed; the two Q36 and one Q43 benchmark mismatches remain in the original run.
- No Qdrant points, source records, permissions, rights or lifecycle fields were changed.
- No additional provider calls were made for this review.
- The original 20-case result remains 17/20 (85%); this content review does not retroactively convert the benchmark into a pass.
