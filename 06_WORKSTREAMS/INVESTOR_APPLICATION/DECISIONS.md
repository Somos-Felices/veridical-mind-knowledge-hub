# Investor Demonstration Application — Decisions and Constraints

Investor is a proxy/presentation layer, not retrieval or generation authority. Browser cannot choose corpus ID, source filter, provider ID, voice ID or API secret. Identity activation remains server-side and fail-closed. Media is same-origin/session-bound and can only use Core-authorised A/B output.

## Open questions / dependencies
Approved corpora/consent per identity; live Core connectivity and configured deployment secrets; provider adapter registration after approval; durable job/media store if multiple replicas; browser E2E for actual media; hosting/TLS/processor/retention and formal owner acceptance.

Consequential updates require owner approval and a versioned change record. Preserve superseded decisions rather than replacing them.
