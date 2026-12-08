# Identity and Provider Boundaries

## Server-side identity binding
Core's inspected IdentityResolver recognises four logical keys: cristian, karen_neumann, demian_muller and marcela_thais. Each configured binding must have a distinct corpus, permission and disclosure label; missing or invalid mapping fails closed. Voice/avatar IDs, when configured, must be distinct per identity. The browser cannot override corpus IDs, voice IDs or provider credentials.

## Readiness is independent
The Investor README/server marks Cristian as development target, Karen onboarding pending, Demian and Marcela not onboarded. A route or UI card does not prove source approval or participant consent.

## Media boundary
Core A/B authorisation precedes TTS/rendering. Category C suppresses media. Providers receive only server-validated identity, grounded answer and sanitised references. Media is served through same-origin session-bound routes with expiry and type/size controls.

## Current implementation limits
Provider-neutral contracts/adapters exist in Core, but they are disabled by default. The Investor production entrypoint currently registers no media adapter, so its docs report media unavailable/provider_not_configured. Synthetic adapters test contracts only. In-memory job/media stores are single-process and non-durable.

## Consent
Permission to receive a transcript is not permission to clone voice, use likeness, send recordings to a provider, or use material in another audience. Record purpose, scope, duration, provider, retention and revocation separately for each identity.
