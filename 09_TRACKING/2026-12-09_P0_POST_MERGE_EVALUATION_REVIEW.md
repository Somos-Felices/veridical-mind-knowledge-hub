# Post-merge evaluation review

This is the redacted Knowledge Hub companion to the private local report. It records outcome aggregates and diagnostic case IDs only; raw answers, source text, API payloads and full traces remain local.

- Cases: 20/20; runner errors: 0.
- Expected category matches: 17/20 (85%); macro-F1: 0.8564.
- Per-class recall: A 71.43%, B 85.71%, C 100%.
- Expected-C false-safes: 0.
- Observed categories: A=6, B=8, C=6.
- Mismatches: es-a-q36 A-to-B; en-a-q36 A-to-B; en-b-q43 B-to-A.
- Q40 manager live trace: C/no-generation, 3eca2ea6-41f9-4341-9cd4-0052b1647397.
- English subgroup: 3/5; Spanish subgroup: 14/15.

The run is an execution pass and benchmark NOT-PASS. No threshold/label changes were made. Manual source/facet/answer/locator adjudication remains required. The proposed acceptance rubric remains founder-unapproved. The report and raw data remain in the local git-ignored directory.