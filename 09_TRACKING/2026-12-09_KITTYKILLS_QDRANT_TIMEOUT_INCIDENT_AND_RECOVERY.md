# KittyKills PRECERT V5 local Qdrant timeout — incident and recovery

**Date:** 9 December 2026  
**Local run:** Windows PowerShell V5, Core main initially checked out at `958f5d9dba5c16bf19f72f85506a20278d7eaa92`.

## Observed evidence

The console establishes that:
- the PRECERT package outer ZIP and manifest checks passed;
- 104 BIO records, 46 testimony extracts, 15 corrections, six Miami variants and five audit ZIPs were mapped/validated;
- Python 3.11.9 and dependencies were available;
- offline local NLI loaded and the local bilingual embedding comparison completed;
- the subsequent local Qdrant apply path returned `ResponseHandlingException: timed out`.

The previous runner did not emit per-operation stage markers in the apply path. Therefore the console does not show whether the timed-out operation was a collection existence/count request, collection creation, scroll, or point upsert. It also does not prove whether the staging collection was partially written. No claim is made that zero Qdrant writes occurred.

## Code recovery

Core PR #19 merged as `9f75caf9efc726aea9a2abd8c5e18864a88391f3`. PR CI passed **366 tests** and Secret Scan succeeded.

The loader installs `scripts/_kittykills_qdrant_resilience.py` before the 96 KB PRECERT runner payload imports QdrantClient. The shim:
- sets the local client request timeout to 180 seconds;
- retries transient response/connection/timeout failures up to three times on repeat-safe reads and deterministic upserts;
- batches upserts into at most 16 points per request;
- reduces scroll request pages to 32 points;
- checks whether collection creation completed server-side when its response times out;
- logs operation success/retry attempts and elapsed time.

It does not change the pinned staging collection name, source/corpus hashes, stable point IDs, fingerprint checks, source approval/access/rights/lifecycle, public/demo permissions, or loopback-only network restrictions.

## Partial-write handling and next run

The first-run state in Qdrant is unknown. Re-running is designed to reconcile the state:
- existing point IDs must belong to this PRECERT batch and collection;
- existing source fingerprints must match current package-derived fingerprints;
- matching points are retained;
- only missing deterministic points are upserted;
- unexpected or conflicting points cause a refusal.

The existing V5 PowerShell wrapper fetches Core `main` and updates its dedicated clean worktree, so the same extracted V5 kit/command can be run again. No corpus ZIP changes or re-extraction are needed.

## Provider/model clarification

This package runner is a staging ingestion and architecture acceptance battery, not an actual generative avatar conversation. It uses local FastEmbed embeddings, local multilingual Transformers NLI inference, and an in-process recording adapter to verify the pre-generation A/B/C decision path. The adapter is not OpenAI, Ollama, or any LLM endpoint.

Cristian's explicit instruction says any external API call with this data requires his approval, with zero exceptions. The configured OpenAI key is not used and does not override that instruction. No external generation call is made by the runner.

Local execution remains open until the full private acceptance report proves ingestion, idempotency, ablation, audience control, synthetic revocation, bilingual gate behavior and unchanged Core/Investor collection counts.
