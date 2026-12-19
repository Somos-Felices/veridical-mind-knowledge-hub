# Investor Demonstration Application — Current Status

**Snapshot date:** 19 December 2026.  
**Main SHA:** `9d9269ec4aed479276b5a7fd29b03b81fb8e027b`.

## Current state

The application remains an internal shared-access-code demonstration. The production entry point has no registered provider adapter, so media remains unavailable unless a future explicitly approved server adapter is configured. Cristian remains a development target until separately verified; other identities remain unavailable until their own onboarding and written-consent requirements are satisfied.

## Runtime controls now merged

- Signed server-side-tracked session cookies, bounded login/query rate limits and session revocation on logout.
- Protected in-memory media is session-bound, TTL-limited, no-store and removed at terminal playback.
- Provider-owned binary inputs, stream chunks and intermediate aggregation buffers are zeroed after protected copying; protected copies are zeroed on deletion.
- A periodic TTL sweep expires media without waiting for a new request, revokes expired sessions, aborts/removes their jobs and clears its timer on server close.
- Terminal media-job outcomes are idempotent. Late contradictory events cannot overwrite a completed/cancelled/failed job.
- Provider buffers returned after cancellation/session teardown are discarded before media-store insertion.
- Core proxy output is bounded/sanitized; media and consent gates remain fail closed.

## Verification

- PR #8 CI and Secret Scan passed (documentation/operational constraints).
- PR #9 CI and Secret Scan passed (terminal-state/cancellation race controls).
- PR #10 CI and Secret Scan passed (provider-buffer zeroization).
- PR #11 final head `b3ed5c5027f6d9330cd0610f2b140c6a4d8e268c` passed Investor Application CI and Secret Scan before merge.
- Core CI and Secret Scan passed on Core PRs #47 and #48 and post-merge main.

CI verifies automated tests and static checks only. No live external media provider, paid account, participant media, production environment or hosted deployment was exercised.

## Remaining blockers

1. External beta identity and roles: owner must approve identity provider, database/region/plan, cost and terms before a durable OIDC account/role system can be selected and implemented.
2. Multi-replica durability: current sessions, rate limiters, media jobs and protected media are in-process. Keep one replica until a shared store/job queue is separately selected, reviewed and implemented.
3. Production ops: local runtime/secrets, Qdrant mapping, TLS/hosting, monitored backup/restore and incident replay require environment access and owner approval.
4. Provider media: production entry point stays disabled; no paid subscription or participant footage. Only synthetic/free tests after explicit conditions.
5. FMT content: source/version/locator mapping and P0 human review must pass before content is presented as factual acceptance.

## Release disposition

Internal-demo engineering hardening has advanced. External beta is **NOT READY** and production deployment is **NOT PERFORMED**. Do not treat a passing synthetic CI suite as proof of real-corpus correctness or participant authorization.
