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

## Qdrant snapshot compatibility and safe restore plan — 20 December 2026

Official Qdrant documentation reviewed for this incident:

- [Collection snapshots](https://qdrant.tech/documentation/operations/snapshots/) are collection-specific archives containing collection configuration, points, payloads and pre-built indexes. Collection aliases are not included and must be recorded/recreated separately.
- Snapshots are version-bound: a snapshot from one cluster can be restored only to the same minor version (target patch version equal to or newer than the source) or the next minor version. The exact source and target Qdrant versions therefore need to be known before another restore attempt.
- In a distributed deployment, snapshots are node-local; every node holding collection shards needs its own snapshot.
- The restore API can overwrite existing collection data. The isolated recovery test must use a fresh isolated Qdrant instance and a new target collection name that does not exist; never point a test restore at either source/development collection.
- The restore API supports an optional SHA-256 checksum parameter. The earlier local file hash comparison is useful integrity evidence, but it did not prove the archive was structurally readable or recoverable.

The recorded WAL deserialization error is not enough to identify the root cause. A source/target version mismatch is one hypothesis to rule out, not a diagnosis. Other causes cannot be distinguished without the exact source image digest/version, target image digest/version, snapshot artifacts and complete restore/startup logs.

### Required evidence before another restore

1. Preserve the original snapshot files read-only; record exact file names, byte sizes and SHA-256 values. Do not modify, repackage, extract-and-rebuild or delete them.
2. Record the running source Qdrant server version and container image digest. Capture the intended restore image digest and confirm the snapshot compatibility rule above.
3. Collect the complete restore response, target Qdrant startup logs and WAL deserialization stack/error context. Redact credentials and never paste payload/source text.
4. Create a fresh isolated single-node Qdrant instance with a new volume and no mounted source storage directory. Restore to a new, absent collection name, with the version pinned to a documented supported target.
5. Verify the collection status, vector configuration/dimension, aggregate point count and a bounded synthetic/metadata-only read. Do not dump payloads or source text.
6. Record the exact restore result, elapsed time, checksums, source/target image digests and any limitations. A failed attempt leaves recovery unverified; do not proceed with production ingestion.
7. Separately approve encrypted off-host backup storage, access policy, retention, restore ownership and RPO/RTO targets. No private snapshots may be copied to personal cloud storage.

This is a controlled next-step plan, not evidence that recovery has succeeded. The existing failure remains open.

## Final Core operator and release references — 20 December 2026

Core PR #75 merged at ea8ba2dc41a7c7ee7615f200691d2fa4469d7f66. The maintained collection snapshot/isolated restore operator procedure is [Core docs/QDRANT_BACKUP_RESTORE_RUNBOOK.md](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/QDRANT_BACKUP_RESTORE_RUNBOOK.md). The procedure has not been run; source and target versions/image digests, snapshots and complete logs are still required to diagnose the prior WAL failure.

Core PR #76 merged at d333771ba2b79faadec6ff47313db6d46b61ef7e and recorded [the external-beta NO-GO assessment](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/BETA_READINESS_ASSESSMENT_2026-12-20.md). The 31 December 2026 target is withdrawn by the 19 December owner direction; P0 acceptance in January 2027 is first. No beta date is approved.
