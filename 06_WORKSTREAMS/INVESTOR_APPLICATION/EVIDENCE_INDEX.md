# Investor Demonstration Application — Evidence Index

## Implementation references
Inspected Investor repo paths: server.mjs; public/index.html, app.js, avatar-client.mjs and CSS; docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md and POC_SCOPE.md; test/ and scripts/. Server handles access-code auth, signed HttpOnly/SameSite session, limits, rate limiting, request validation, server-side identity allowlist, Core proxy with server-held bearer key, sanitised response and session-protected media routes.

## Historical / source evidence
Investor main head inspected at 7cc5b7d5. Files reviewed: README, docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md, POC_SCOPE.md, server.mjs, avatar-client.mjs and smoke E2E script. 33 tests are reported in dated Hub context, not re-executed here.

## Coverage gaps
No live browser/Core/provider test was performed by this Hub review. Mock adapter tests prove contracts only. In-memory media/job state is single-process and non-durable. The four UI identities do not mean all four are onboarded.
