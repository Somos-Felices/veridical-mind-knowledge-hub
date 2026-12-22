# Investor Demonstration Application — Evidence Index

## Implementation references
Inspected Investor repo paths: server.mjs; public/index.html, app.js, avatar-client.mjs and CSS; docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md and POC_SCOPE.md; test/ and scripts/. Server handles access-code auth, signed HttpOnly/SameSite session, limits, rate limiting, request validation, server-side identity allowlist, Core proxy with server-held bearer key, sanitised response and session-protected media routes.

## Historical / source evidence
Investor main head inspected at 7cc5b7d5. Files reviewed: README, docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md, POC_SCOPE.md, server.mjs, avatar-client.mjs and smoke E2E script. 33 tests are reported in dated Hub context, not re-executed here.

## Coverage gaps
No live browser/Core/provider test was performed by this Hub review. Mock adapter tests prove contracts only. In-memory media/job state is single-process and non-durable. The four UI identities do not mean all four are onboarded.

## 22 December 2026 — current application evidence

- Investor PR #23 merged: exact AI representation disclosure, A/B/C display, expandable sources, responsive bilingual evidence UI.
- Investor PR #24 merged: separate local Cristian owner credential/session, owner-only query/media enforcement, exact Core scope-echo validation and other-identity freeze.
- Current Investor main SHA: `247f65c2afb267fa75c51776ab8342acf39c9b79`. PR #24 head passed 71 tests and Secret Scan.

The PR evidence does not establish a live provider-backed avatar. The Investor production entrypoint has no live media adapter registered. The newly authorized Cristian avatar must be integrated and tested separately; all access remains internal and limited to Cristian and his mother.
