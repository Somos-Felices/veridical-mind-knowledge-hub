# Internal engineering update — Core P0 and OpenAI provider

**Date:** 12 December 2026 (Asia/Kolkata)  
**Type:** Internal engineering status summary. This is not a founder communication, source-owner permission, acceptance report or live runtime result.

## Current Core revision

Core main: `96bc35a702f85b9b4eeefc2154f017a0a93c655e` at the time this note was written.

- PR #35 makes OpenAI API the default model-generation provider. Ollama is an explicit local opt-in; embeddings and optional multilingual NLI remain local. PR and merge-commit Core CI passed 460 tests; Secret Scan passed.
- PR #36 allows the exact separately provider-authorized owner-evaluation scope to receive a request-local, non-persisted external-generation capability. It does not modify Qdrant source records or the general external-provider flag. PR and merge-commit Core CI passed 461 tests; Secret Scan passed.
- Investor routes enforce synthetic-only retrieval with both `source_type=synthetic_e2e_test` and `metadata.sensitivity_level=synthetic_public`. Adversarial tests cover either marker missing.

## Remaining local action

A fresh synthetic OpenAI Investor/Core application-to-Core-to-loopback-Qdrant E2E run is still required on current main from the Windows environment. The previous successful synthetic run was on an earlier revision. The Core repository now provides `docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md`, containing the copy/paste Codex execution prompt.

## Real-corpus boundary

OpenAI is the default provider, not blanket consent to transfer private evidence. Real-corpus owner evaluation may use OpenAI only when the exact existing owner-evaluation scope manifest and all selected point markers already demonstrate the separate provider authorization. No one may edit source permissions, the manifest, the provider reference, or general external-processing flags to force a pass.

Investor routes remain synthetic-only; do not run real-corpus data through Investor mode. The previous 18/20 owner-evaluation result overlaps calibration and is development evidence, not an independent acceptance holdout.

## P0 acceptance remaining

Q36 source-owner adjudication; report integrity and human answer/source/locator review; independent reviewer designation/confidentiality/secure channel/quote/written spend approval; separately approved independent development and holdout sets; written milestone definitions; Cristian's formal P0 disposition.

No raw testimony, answer text, credentials, evaluation JSON or reviewer worksheet is included here.
