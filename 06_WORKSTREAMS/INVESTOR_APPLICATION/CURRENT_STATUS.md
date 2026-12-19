# Investor Demonstration Application — Current Status

**Snapshot date:** 19 December 2026.  
**Main SHA:** 4bec84873355759d244158f15996f94e6c064e3e.

## Current state

The application remains an internal shared-access-code demonstration. The production entry point has no registered provider adapter, so media remains unavailable by default. Cristian remains a development target until separately verified; other identities remain unavailable until their own onboarding and written-consent requirements are satisfied.

## Runtime controls now merged

- Signed server-side-tracked session cookies, bounded login/query rate limits, active-session cap and session revocation on logout/expiry.
- Protected in-memory media is session-bound, no-store and TTL-limited. Scheduled cleanup zeroes retained buffers even when no new request arrives.
- Provider-owned binary inputs, stream chunks, async iterator final values, late abort-raced chunks, intermediate aggregation buffers and unsupported typed-array views are scrubbed. Protected copies are zeroed on terminal deletion, expiry and rollback.
- Audio/video protected-store insertion is transactional; if either insert fails, partial turn storage is rolled back and both normalized assets are zeroed.
- Late provider results returned after timeout/cancellation/session teardown are discarded before storage.
- Terminal media-job outcomes are idempotent. Contradictory late reports cannot reopen completed/cancelled/failed jobs.
- Browser disconnect during generation cancels the server-side media job and clears turn-owned protected media; job polling no longer reports stale running state.
- Core proxy output is bounded/sanitized; media and consent gates remain fail closed.

## Verification

- PRs #8–#16 merged. PRs #10–#16 cover media retention, expiry, late provider results, stream cleanup, transactional pair storage and disconnect cancellation.
- Investor Application CI and Secret Scan passed on final main SHA 4bec84873355759d244158f15996f94e6c064e3e. CI reported **52 passing tests** plus JavaScript syntax checks.
- Core CI and Secret Scan passed on final Core main; the current Core suite reported 511 passing tests.

CI verifies automated tests and static checks only. No live external media provider, paid account, participant media, production environment or hosted deployment was exercised.

## Remaining blockers

1. **External identity and authorization:** individual accounts, roles, stronger admin authentication and per-avatar grants. Owner must choose/approve the identity provider, database/region/plan, cost and data terms before implementation. Shared access code is internal-demo only.
2. **Durability and scale:** sessions, rate-limit buckets, media jobs and protected media remain process-local/in-memory. Keep one replica; external beta requires a reviewed shared store/queue and cross-instance revocation semantics.
3. **Production environment:** local runtime, secrets, Qdrant collection/corpus map, TLS/hosting, monitoring, backups and restore/revocation replay need an approved environment and real validation. No hosting purchase or deploy has been performed.
4. **FMT and consent evidence:** approved source/version/locator mapping, independent Q43 review and human answer/source/locator/language review remain open. Unapproved identities and scopes stay blocked.
5. **Voice/avatar providers:** provider integrations remain disabled. No paid subscription or participant footage. Synthetic/free tests still require their separately approved scope; Cristian's own voice creation/verification is distinct from provider account approval.
6. **Release acceptance:** browser E2E against the approved runtime, owner sign-off, privacy/deletion verification and emergency shutdown/restart evidence remain required.

## Release disposition

Internal-demo engineering hardening has advanced. External beta is **NOT READY** and production deployment is **NOT PERFORMED**. Do not treat passing synthetic CI as proof of real-corpus correctness or participant authorization.
