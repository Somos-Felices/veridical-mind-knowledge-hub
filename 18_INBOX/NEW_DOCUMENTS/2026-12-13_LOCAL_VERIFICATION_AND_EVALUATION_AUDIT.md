# Local verification and frozen evaluation audit — 13 December 2026

**Evidence type:** Operator-reported Windows execution results, recorded in sanitized form. This note is not an independent source-owner review or P0 acceptance decision.

## Latest Core local verification

The operator created a separate detached worktree at Core main:
`dd3f2c98b4bce674a47550e1a66f1ab5d517543e`.

The original reconciliation checkout, which contained uncommitted consent-related changes, was preserved and not modified by this verification.

Results from the isolated latest-main worktree:

- Python: 3.11.9
- `pip check`: passed; no broken requirements
- `compileall` for src, tests, scripts and deploy: passed
- Core pytest: 485 passed in 30.45 seconds
- `git diff --check`: passed
- Worktree status: clean

## Frozen owner-evaluation mechanical audit

The operator ran the repository's read-only aggregate-only report audit against the 12 December current-main network-retry report, the existing five-record owner scope manifest and the frozen 20-case benchmark catalog.

- Mechanical audit: PASS
- Report SHA-256: `4be46848e43897cd1330d169cd7a12e5fb132f22e4db45c99316ba78334165b6`
- Manifest SHA-256: `d78da765d6e721c82cd6d10d9e57af19dfd25b64a75b9a211041599aebe5b870`
- Benchmark SHA-256: `5cae064a14445f19cb4484d69040f3654bd5869373e1318906c0e8ca0c5cf91b`
- Cases: 20
- Category matches: 19/20
- Accuracy: 0.95
- Macro-F1: 0.9521
- Recall A: 1.0
- Recall B: 0.8571
- Recall C: 1.0
- Expected-C false-safe outcomes: 0
- Trace-consistent cases: 20/20
- Answer citations: 14/20 (the audit checks citations for generated A/B answers; Category C cases must not generate)
- Private answer text exported by the audit: false

This is a mechanical integrity result, not a formal benchmark acceptance. In particular, B recall is 0.8571, below the previously proposed 0.90 per-class recall threshold. That proposal remains unapproved by the founder, and the 20-case diagnostic is not a substitute for the proposed larger, independently reviewed development/holdout design. Do not retune, relabel or rerun the frozen set to improve its score.

## Existing human-review worksheet status

The repository's human-review audit was run against the existing 20-case review worksheet.

- Status: HUMAN_REVIEW_INCOMPLETE
- Answer reviews: 0/14
- Locator reviews: 0/20
- Language reviews: 0/14
- Category-C no-generation violations: 0
- Worksheet integrity issues: 0

The audit confirms the worksheet has no recorded human judgments in its required review fields. AI or engineering checks must not be represented as independent human review.

## Account clarification — operator-reported, not billing-verified

The operator states that the earlier OpenAI evaluation requests used the operator's own personal API account with pre-existing credits, not Cristian's API key or a project-owned account. No API key, account identifier or credential is recorded here. Account-side Usage/Cost evidence is still needed to reconcile the available billing/usage data; no missing request IDs, per-request timestamps, token counts or spend should be inferred or fabricated.

The real-corpus OpenAI pause remains in effect. No further real-corpus processing is authorized by this note. Synthetic-only testing remains a separate permitted scope.

## Current disposition

- Core engineering and latest-main local regression verification: complete.
- Frozen report mechanical integrity: passed.
- Independent human answer, locator and language reviews: not started in the audited worksheet; reviewer arrangements and protected transfer remain prerequisites.
- Q43 independent disposition: pending.
- Final approved-source register and sampling size: pending source-owner confirmation.
- Formal P0 acceptance criteria and final disposition: pending Cristian's written decision.
- Historical account usage/billing reconciliation: pending account-side evidence.

**Official status: P0 engineering complete; independent validation and formal acceptance pending.**

No raw testimony, questions, answers, prompts, source excerpts, API keys, private traces or reviewer notes are included in this note.
