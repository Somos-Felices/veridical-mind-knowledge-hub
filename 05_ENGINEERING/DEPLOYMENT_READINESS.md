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

## Current backup/restore acceptance — unresolved

The 1 December 2026 local Qdrant check verified snapshot byte counts and SHA-256 values for both development collections. The isolated restore attempt failed with WAL deserialization errors, so recovery is not verified. Obtain the local snapshot artifacts, exact Qdrant version/image digest and failure logs before attempting diagnosis. Never overwrite or copy a live Qdrant storage directory. Restore only into a new isolated instance with a compatible pinned version. An encrypted off-host destination, approved access and retention policy, and successful isolated restore remain prerequisites to real-corpus production ingestion.
