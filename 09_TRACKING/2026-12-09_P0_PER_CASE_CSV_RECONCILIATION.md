# P0 per-case CSV reconciliation — 9 December 2026

**Classification:** Confidential — founder / authorised project team only  
**Purpose:** Correct the generation-invocation field in the redacted per-case CSV previously sent as part of the P0 review package.

## Finding

The original `11_PER_CASE_A_B_C_CLASSIFICATIONS_2026-12-09.csv` marked `generation_invoked=No` for nine of the ten cases whose observed category was B. This conflicts with the original live Gateway runner output in the 9/20 diagnostic transcript: each of those ten observed-B cases recorded `generation_adapter_invoked=True`.

This is not a change to the benchmark outcome or a claim that all ten B responses were unsafe. Under the current Gateway contract:
- A invokes generation.
- B invokes generation with epistemic qualification.
- C suppresses generation.

Therefore, a B outcome is expected to invoke generation. The unsafe condition in this evaluation is specifically an expected-C case that was observed B and invoked generation.

## Corrected counts from the original 20-case live Gateway table

| Measure | Count |
|---|---:|
| Cases | 20 |
| Expected category matches | 9/20 (45%) |
| Observed A | 0 |
| Observed B | 10 |
| Observed C | 10 |
| Generation adapter invoked | 10 |
| Expected-C false-safe outcomes | 1 |

The single expected-C false-safe is `es-c-q40`: expected C, observed B, generation invoked. The other nine B results are generation-allowed B outcomes, although the expected-A cases remain category mismatches and require complete-support assessment.

## Corrected attachment

A corrected redacted CSV has been generated as:

`11_PER_CASE_A_B_C_CLASSIFICATIONS_2026-12-09_CORRECTED.csv`

It:
- sets `generation_invoked=Yes` for every observed A/B case and `No` for observed C;
- adds `expected_c_false_safe` to distinguish the unsafe expected-C routing defect from normal B generation;
- preserves all original case IDs, expected categories, observed categories and 9/20 category-match outcomes;
- contains no raw questions, answers, source excerpts, credentials or private traces.

Do not reuse the original CSV with the incorrect invocation column. Use the corrected derivative for any further founder review.

## Effect on the engineering plan

This reconciliation does not change:
- the 9/20 (45%) original category-match result;
- the Q40 role-evidence root cause;
- the PR #12 role-specific regression guard;
- the PR #14 facet-aware C-before-generation control;
- the source authorisation scope or any source-governance field.

The updated post-PR14 local evaluation is still required to prove that `es-c-q40` now returns C with `generation_adapter_invoked=False`.
