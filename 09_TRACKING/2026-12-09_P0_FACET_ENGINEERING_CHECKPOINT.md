# P0 facet-aware engineering checkpoint — 9 December 2026

**Recorded:** 9 December 2026 (Asia/Kolkata)  
**Owner:** Yashas Sadananda  
**Classification:** Confidential — founder / authorised project team only  
**Milestone:** P0 real-corpus A/B/C acceptance

## Founder checkpoint response

Cristian's 9 Dec reply is recorded in `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_P0_STAGING_CHECKPOINT_REPLY.md`. He explicitly treats the original 9/20 benchmark as a staging checkpoint, not acceptance; prioritises `es-c-q40` because generation was invoked for an unsupported manager question; requests root cause, A-category explanation, English-question/Spanish-source proposal, frozen acceptance criteria, larger approved-subset plan and secure raw-trace transfer; and states no paid provider spend without a written estimate. Formal acceptance is linked to milestone definitions in the shareholder agreement.

## Core engineering delivered

Repository: `Somos-Felices/veridical-mind-core`

### PR #14 — merged

- PR: https://github.com/Somos-Felices/veridical-mind-core/pull/14
- Merge commit: `8da27b29664f479b652838ec796be17253d3ccae`
- Feature branch: `feat/p0-facet-evidence-routing`
- Main CI: **352 passed in 6.22s**; dependency, compile and whitespace checks passed.
- Secret Scan: **success**.

The change adds an opt-in facet-aware evidence decision path for the private owner evaluation:
- A = every reviewed requested fact is supported by retrieved documentary evidence.
- B = at least one fact is supported and at least one requested fact is missing or uncertain; generation receives an explicit qualified prompt listing supported and not-established facets.
- C = no requested fact is supported; the Gateway refuses before invoking generation.
- If facets are provided without a configured evaluator, routing fails closed to C.
- Evidence scoring uses the existing local multilingual NLI adapter. Candidate entailment floor (0.80) and margin floor (0.15) are experimental parameters, not calibrated or founder-approved acceptance thresholds.
- The owner-evaluation runner accepts a local-only facet JSONL and reports confusion matrix, accuracy, per-category precision/recall/F1, macro-F1, language-separated metrics, Category-C false-safes, per-case generation invocation and evidence/locator traceability.
- The read-only embedding comparison now filters the second Qdrant scroll by exact corpus ID and allowlisted source-line hashes, addressing the P1 review finding from Core PR #13.
- No MCG threshold, IR formula, canonical vector, Qdrant payload, source status, rights, permissions or access classification was changed.

**Scope boundary:** reviewed facets are only passed by the private owner-evaluation runner. This PR does not automatically decompose arbitrary free-form Investor UI queries into facets, and does not claim the standard Investor API has been made generally facet-aware. Legacy requests without reviewed facets retain their existing MCG/lexical path. The P2 review concern about generic free-form completeness therefore remains a distinct follow-up, not a solved claim.

### PR #15 — merged

- PR: https://github.com/Somos-Felices/veridical-mind-core/pull/15
- Merge commit: `4778fce98cbd93154e5c600eb0f35c3391b7d372`
- Adds an optional pinned `nli-evaluation` extra in `pyproject.toml` for the local model stack: PyTorch 2.14.1, Transformers 5.17.0 and SentencePiece 0.2.1.
- Documents CPU-only Windows installation in `docs/SETUP.md`.
- These dependencies remain outside the default Core runtime / production dependency lock.
- PR CI: 352 passed; Secret Scan success.

## Private evaluation input

A 20-case, 43-facet JSONL mapping was prepared locally from `09_TRACKING/OWNER_EVAL_FACET_MATRIX_2026-12-09.md`. It is not committed to Git because it contains private fact projections derived from the owner-approved material. Keep it under the git-ignored local private evaluation directory.

The existing Windows owner-evaluation worktree, Qdrant collection, five-point scope manifest, source-line hashes, backup and purpose-bound marker must be reused. Do not reinstall or reapply the Qdrant marker. The original five approved direct first-person records remain the entire permitted source scope.

