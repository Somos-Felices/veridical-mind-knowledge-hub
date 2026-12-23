# Investor Demonstration Application — Current Status

**Snapshot date:** 19 December 2026.  
**Main SHA:** 4bec84873355759d244158f15996f94e6c064e3e.

## Current state

The application remains an internal shared-access-code demonstration. The production entry point has no registered provider adapter, so media remains unavailable by default (`provider_not_configured`). Cristian remains a development target until separately verified; other identities remain unavailable until their own onboarding and written-consent requirements are satisfied.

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

## 20 December 2026 — media-job metrics and terminal retention merged

Merged Investor Demos PRs #17–#19:
- PR #17 separates active and terminal media-job counts in `/api/health`, exposes registry capacity and retention settings, preserves active jobs at capacity by evicting terminal records first, and removes terminal records in scheduled cleanup.
- PR #18 ensures the default terminal retention interval does not exceed the overall media TTL.
- PR #19 stamps fallback terminal failures and adds an injected-clock regression test for failed-job polling and expiry.

Final Investor Demos main: `c23b194e370f89a7a4368d934796230e608a1b48`. Post-merge Investor Application CI passed (55 tests) and Secret Scan passed. All added provider behavior tests use synthetic fixtures; no external provider call or participant media was used.

These changes improve in-memory lifecycle semantics only. The app remains single-process and internal-demo-only. Individual accounts/roles, stronger admin authentication, per-avatar permissions, reviewed durable shared storage, approved local runtime/restore tests, source/reviewer evidence and owner release acceptance remain outstanding. No provider was activated, no purchase or hosting deploy occurred, and external beta remains NOT READY.

## 20 December 2026 — session-only UI and emergency shutdown merged

Merged Investor Demos PRs #20–#21 to `main`:
- PR #20: default one-hour signed session (configurable from five minutes to two hours), cookie expiry aligned with server expiry, automatic browser session expiry, clear access code after login, abort in-flight query and stop playback on logout/expiry, and clear the in-memory visible transcript and unsent prompt. Clear Chat also aborts an in-flight request. No browser storage is used.
- PR #21: default-off, latched `INVESTOR_EMERGENCY_SHUTDOWN` blocks all API routes except health and session-end; aborts in-flight Core requests, cancels active media jobs, deletes session-owned protected media and revokes all in-memory sessions. It remains latched until process restart.

Final Investor Demos main: `cf5dba4da4766fe6f943d3b45b4395a1b1e98609`. The post-merge Investor Application CI passed (61 tests) and Secret Scan passed. Static UI assets remain available during shutdown; session/login/query/media APIs are blocked.

## 22 December 2026 — current owner-only application baseline

Live default-branch head checked: `247f65c2afb267fa75c51776ab8342acf39c9b79`.

- PR #23 adds the exact AI representation disclosure, A/B/C presentation, expandable evidence references, responsive UI and bilingual evidence labels.
- PR #24 adds a distinct local Cristian owner credential/session and protects owner query/media routes; it validates Core's exact scope echo. Karen, Demian and Marcela remain gated until the FMT slice is accepted and each identity's own consent/verification passes.
- PR #24 head passed 71 tests and Secret Scan.

The production entrypoint still has no live TTS/avatar provider registered. Media provider calls, real-time personalized avatar and end-to-end voice/video integration have not been implemented or accepted. The 22 December owner authorization creates a new Cristian-only avatar workstream; it does not make the provider path live or enable other identities. The internal avatar test audience is Cristian and his mother only, using a separate least-privilege tester identity for the mother. No external sharing.

Real-source use remains blocked until the exact approved 38-record register and source/Qdrant mapping are reconciled. P0 remains open; external beta remains NO-GO.


## 23 December 2026 — current Investor status and issue tracking

**Current Investor Demos main:** `4ff68136758be7011ad08a9d12709d607677d0a8`. Latest reviewed CI baseline is **72/72 tests passed**, with full-history Secret Scan passed. There are no open Investor Demos PRs.

The production entrypoint still registers no media provider and returns `provider_not_configured`. Existing protected-media storage/player and session lifecycle are reusable foundations, but not a real-time conversational avatar.

Active issues:
- [Investor #26](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26): Cristian/mother internal real-time browser path, microphone/ASR, LiveKit, media-provider registration and session lifecycle.
- [Investor #27](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/27): external-beta accounts, admin MFA, roles, per-identity grants, durable shared state, deployment/security and device acceptance.

P0/source scope remains disabled pending the exact owner register and mapping. Shared preview access remains internal-only; no external beta authorization.


## 23 December 2026 — current-main closeout

Investor Demos main is `4ff68136758be7011ad08a9d12709d607677d0a8`. The latest reviewed CI baseline is 72/72 tests passed and Secret Scan passed. There are no open PRs. Owner follow-up and remaining browser/avatar implementation are tracked in Investor #26 and #27; Core integration in Core #96. Production still has no media provider registered. No live provider action or avatar session is claimed.
