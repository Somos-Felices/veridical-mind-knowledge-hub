# Investor Demonstration Application — Blockers and Exit Criteria

The following remain open after the 19 December 2026 session/media-lifecycle changes:

1. **External identity and authorization:** individual accounts, roles, stronger admin authentication and per-avatar grants. Owner must choose/approve the identity provider, database/region/plan, cost and data terms before implementation. Shared access code is internal-demo only.
2. **Durability and scale:** sessions, rate-limit buckets, media jobs and protected media remain process-local/in-memory. Keep one replica; external beta requires a reviewed shared store/queue and cross-instance revocation semantics.
3. **Production environment:** local runtime, secrets, Qdrant collection/corpus map, TLS, hosting, monitoring, backups and restore/revocation replay need an approved environment and real validation. No hosting purchase or deploy has been performed.
4. **FMT and consent evidence:** approved source/version/locator mapping, independent Q43 review and human answer/source/locator/language review remain open. Unapproved identities and scopes stay blocked.
5. **Voice/avatar providers:** no provider activation or purchase. Synthetic/free-only tests remain gated; participant voice/footage requires Cristian's own verified setup and separate written authorization.
6. **Release acceptance:** full browser E2E against the approved runtime, owner sign-off, privacy/deletion verification and emergency shutdown/restart evidence are still required.

## Controls already merged (do not reimplement)
- Signed session cookie with server-side revocation, bounded login/query rate limits and active-session cap.
- Per-session protected in-memory media, TTL cleanup, scheduled expiry sweep, and buffer zeroization on copy/deletion/expiry.
- Terminal media-job idempotency and cancellation; late provider output after cancellation is discarded.
- Core query proxy is server-bound to identity and sanitizes public result fields.
- Provider integrations default unavailable; no production media adapter is enabled.

Do not mark a blocker resolved from a generic unit test or synthetic mock where the exit criterion requires owner approval, source evidence, live environment validation or real browser acceptance.


## 23 December 2026 — active GitHub issue references

- [Investor #26](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26): authorized Cristian/mother live browser path, production media adapter, microphone/ASR, LiveKit transport, separate mother tester and session lifecycle.
- [Investor #27](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/27): external-beta individual accounts, admin MFA, roles, per-identity grants, durable state, hosting/security, mobile testing and written go/no-go.

Current main remains 72/72 tests passing with Secret Scan passed. Production media provider is still unregistered; all new media remains disabled.
