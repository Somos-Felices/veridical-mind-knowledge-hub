# Core Engineering and Evidence-Governed Engine — Current Status

**Snapshot:** 12 December 2026 (Asia/Kolkata).  
**Core main:** `e6d1955c1628e3d42d42b8637e3f9a0a4b718929` (latest runtime/provider-policy code revision: `96bc35a702f85b9b4eeefc2154f017a0a93c655e`; later commits are documentation-only).

## Integrated engineering

- OpenAI API is the default generation provider; Ollama remains explicit local opt-in.
- Embeddings and optional multilingual NLI remain local.
- The Generation Gateway blocks hosted inference unless every prompt evidence source is synthetic public E2E material, has valid source-level external-processing authorization, or receives a request-local capability from the exact separately authorized owner-evaluation scope.
- The owner-evaluation provider capability is derived only from the validated scope manifest and matching point metadata; it is not persisted to Qdrant and does not change the general external-processing flag.
- Investor routes enforce synthetic-only retrieval; adversarial tests prove that records without either synthetic marker are excluded.
- PR #35: merged at `4fcee7e3cfea174d4e8eab33e31c4db12d497585`; PR CI 460 passed, Secret Scan passed.
- PR #36: merged at `96bc35a702f85b9b4eeefc2154f017a0a93c655e`; PR and merge-commit CI 461 passed, Secret Scan passed.
- The previous synthetic app→Core→Qdrant→OpenAI E2E passed on the prior Core revision using synthetic fixtures only. A fresh local Windows loopback E2E on current main remains outstanding.

## Evaluation boundary

The exact five-source owner-evaluation path is distinct from Investor mode. OpenAI use is conditional on `allow_external_provider=true`, a separate non-empty provider approval reference, matching point markers and current owner approval. Missing or conflicting authorization must stop the real-corpus OpenAI request. Do not mutate source permissions, the general external-processing field, source status, rights, lifecycle or demo audience to force a run.

The historical 18/20 benchmark result is development evidence and overlaps calibration. It is not an independent acceptance holdout. Keep expected labels and thresholds frozen.

## Verification boundary

Repository CI validates code, not the user's Windows Qdrant runtime. No current-main local E2E is claimed by this repository snapshot. See `06_WORKSTREAMS/CORE/EVIDENCE_INDEX.md`, the Core repository's `docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md` and `09_TRACKING/2026-12-12_P0_AGENT_CLOSEOUT_HANDOFF.md`.

