# Deployment Readiness and Operational Gaps

Before a controlled beta or production claim:
- Separate development, test and per-identity investor Qdrant collections; never reuse legacy/smoke collections.
- Verify approved corpus manifests and negative cross-identity tests.
- Verify live generation only with approved content and credentials.
- Configure TLS, trusted ingress, secret management, least privilege, observability and rate limiting.
- Review every processor's data location, retention, deletion, training and transfer terms.
- Implement tested backup/restore, revocation/deletion and incident response.
- Replace or constrain process-local job/media stores before horizontal scaling.
- Run browser E2E for sync, identity switching, interruption, cancellation, revocation and fallback.
- Obtain counsel/owner approval for corporate, IP, privacy, participant and commercial arrangements.

Core's /live, /health and /ready endpoints have different meanings; process liveness does not establish dependency readiness. A provider configuration flag does not prove a successful provider session.

## 20 December 2026 — hosting options researched (no deployment)

Two future hosting candidates were reviewed only:
- AWS Lightsail fixed monthly VM (Mumbai and São Paulo regions available; published $24/month 4 GB and $44/month 8 GB bundles at review time). Could simplify a single-node self-managed Qdrant/Core/Investor pilot, but OS, ingress, secrets, backups and HA remain team responsibilities.
- Google Cloud Run usage-based containers (Mumbai and Santiago regions listed). Better for stateless APIs and scale-to-zero, but the disposable filesystem and autoscaling mean current process-local session/rate/job/media state and local Qdrant cannot be carried over unchanged.

Decision: remain local as Cristian instructed. No provider account, project, resource, purchase or deployment was created. A company-owned account, owner-selected region, processor/data terms, hard monthly cap, durable shared state, tested backup/restore and written purchase approval remain prerequisites.

## 20 December 2026 — owner-controlled emergency shutdown

- Core PR #68 adds `CORE_EMERGENCY_SHUTDOWN=true`: all non-probe HTTP routes return 503 with request ID/retry hint. Safe GET probes remain.
- Investor PR #21 adds `INVESTOR_EMERGENCY_SHUTDOWN=true`: the process latches shutdown until restart, aborts active Core requests/media jobs, revokes in-memory sessions and deletes session-owned protected media. Health and session-end remain available.
- Operational procedure and limits are recorded in Core's `docs/EMERGENCY_SHUTDOWN_RUNBOOK.md`. The switches do not delete Qdrant collections/backups, rotate third-party credentials, isolate the host network or prove all layers are erased.
- Cristian owns emergency shutdown and written restart authorization. Local, single-instance topology and external-beta blockers remain.

## Core shutdown latch — 20 December 2026

Core PR #69 makes emergency shutdown sticky in process state after the first request observes `CORE_EMERGENCY_SHUTDOWN=true`. A running process cannot be returned to service by changing the environment back to false; process restart is required. Cristian's written restart approval remains mandatory. Post-merge Core CI passed with 592 tests and Secret Scan passed on final main SHA `354123d768164d4ac04c2f555407de4b48314726`.

## Owner-nominated hosting options — 20 December 2026

The Cloud Run comparison in the earlier research is preliminary exploration, not one of Cristian's two requested shortlist options. The owner-nominated comparison is DigitalOcean Basic Droplet in Bangalore (BLR1) versus AWS Lightsail Linux in Mumbai (ap-south-1), documented in `HOSTING_OPTIONS_OWNER_SCOPE_2026-12-20.md`. Neither is selected or provisioned. Keep deployment local until company account ownership, region/data terms, hard spend ceiling and written purchase approval are established.

## Qdrant backup/restore acceptance — unresolved

The Core deployment runbook records that on 1 December 2026 the local infrastructure check verified snapshot byte counts and SHA-256 values for both development collections, but the isolated restore attempt failed with Qdrant WAL deserialization errors. Therefore snapshot creation/integrity was checked, but recovery was not verified. No production backup or disaster-recovery claim is supported.

Next valid work requires the local Qdrant version/image digest, the failing restore logs and the local snapshot artifacts. Do not change source collections or overwrite any live collection while diagnosing. Restore into a fresh isolated Qdrant instance with a version supported by the snapshot. Encrypted off-host destination, access policy and backup retention remain unapproved/unconfigured; do not export private corpus snapshots to a personal cloud or external destination. Production ingestion remains blocked until a successful restore test.

## Qdrant snapshot compatibility requirements — reviewed 20 December 2026

Use the official [Qdrant snapshots documentation](https://qdrant.tech/documentation/operations/snapshots/) as the acceptance source:

- A collection snapshot contains collection configuration, points, payloads and pre-built indexes. It does not include aliases; alias mappings must be captured and restored separately.
- Restore compatibility is limited to the same minor version (target patch equal/newer than source) or the next minor version. Record source and target Qdrant versions and immutable image digests.
- Distributed collections require a snapshot from every node that owns shards.
- The collection recover API can overwrite existing collection data. Test only in a fresh isolated instance against a new, absent target collection name.
- The recover API accepts an optional SHA-256 checksum. A matching local hash proves file integrity against the recorded hash, not successful extraction/WAL replay/recovery.

The 1 December local test's WAL deserialization error is still undiagnosed. Exact source image digest/version, target image digest/version, original snapshot files and full target logs are required. Version incompatibility is a hypothesis to check, not a confirmed cause.

### Restore acceptance gate

No production ingest or backup/DR claim until a read-only preservation copy of the original snapshot is tested in a new isolated single-node instance, using a documented compatible pinned version and a new empty target collection. Capture restore response/startup logs, version/image digests, checksum, elapsed time, collection status, vector dimension/configuration and aggregate point count. Confirm aliases separately. Never restore over a source/development collection or mount/copy a live storage directory into the target.

Encrypted off-host destination, access policy, retention, owner, restore responsibility and RPO/RTO remain unapproved/unconfigured. No personal cloud or other external destination may be used for private snapshots.

## Investor session-scoped memory topology — 20 December 2026

Core PR #74 and Investor PR #22 implement session-bound in-memory MRM trace/vector/source-reference deletion and session job cleanup on logout, expiry and emergency shutdown. The retry queue contains only opaque IDs; persistent MRM JSONL/Langfuse remain aggregate-only. The Core and Investor session, request and job maps are process-local. Keep one Core replica and one Investor replica; a load-balanced or horizontally scaled deployment would require shared, atomic session ownership, query cancellation and tombstone/cleanup semantics before it is safe. No shared state service has been selected or approved.

## Core collection snapshot runbook — merged 20 December 2026

Core PR #75 merged at ea8ba2dc41a7c7ee7615f200691d2fa4469d7f66. The step-by-step operator procedure is maintained in [Core's Qdrant backup and restore runbook](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/QDRANT_BACKUP_RESTORE_RUNBOOK.md). It includes collection snapshot creation/download/checksum, version compatibility, per-shard-owner-node handling, alias export, explicit snapshot restore priority, isolated target verification and no-payload reporting. It is a procedure only; no backup or restore was run as part of PR #75.

Current evidence remains unchanged: 1 December snapshot byte-count/SHA-256 checks matched for two development collections, but isolated restore failed with WAL deserialization errors. Do not infer that matching checksum means recoverability. Keep production ingestion blocked until the original snapshots, exact source/target versions and image digests, complete restore logs and a successful fresh-instance restore are evidenced. Off-host destination, encryption, access, retention, owner and RPO/RTO still need written approval.
