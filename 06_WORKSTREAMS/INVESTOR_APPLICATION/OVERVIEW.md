# Investor Demonstration Application — Overview

## Purpose
Provide the secure investor-facing user experience, identity selection, session management and proxy to Core, returning only the answer/category and sanitised evidence/media status.

## Actual implementation
Inspected Investor repo paths: server.mjs; public/index.html, app.js, avatar-client.mjs and CSS; docs/ARCHITECTURE.md, CORE_INTEGRATION.md, AVATAR_MEDIA_CONTRACT.md and POC_SCOPE.md; test/ and scripts/. Server handles access-code auth, signed HttpOnly/SameSite session, limits, rate limiting, request validation, server-side identity allowlist, Core proxy with server-held bearer key, sanitised response and session-protected media routes.

## Current state
The app has a documented Node server/session/proxy design and automated tests (33 tests reported in the 6 Dec baseline; not rerun here). The production entry point does not register a media adapter, so media is unavailable/provider_not_configured. App readiness reports Cristian development target, Karen onboarding pending, Demian and Marcela not onboarded.
