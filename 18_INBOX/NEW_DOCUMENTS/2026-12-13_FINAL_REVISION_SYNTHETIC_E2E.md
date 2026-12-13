# Final-revision synthetic Investor/Core E2E — 13 December 2026

**Evidence type:** Operator-provided PowerShell output from the repository-owned synthetic E2E launcher. This verifies only the synthetic fixture path; it is not real-corpus validation or formal P0 acceptance.

## Environment and preflight

- Core checkout: isolated worktree at `dd3f2c98b4bce674a47550e1a66f1ab5d517543e`.
- Python: 3.11.9.
- Node.js: 26.13.0.
- Dedicated E2E dependency installation: lockfile requirements already satisfied.
- `pip check`: passed.
- E2E runner compilation: passed.
- Qdrant target: loopback `http://127.0.0.1:6333`.
- OpenAI credentials were configured for the isolated synthetic-only test; credential values were not displayed.
- No real-corpus records, participant testimony, or private evaluation answers were used in this E2E.

## Executed scenario and results

- Two uniquely named isolated Qdrant collections were created: one empty public collection and one synthetic-evidence Investor collection.
- Two approved synthetic sources were ingested, alongside test-local adversarial unlabelled/unapproved records.
- Isolated Core started on loopback port 64785 and became ready with HTTP 200; embedding dimension was 384.
- Invalid Core bearer authentication was rejected.
- Investor app connected only to the isolated Core process.
- Cross-corpus sentinels for both test identities retrieved no opposite-corpus evidence and suppressed generation.
- Invalid-metadata sentinels were refused and excluded from source attribution.
- Both synthetic identities received HTTP 200 sourced answers using only their expected corpus; generation was invoked for these two synthetic answers.
- Investor logout revoked the session.
- Exact corpus/document source revocation removed only the owned synthetic record.
- Both collections created by the run were cleaned up.
- Production `veridical_udv` point count was unchanged.
- Final launcher result: `SYNTHETIC_INVESTOR_E2E=PASS`.

## Disposition

The final-revision application → Core → isolated Qdrant → OpenAI synthetic-fixture workflow passed, including authentication, corpus isolation, metadata rejection, logout, revocation and cleanup checks.

This does not authorize or test real-corpus OpenAI processing, change source permissions, or establish participant consent. The real-corpus provider pause remains in force. Independent human answer/locator/language review, Q43 disposition, final approved-source register, reviewer arrangements, formal acceptance criteria and Cristian's final P0 disposition remain outstanding.

**Updated status: Local Core regression verification passed (485 tests); frozen evaluation mechanical audit passed; final-revision synthetic Investor/Core E2E passed. P0 engineering evidence is complete within these tested scopes. Independent validation and formal acceptance remain pending.**

No credentials, raw testimony, private answers, prompts, or participant media are included in this note.