## Remaining local execution

The next execution is a **local-only Ollama** run through `scripts/run_owner_evaluation.py --facets`, using the 20-case benchmark, the 43 reviewed facets and the five already-authorised points. The run should:
- download the public NLI model weights only with the explicit CLI flag, with local inference thereafter;
- use local Ollama for generation and make no paid-provider calls;
- keep raw answers and detailed traces only under the git-ignored private evaluation directory;
- print redacted routing and aggregate metric diagnostics only;
- stop or fail closed on scope, model, Qdrant or provider readiness problems.

The runner's candidate benchmark rubric is 90% accuracy, 90% recall for each A/B/C class, macro-F1 >=0.90 and zero expected-C false-safes. This rubric is still marked `founder_approved=false`; it is not formal acceptance criteria until Cristian confirms it. A metrics pass still requires manual answer and locator review.

## Open P0 gates — not represented as complete

| Gate | Current state | Required evidence / owner |
|---|---|---|
| Post-PR14 five-source 20-case facet run | NOT RUN in Windows environment yet | Yashas: run local Ollama/NLI command; retain private report. |
| Candidate NLI calibration / threshold freeze | OPEN | Calibration analysis followed by Cristian's approval before final holdout. |
| Arbitrary free-form query facet extraction / production Investor use | OPEN / OUT OF SCOPE OF PR #14 | Separate design, privacy/performance review, tests and browser integration. |
| Real-corpus authenticated Investor positive browser journey | OPEN | Yashas: run with approved real scope and capture redacted evidence. |
| Full real-source ingestion/idempotency/ablation/revocation/bilingualism/audience/correction battery | OPEN / PARTIAL | Complete against the approved records with auditable outputs. |
| Larger 20–25-record / 60-case benchmark | NOT AUTHORISED | Cristian must approve exact additional record IDs and exclusions before processing. |
| Raw Gateway / embedding traces | LOCAL ONLY | Yashas and Cristian: confirm secure channel/recipient, inventory hashes, then record transfer receipt. No ordinary Gmail attachments. |
| Manual answer/source/locator review | OPEN | Cristian reviews all per-case output and locators via the agreed secure channel. |
| Acceptance criteria | PROPOSED, NOT APPROVED | Cristian confirms or amends and locks thresholds before holdout. |
| Formal milestone / shareholder agreement | OPEN | Cristian/counsel settle definitions and required legal documents, then record formal disposition. |
| Paid provider spend | BLOCKED pending estimate | No paid calls until written estimate is sent and Cristian explicitly approves. |

## Current verdict

The A/B/C facet evaluation capability and its optional local NLI dependencies are now merged into Core main and CI/Secret Scan are green. This is meaningful engineering completion, not P0 acceptance. The next substantive evidence is the post-merge local 20-case owner evaluation, then manual review and the still-open Investor/governance/formal acceptance gates.

**P0 remains NOT ACCEPTED. No 100% completion claim is authorised by the current evidence.**

## 9 December 2026 — superseding post-merge execution update

The previously planned Windows post-PR14 run is now complete using explicit OpenAI generation and local CPU NLI. Private local report: facet-evaluation-openai-20261209-164723.json.

Result: 20/20 successful cases, zero runner errors, 17/20 expected-category matches (85%), macro-F1 0.8564, expected-C false-safes 0, observed A=6/B=8/C=6. Q40 manager query is now C with no generation invocation (trace 3eca2ea6-41f9-4341-9cd4-0052b1647397). The benchmark does not meet the proposed 90% rubric, which remains not founder-approved.

Three mismatches require human review: es-a-q36 A-to-B; en-a-q36 A-to-B; en-b-q43 B-to-A. Do not retune or relabel this same 20-case set.

English subgroup scored 3/5 (60%) versus Spanish 14/15 (93.33%); an isolated multilingual document+query vector experiment remains open. Additional source records require exact written owner approval; raw traces require a confirmed secure recipient/channel and transfer receipt. This supersedes the earlier 'not yet run' status only for the five-source 20-case evaluation.