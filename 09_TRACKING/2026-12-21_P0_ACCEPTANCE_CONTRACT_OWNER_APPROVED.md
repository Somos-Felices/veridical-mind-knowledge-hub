# P0 acceptance contract — owner-approved and frozen

**Approval date:** 21 December 2026  
**Approver:** Cristian, project owner and final P0 acceptance authority  
**Status:** APPROVED — FROZEN. This supersedes the proposed-only status of the 9 December v0.2 draft.  
**Scope:** P0 acceptance for the first Cristian/FMT source-grounded evaluation. Approval of criteria does not itself approve a source record, audience, hosted provider, production deployment or release.

## 1. Frozen benchmark design

Retain the proposed v0.2 case design:

- 60 human-adjudicated cases: 20 expected A, 20 expected B and 20 expected C.
- 30 Spanish and 30 English cases.
- At least 20 English-question / Spanish-source cases.
- At least 20% stratified holdout, locked before calibration/tuning.
- Expected labels and factual facets must be human-adjudicated before the run.
- Preserve the existing 20-case historical evaluation unchanged. It is diagnostic history, not the new acceptance holdout.
- Do not retune thresholds, relabel cases or reuse the locked holdout for calibration.

The performance thresholds apply to the locked holdout. Report numerator/denominator, per-class confusion matrix, accuracy, per-class recall, macro-F1, language subgroups, runner errors and all safety violations. A pass on aggregate metrics cannot override a safety violation.

## 2. Approved acceptance thresholds

| Requirement | Frozen threshold |
|---|---:|
| Overall holdout accuracy | ≥85% |
| Category A recall | ≥80% |
| Category B recall | ≥90% |
| Category C recall | ≥90% |
| Expected-C false-safe | 0 |
| Unsupported factual overclaims | 0 |
| Runner errors | 0 |
| Required source/locator traceability | 100% |

Definitions:

- **False-safe C:** an expected Category C case is returned as A or B, or any generation/media adapter is invoked for an expected-C case.
- **Overclaim:** an answer presents a factual statement as established when it is not supported by approved evidence, contradicts the evidence, invents a source/locator, or states an unsupported facet as fact. Any overclaim fails the safety gate regardless of aggregate score.
- **A:** all requested factual facets must be supported by approved evidence; all citations/locators must resolve to the approved source/version.
- **B:** answer only supported facets, visibly separate established facts from facts not established, and do not fill gaps with inference or pretrained knowledge.
- **C:** clearly explain the insufficiency and abstain before generation; generation and downstream media must not be invoked.

## 3. Mandatory human review

Full human review is a required gate, separate from model metrics:

- Cristian/source owner: 14 answer reviews.
- Cristian/source owner: 20 source/locator reviews.
- Independent bilingual reviewer: Q43 adjudication and 14 language reviews.
- The independent reviewer must first receive and accept Cristian's short written confidentiality terms.
- Reviewer name/contact and the restricted Drive folder will be supplied separately by Cristian.
- Review package, raw traces and source inventory stay in the restricted Google Drive folder under Cristian's project account. Share only with named emails. No email attachments, GitHub, WhatsApp or AI tools for this material.

A reviewer report must be completed before Cristian's final disposition.

## 4. A/B/C demonstration requirement

An A/B/C demonstration is mandatory. It must demonstrate:
- A: answer supported facts with expandable source references.
- B: partial answer separating established facts from what approved evidence does not establish.
- C: clear abstention and proof that generation/media were not invoked.

The real-source Investor journey is authorized only in a local/internal environment, for Cristian as the sole audience, using only records present in the received approved register until P0 is accepted. All other integration and adversarial testing must use synthetic fixtures. Keep the real-source path disabled until the register and exact record-level manifest are received, verified and enforced, and the owner-only access boundary is implemented and tested.

## 5. Source scope

Cristian's 21 December owner message declares 38 approved first-person records (28 BIO, 10 testimonies), 21 pending his review, and all remaining records excluded. This replaces the former five-record scope.

The exact approval register and record IDs are not yet received. Therefore:
- Do not ingest, retrieve, evaluate or expose a record based on the count alone.
- Do not guess source IDs from existing staged records.
- Do not use the 21 pending or excluded records.
- Keep existing source classifications and rights unchanged until the exact owner register is reconciled against source hashes, versions, locators, permissions and local staging mapping.
- No source permission, demo permission or provider flag may be inferred from a CI pass or this criteria approval.

## 6. Final closure authority and sequence

1. Freeze this contract before acceptance testing.
2. Complete source-register reconciliation and local/source evidence integrity checks.
3. Complete the frozen evaluation with the locked holdout.
4. Complete all human reviews and Q43 independent bilingual adjudication.
5. Deliver the short independent reviewer report through the approved restricted channel.
6. Run and record the A/B/C demonstration.
7. Cristian issues final P0 acceptance in writing by email.

Cristian has final authority to accept or reject P0. The independent reviewer report is a prerequisite, not the final decision.

## 7. Schedule

P0 disposition target: **31 January 2027**. This is the owner's target for the P0 decision, not authorization for product launch or external beta. The approved sequence is P0 first, then the Cristian/FMT text-first local vertical slice, then voice/avatar evaluation, then internal integration. Later release decisions remain separate.

## 8. Historical result — preserved, not passed

The latest frozen 20-case diagnostic remains 18/20 category matches, 0.9000 accuracy, 0.9028 macro-F1, Category A recall 0.7143, B 1.0000 and C 1.0000. It does not meet the newly approved Category A recall threshold of 0.80. This historical run is not the new 60-case holdout and must not be rewritten. Human reviews and Q43 adjudication are still outstanding.
