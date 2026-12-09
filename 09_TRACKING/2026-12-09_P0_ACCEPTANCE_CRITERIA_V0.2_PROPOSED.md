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