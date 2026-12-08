# Voice and Avatar — Decisions and Constraints

Core A/B authorisation must precede TTS/rendering. Category C suppresses LLM and all downstream media. Provider-neutral adapters prevent vendor lock-in, but no provider should be enabled until participant consent, source/voice/likeness rights, provider terms/retention, budget, secret storage and data-transfer scope are approved. Do not equate synthetic adapters with live voice/avatar.

## Open approvals
Participant voice/likeness consents; approved identity assets and corpus; provider selection and account terms; retention/training/data transfer review; owner-approved budget; server-side provider registration and secrets; live session; browser sync/interruption/cancellation/fallback tests; durable job/media state for multi-instance deployment.

Any change to participant permission, provider, source audience or identity readiness requires explicit approval and a dated, versioned record.
