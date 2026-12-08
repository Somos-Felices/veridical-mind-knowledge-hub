# Investor Application Analysis

The Investor app is a Node.js server and browser presentation/session layer. It does not implement retrieval, embeddings, MCG or generation; Core remains authoritative.

## Server responsibilities
The inspected server.mjs implements access-code authentication, signed HttpOnly/SameSite sessions, session expiry/capacity, rate limits, strict request validation, server-side identity allowlist/readiness, authenticated Core proxy using a server-held key, response/evidence sanitisation and same-origin session-protected media routes with expiry/type/size restrictions. Playback acknowledgements and bounded job status/cancellation are also represented.

The browser cannot choose corpus IDs, voice/avatar/provider IDs or API keys. Identity readiness in the README is Cristian development target, Karen onboarding pending, Demian and Marcela not onboarded. These labels do not replace source/consent approval.

## Media implementation boundary
The production app entrypoint does not register a media adapter. Current media response is documented as unavailable/provider_not_configured. Mock adapters verify contract behaviour only. Protected media store/jobs are in-memory and single-process; horizontal scaling needs durable shared storage/queue and equivalent access/expiry/deletion controls.

## Evidence
The Investor main branch head inspected at 7cc5b7d5. Docs reviewed: ARCHITECTURE, CORE_INTEGRATION, AVATAR_MEDIA_CONTRACT and POC_SCOPE. The Hub baseline reports 33 passing tests, but this review did not rerun them. Real Core connectivity, approved corpora and live provider playback are separate gates.
