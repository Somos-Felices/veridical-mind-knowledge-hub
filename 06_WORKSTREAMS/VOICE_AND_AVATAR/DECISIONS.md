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

## 20 December 2026 — offline MeloTTS and emergency controls merged

- Core PR #67 adds a local synthetic-only EN/ES MeloTTS evaluation harness; it requires reviewed source/model/BERT versions, local hashes and offline cache. It is not an approved production engine and has not been run against local weights.
- Core PR #65 prepares but does not execute the HeyGen Free public Sandbox smoke. Execute only after local account UI confirms the Free plan and the local API credential is configured; no participant footage or custom avatar.
- Core #68 and Investor #21 add emergency shutdown switches; Cristian owns shutdown and written restart approval.
- The formal provider boundary does not change: ElevenLabs remains disabled until ZRM entitlement, provider terms, company account and separate written scope are evidenced.

## 20 December 2026 — emergency restart semantics

Core PR #69 makes the Core shutdown switch latched until process restart. Investor PR #21 already follows the same latched model. Cristian remains the owner of emergency shutdown and written restart approval. Changing an environment flag back to false while either process is running is not a restart authorization.

## 20 December 2026 — owner-nominated hosting shortlist

The two hosting research options requested in Cristian's 19 December direction are DigitalOcean Basic Droplet in Bangalore (BLR1) and AWS Lightsail Linux in Mumbai (ap-south-1). The owner-scope shortlist and current official pricing/region references are in `05_ENGINEERING/HOSTING_OPTIONS_OWNER_SCOPE_2026-12-20.md`. No provider is selected, no company account/resource is created, and no purchase is authorized. Continue local hosting pending company ownership, data-location/processor review, written provider/plan/cost/data-terms request, a hard monthly ceiling and Cristian's written approval.

Core PR #69 makes Core shutdown latched until process restart. Investor PR #21 already uses a latched shutdown. Cristian owns the shutdown decision and written restart authorization.

## 22 December 2026 — owner authorization for Cristian's own voice and avatar

- Real-time conversational avatar work is to proceed in parallel with P0, not be deferred to March.
- Use only Cristian's own Spanish/English recordings and own video footage for his voice clone/avatar.
- Initial audience is Cristian and his mother only. No external sharing or additional users.
- Use the approved 38-record scope only; preserve A/B/C and keep Core as the answer authority. Category C must suppress TTS/avatar.
- The owner message authorizes the project to create Cristian's clone/avatar from his own media. This narrowly supersedes the 19 Dec restriction that Cristian alone create his clone outside Engineering.
- Yashas owns all technical setup, agent/provider accounts and configuration, integration and tests. Do not delegate setup to Cristian. For the existing HeyGen account use secure scoped team/API access, never password sharing.
- The 19 Dec local/synthetic-only LLM processing rule for private-source content is not superseded.
- No new paid plan, credits, upgrade or purchase without itemized written estimate and written owner approval. Previously allocated funds are the initial planning envelope; check balance and request additional transfer only if approved scope exceeds it.
- Week of 4 Jan: implementation restart. 11–15 Jan: initial internal avatar demo target (not owner-confirmed). 31 Jan: P0 disposition target remains unchanged.
