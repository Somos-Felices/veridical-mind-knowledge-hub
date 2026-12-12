# Decision — OpenAI generation default with source-scoped authorization

**Recorded:** 12 December 2026 (Asia/Kolkata)  
**Decision owner:** Yashas Sadananda, Technical Lead  
**Related founder direction:** `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_PROVIDER_DIRECTION_UPDATE.md` (provider choice may be selected for the approved P0 evaluation scope).  
**Status:** Implemented in Core main; operational local verification still pending.

## Decision

Use the OpenAI API as the default model-generation provider for Veridical Mind Core. Do not default to local Llama/Ollama generation. Ollama remains an explicit opt-in only. Embeddings and optional multilingual NLI remain local.

## Implementation

- PR #35 merged to Core main as `4fcee7e3cfea174d4e8eab33e31c4db12d497585`.
- PR #36 merged to Core main as `96bc35a702f85b9b4eeefc2154f017a0a93c655e`.
- PR #35 PR CI: 460 tests passed; Secret Scan passed.
- PR #36 PR CI: 461 tests passed; Secret Scan passed.
- Core main at time of this record: `e6d1955c1628e3d42d42b8637e3f9a0a4b718929`; the runtime/provider-policy changes are in `96bc35a702f85b9b4eeefc2154f017a0a93c655e`, and later commits update only the agent handoff/setup documents.
- The PR-head and merge-commit Core CI both passed 461 tests; merge-commit Secret Scan passed.
- The Core README, setup/environment docs, provider tests and owner-evaluation documentation were updated.

## Data-processing boundary

Provider selection is not source permission. Before an OpenAI request, the Gateway checks every source in the model prompt. Explicit synthetic public E2E fixture data may be sent for the synthetic integration test. Other sources require explicit processing authorization. The separate owner-evaluation route may receive a request-local provider capability only after the exact scope manifest and each point's purpose-bound authorization/reference match. That capability is not persisted and does not change the general external-processing flag.

The exact local scope manifest remains authoritative for real-corpus owner evaluation. If it is not already set to `allow_external_provider=true` with a non-empty matching provider approval reference, or if the latest owner direction conflicts, the agent must not send real testimony to OpenAI. No local source flags, permissions, rights, lifecycle or scope manifest may be changed to force a pass.

Investor routes remain synthetic-only. This decision does not grant production use, an Investor audience, voice/likeness provider permission, permission to process all 150 staged records, or approval for a new development set.

## Remaining evidence

A fresh Windows local synthetic OpenAI E2E run is still required on the current main SHA. The prior successful run used synthetic fixtures on an earlier revision. The historic 18/20 real-corpus evaluation result overlaps calibration and is not an independent acceptance holdout. Q36 adjudication, independent human answer/locator review, reviewer/cost/secure-channel arrangements and formal milestone acceptance remain open.

## Provenance

This record captures the technical lead's provider decision and the already-recorded relayed founder provider direction. It does not add or infer any new source-level consent or rights.
