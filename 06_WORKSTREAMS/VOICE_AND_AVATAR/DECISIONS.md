# Voice and Avatar — Decisions and Constraints

Core A/B authorisation must precede TTS/rendering. Category C suppresses LLM and all downstream media. Provider-neutral adapters prevent vendor lock-in, but no provider should be enabled until participant consent, source/voice/likeness rights, provider terms/retention, budget, secret storage and data-transfer scope are approved. Do not equate synthetic adapters with live voice/avatar.

## Open approvals
Participant voice/likeness consents; approved identity assets and corpus; provider selection and account terms; retention/training/data transfer review; owner-approved budget; server-side provider registration and secrets; live session; browser sync/interruption/cancellation/fallback tests; durable job/media state for multi-instance deployment.

Any change to participant permission, provider, source audience or identity readiness requires explicit approval and a dated, versioned record.

## 20 December 2026 — narrow owner-approved synthetic test scope

The 19 December direction authorizes only:
- A local/synthetic comparison of ElevenLabs against local TTS alternatives, with no participant content in the evaluation set.
- Cristian personally creates and verifies his own voice clone. Engineering does not upload participant audio or create/verify the clone on his behalf.
- A HeyGen LiveAvatar Free-plan integration smoke using only the official public Sandbox avatar and synthetic audio. No footage, custom avatar, paid plan, purchase or credit top-up.
- Local hosting remains current; cloud options are research-only until the company-owned account, region, cost, data terms and written approval are set.

This narrow public Sandbox smoke does not authorize a participant-specific avatar, private corpus text, source testimony, any other provider, external beta or clinical feature. If the Free plan/account is not confirmed in the HeyGen account UI, do not execute the smoke script.
