# P0 local execution handoff — 12 December 2026

The Core repository now contains a copy/paste local Windows agent prompt:

`docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md`

It directs the local Codex agent to:
- reconcile a clean current-main Core worktree without disturbing dirty checkouts;
- locate existing ignored Core/Investor environment files without printing secrets;
- run the current-main synthetic OpenAI app→Core→loopback-Qdrant E2E;
- run local dependency, compile, pytest and Investor checks;
- perform the real-corpus owner-evaluation OpenAI run only if the existing exact manifest and every selected point already prove the separate approval;
- audit the existing report read-only and return sanitized aggregate evidence only.

This handoff does not authorize modifying scope or source permissions. Investor routes remain synthetic-only. Do not upload raw testimony, answers, evaluation JSON, .env files or reviewer worksheets.

## Expected local return

Core/Investor SHAs; Python/Node/Qdrant health; test outcomes; synthetic E2E pass/fail, run ID, created/deleted collection counts and unchanged production count; owner-scope authorization booleans; report integrity; sanitized aggregate category results; exact remaining blockers. The report itself stays in a git-ignored local folder.

## Formal P0 remaining

Q36 source-owner adjudication; independent human answer/source/locator review; separately authorized independent development and holdout set; reviewer designation/confidentiality/secure channel/actual quote/written spend approval; written milestone definitions; Cristian's final disposition.
