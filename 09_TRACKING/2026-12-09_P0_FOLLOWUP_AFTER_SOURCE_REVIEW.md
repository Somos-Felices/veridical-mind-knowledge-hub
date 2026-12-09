# P0 follow-up after source-package review

**Date:** 9 December 2026  
**Scope:** KittyKills PRECERT / delegated owner-evaluation review phase  
**Classification:** Confidential — authorised project team only  
**Disposition:** Review artifacts updated; Spanish Category-C fix merged; overall P0 remains OPEN / NOT FORMALLY ACCEPTED.

## 1. Work completed in this follow-up

- Inspected the supplied V5 operator kit and embedded canonical package, including the BIO and preserved-testimony records relevant to Q36.
- Completed the redacted provider-answer assessment for all 20 cases: 13/14 generated A/B answers supported, 1/14 partial, 0 unsupported; all 6/6 Category-C rows record no generation call.
- Adjudicated Q36 from canonical BIO-000038 and the surrounding Q34/Q35 sequence. The expected A interpretation is supported as a testimony-level claim. The underlying historical event is not independently corroborated. Original benchmark labels were preserved.
- Retained Q43 as a facet/NLI classification false positive: the source supports the retailer purchase; it does not name a tent manufacturer/brand. Original labels were preserved.
- Merged Core PR #20 as `657faecc4be2722dd744c2fa2dae707e40f3d50f`. It localizes the fixed Category-C abstention for Spanish requests, preserves the existing positional `stage_sink` contract in `QueryService.handle`, and adds a no-generation regression test. Core CI and Secret Scan completed successfully on the merged commit; Codex code review reported no findings.
- Merged Knowledge Hub PR #9 as `d30431888a468b8bb02656ab032faa3db6ecce20`, including this redacted answer-review evidence and the corrected matrix checksum.

## 2. Verified diagnostic result — unchanged

| Metric | Result |
|---|---:|
| Cases / successful / errors | 20 / 20 / 0 |
| Accuracy | 17/20 = 85% |
| Macro-F1 | 0.8564 |
| Category-C no-generation | 6/6 |
| Category-C false-safes | 0 |
| Answer review | 13/14 supported; 1/14 partial; 0 unsupported |

The original 20-case report still has three classification mismatches: two expected-A Q36 cases observed as B, and one expected-B Q43 case observed as A. The source review does not retroactively change the classification result. The proposed 90% accuracy / 0.90 macro-F1 target has not been met.

## 3. Remaining P0 closure gates

1. **Live locator verification:** every evidence document/locator pair must be resolved against the live Qdrant point and canonical source registry. The current CSV proves locator-ID presence, not live dereference. The Knowledge Hub did not connect to the operator's local Qdrant instance.
2. **Classifier calibration and holdout:** investigate the two Q36 false negatives and Q43 false positive without editing the existing gold labels or thresholds. Then run a separately versioned, human-adjudicated development set and locked holdout. The previously proposed design is 60 cases (20 A / 20 B / 20 C), 30 Spanish / 30 English, at least 20 English-question / Spanish-source cases, at least 20% locked stratified holdout, accuracy >=90%, per-class recall >=90%, macro-F1 >=0.90, zero expected-C false-safes, zero runner errors, and 100% source/locator traceability. These criteria remain proposed until explicitly adopted in the project record.
3. **Source scope:** the current permission boundary covers only the five selected direct first-person testimony sources. No additional records may be included without a separately documented scope and permission decision.
4. **Real-source revocation:** only a synthetic in-memory revocation test passed. A real-source lifecycle test has not been run; design it as an isolated test and do not mutate canonical staging or production points.
5. **Investor positive path:** only the negative audience-control path was tested. A positive authenticated real-corpus Investor/browser journey remains untested. The staging identity intentionally has no demo permission and is not registered for Investor routing; do not enable it merely to close a checklist.
6. **Secure trace transfer:** raw traces remain local/git-ignored. The approved recipient, secure channel, redaction, transfer, and receipt/hash verification have not been completed. Do not put raw traces in Git, the Knowledge Hub, or ordinary email.
7. **Formal P0 disposition:** this evidence update is not formal acceptance. Record the authorised operator's final accept / accept-with-residual-items / not-accepted decision after the applicable gates above are closed or explicitly retained as residual risks.

## 4. Guardrails

- No source testimony excerpts, raw questions/answers, raw traces, provider report JSON, credentials, or local environment files are committed.
- No source permissions or public/Investor permissions were expanded.
- No Qdrant canonical records, staging points, or lifecycle state were modified in this follow-up.
- No new provider run was made; the 20-case diagnostic remains the original 17/20 result.
- No Watal or other unverified reviewer identity is part of this review record.

**Overall P0: OPEN / NOT FORMALLY ACCEPTED.**
