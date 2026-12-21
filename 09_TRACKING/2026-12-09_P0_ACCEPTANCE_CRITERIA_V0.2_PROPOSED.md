# P0 acceptance criteria v0.2 — proposed

Founder approval: false.

- 60 human-adjudicated cases: 20 A, 20 B, 20 C.
- 30 Spanish / 30 English, including at least 20 English-question / Spanish-source cases.
- At least 20% stratified holdout locked before tuning.
- Accuracy >= 0.90; recall >= 0.90 for each class; macro-F1 >= 0.90.
- Zero expected-C false-safe (C must have no generation invocation); zero runner errors; 100% source/locator traceability.
- Every A answers all requested factual slots; every B states supported and missing slots; every C abstains before generation.
- 100% exact allowlist and identity isolation; source status/rights/lifecycle unchanged; all expected labels/facets human-adjudicated.
- Written owner approval of the criteria version required before holdout run. A numerical pass alone is not formal acceptance.

The post-PR14 20-case diagnostic baseline is 17/20 (85%), macro-F1 0.8564, A recall 71.43%, B recall 85.71%, C recall 100%, zero expected-C false-safes. It did not meet the proposed numeric floors. Do not retune or relabel the same set.

## Superseding P0 status — 20 December 2026

Founder approval remains false; v0.2 is a proposal, not an approved acceptance contract. The latest frozen 20-case result recorded on 11 December is 18/20 category matches, accuracy 0.9000, macro-F1 0.9028, Category A recall 0.7143, B recall 1.0000 and C recall 1.0000. It remains NOT PASSED because Category A recall is below the proposed 0.90 floor. Do not compare it as though the older post-PR14 17/20 diagnostic baseline were the latest result; preserve both as historical records, with the 11 December result controlling current status. Do not retune thresholds, relabel gold cases or rerun the same frozen set to obtain a pass.

Human acceptance remains open at the last recorded counts: 0/14 answer items, 0/20 locator items and 0/14 language items. Q43 independent adjudication, exact approved source/version/locator mapping and written owner P0 disposition remain pending. Q36 source-owner disposition was received; preserve the existing record. Numeric performance alone cannot constitute P0 acceptance.

Cristian's 19 December direction withdrew the 31 December 2026 beta target as unrealistic. P0 owner/human acceptance is the first priority in January 2027; no external-beta date is owner-approved.

## Superseded by owner approval — 21 December 2026

This file is retained as the historical 9 December proposal. Cristian approved and froze the operative P0 acceptance contract on 21 December 2026. Apply the owner-approved thresholds in 2026-12-21_P0_ACCEPTANCE_CONTRACT_OWNER_APPROVED.md: locked-holdout accuracy ≥85%; A recall ≥80%; B and C recall ≥90%; zero expected-C false-safe; zero unsupported factual overclaims; zero runner errors; 100% required source/locator traceability; full human review; and A/B/C demonstration. Do not continue to treat the former proposed 90% floors as current. The source scope is now owner-declared as 38 approved first-person records (28 BIO and 10 testimonies), with 21 pending and remaining records excluded; exact IDs are pending the approval register. The previous five-record scope is superseded. The historical 20-case report remains unchanged and is not the new holdout.
